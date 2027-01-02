#!/usr/bin/env python3
"""正本・3シートExcel・Wikiデータ・ビルドHTMLを独立に突合する。"""
import argparse
from collections import Counter
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import posixpath
import re
import shlex
import xml.etree.ElementTree as ET
import zipfile
from urllib.parse import urljoin, urlsplit, unquote

ROOT=Path(__file__).resolve().parents[1]
NS={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
SHEETS=('総合・個別テスト計画','テスト項目・評価結果','技術課題・制約・Tips')


def text(value):
    if isinstance(value,list):return '\n'.join(text(x) for x in value)
    if isinstance(value,dict):
        labels={'id':'参照ID','url':'公式URL','section':'該当箇所','version':'対象バージョン','checked_at':'確認日','local':'保存資料','title':'資料名','sha256':'SHA-256','path':'証跡パス','finding':'確認範囲','os':'環境','available':'既存ツール','limitation':'制約','decision':'実施可否','approval':'必要な承認'}
        return '\n'.join(labels.get(k,k)+'：'+text(v) for k,v in value.items())
    return '' if value is None else str(value)


def read_sheets(path):
    result={}
    with zipfile.ZipFile(path) as z:
        rels={r.attrib['Id']:r.attrib['Target'] for r in ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))}
        shared=[]
        if 'xl/sharedStrings.xml' in z.namelist():shared=[''.join(x.itertext()) for x in ET.fromstring(z.read('xl/sharedStrings.xml')).findall('s:si',NS)]
        for sheet in ET.fromstring(z.read('xl/workbook.xml')).findall('s:sheets/s:sheet',NS):
            target=rels[sheet.attrib['{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id']]
            target=target.lstrip('/') if target.startswith('/') else posixpath.normpath('xl/'+target)
            rows=[]
            for row in ET.fromstring(z.read(target)).findall('s:sheetData/s:row',NS):
                values=[]
                for c in row.findall('s:c',NS):
                    if c.find('s:f',NS) is not None:raise ValueError('Unexpected formula in generated workbook')
                    v=c.find('s:v',NS);value=v.text if v is not None else ''
                    if c.attrib.get('t')=='inlineStr':value=''.join(c.find('s:is',NS).itertext())
                    if c.attrib.get('t')=='s':value=shared[int(value)]
                    values.append(value or '')
                rows.append(values)
            if sheet.attrib['name'] in result:raise ValueError('Duplicate worksheet')
            result[sheet.attrib['name']]=rows
    if set(result)!=set(SHEETS) or len(result)!=3:raise ValueError('Expected exactly three named worksheets')
    return result


def records(rows,keys):
    header=rows[0]
    if len(header)!=len(set(header)):raise ValueError('Duplicate header')
    result={}
    for row in rows[1:]:
        if len(row)!=len(header):raise ValueError('Incomplete Excel row')
        record=dict(zip(header,row));key=tuple(record[k] for k in keys)
        if key in result:raise ValueError('Duplicate Excel record')
        result[key]=record
    return result


class VisibleEvaluations(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True);self.rows={};self.case=None;self.key=None;self.tag=None;self.details=0;self.parts=[];self.counts={};self.all_parts=[];self.ignored=0;self.hrefs=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='a' and a.get('href'):self.hrefs.append(a['href'])
        if tag in ['script','style']:self.ignored+=1
        if tag=='tr' and a.get('data-case-id'):
            self.case=a['data-case-id']
            if self.case in self.rows:raise ValueError('Duplicate HTML case ID')
            self.rows[self.case]={}
        if self.case and a.get('data-value'):
            self.key=a['data-value'];self.tag=tag;self.parts=[];self.details=0
        if self.key and tag=='details':self.details+=1
        if a.get('data-count'):self.count_key=a['data-count'];self.count_parts=[]
    def handle_endtag(self,tag):
        if tag in ['script','style']:self.ignored-=1
        if self.key and tag=='details':self.details-=1
        if self.key and tag==self.tag:
            self.rows[self.case][self.key]=''.join(self.parts);self.key=None
        if tag=='tr':self.case=None
        if tag=='span' and getattr(self,'count_key',None):
            self.counts[self.count_key]=''.join(self.count_parts).strip();self.count_key=None
    def handle_data(self,data):
        if not self.ignored:self.all_parts.append(data)
        if self.key and self.details==0:self.parts.append(data)
        if getattr(self,'count_key',None):self.count_parts.append(data)


class MarkedRecords(HTMLParser):
    """分類集計と完了条件の役割を、HTMLの明示的な属性から照合する。"""
    def __init__(self,record_attr,value_attr):
        super().__init__();self.record_attr=record_attr;self.value_attr=value_attr;self.rows={};self.current=None;self.key=None
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if self.record_attr in a:
            self.current=a[self.record_attr];self.record_tag=tag
            if self.current in self.rows:raise ValueError('Duplicate marked HTML record')
            self.rows[self.current]={}
        if self.current and self.value_attr in a:self.key=a[self.value_attr];self.value_tag=tag;self.parts=[]
    def handle_data(self,value):
        if self.key:self.parts.append(value)
    def handle_endtag(self,tag):
        if self.key and tag==self.value_tag:self.rows[self.current][self.key]=''.join(self.parts);self.key=None
        if self.current and tag==self.record_tag:self.current=None


def check_marked(html,record_attr,value_attr,expected):
    parser=MarkedRecords(record_attr,value_attr);parser.feed(html)
    if parser.rows.keys()!=expected.keys():raise ValueError('Built marked record mismatch: '+record_attr)
    for id,values in expected.items():
        if parser.rows[id].keys()!=values.keys() or any(normalize(parser.rows[id][k])!=normalize(str(v)) for k,v in values.items()):raise ValueError('Built marked value mismatch: '+id)


def check_workbook_presentation(path):
    """主要列が見えること、判定文字と実セルの配色が対応することを検査。"""
    colors={'合格':'FFE2F0D9','不合格':'FFFCE4D6','未検証':'FFFFF2CC','対象外':'FFE7E6E6'}
    required={SHEETS[0]:['利用できる範囲','補助証拠ID','対応範囲','計画優先度'],SHEETS[1]:['評価対象','検証方法（計画）','利用可否・制約','準備計画','計画優先度'],SHEETS[2]:['優先度','状態','必要な承認']}
    with zipfile.ZipFile(path) as z:
        styles=ET.fromstring(z.read('xl/styles.xml'));fills=styles.find('s:fills',NS);xfs=styles.find('s:cellXfs',NS);fonts=styles.find('s:fonts',NS)
        def color(cell):
            xf=xfs[int(cell.get('s','0'))];fg=fills[int(xf.get('fillId','0'))].find('s:patternFill/s:fgColor',NS)
            return fg.get('rgb') if fg is not None else None
        def value(cell):return ''.join(cell.find('s:is',NS).itertext())
        relations={r.get('Id'):r.get('Target') for r in ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))}
        for sheet in ET.fromstring(z.read('xl/workbook.xml')).findall('s:sheets/s:sheet',NS):
            name=sheet.get('name');target=relations[sheet.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id')]
            doc=ET.fromstring(z.read(posixpath.normpath('xl/'+target)));rows=doc.findall('s:sheetData/s:row',NS);header=[value(c) for c in rows[0]]
            columns=doc.findall('s:cols/s:col',NS)
            for field in required[name]:
                number=header.index(field)+1
                if any(c.get('hidden')=='1' for c in columns if int(c.get('min'))<=number<=int(c.get('max'))):raise ValueError('Required Excel column hidden: '+field)
            for cell in rows[0]:
                xf=xfs[int(cell.get('s','0'))];font=fonts[int(xf.get('fontId','0'))]
                if color(cell)!='FF17365D' or font.find('s:color',NS).get('rgb')!='FFFFFFFF':raise ValueError('Excel heading color mismatch')
            for row in rows[1:]:
                for field,cell in zip(header,row):
                    text_value=value(cell);expected=None
                    if field=='最終判定':expected=colors.get(text_value)
                    elif field=='状態':expected=colors.get(text_value) or ({'達成':colors['合格'],'未達':colors['不合格'],'評価中':colors['未検証'],'条件付き利用可':colors['合格'],'利用判断保留':colors['未検証'],'確認範囲で条件付き利用可':colors['未検証']}.get(text_value)) or (colors['不合格'] if text_value.startswith(('未達','不合格')) else colors['合格'] if text_value.startswith(('解決','確認済み')) else colors['未検証'] if text_value.startswith(('未','候補','一部','承認','実機一部','計画承認')) else None)
                    elif field in {'優先度','計画優先度'}:expected={'高':'FFF8CBAD','中':'FFFFF2CC','低':'FFE7E6E6','P0':'FFF8CBAD','P1':'FFFFF2CC','P2':'FFE7E6E6'}.get(text_value)
                    if expected and color(cell)!=expected:raise ValueError('Excel status color mismatch: '+field)


def normalize(s):return re.sub(r'\s+',' ',s.replace('`','')).strip()


def compare(actual,expected,label):
    if set(actual)!=set(expected):raise ValueError(label+' record ID mismatch')
    columns=set().union(*(set(v) for v in expected.values()))
    if any(set(row)!=columns for row in actual.values()):raise ValueError(label+' column mismatch')
    for id,values in expected.items():
        for col in columns:
            if actual[id].get(col)!=text(values.get(col,'')):raise ValueError(f'{label} mismatch: {id} / {col}')


def preparation_values(d,case_id,refs):
    result={k:[] for k in ['準備計画','計画優先度','計画・対象版と公式資料','計画・期待結果','計画・検証手順','計画・ツールと入力','計画・開始条件']}
    for prep in d.get('sprint_preparations',[]):
        rows=[t for t in prep['targets'] if t['case_id']==case_id]
        if not rows:continue
        note='承認済み受入条件を現行改訂へ適用。過去期待値・履歴は保持。' if prep.get('expectations_adopted') else '受入条件はレビュー案。現行期待値は未変更。'
        result['準備計画'].append(prep['sprint']+'：'+prep['status']+'。'+note)
        result['計画優先度'].append(min(t['priority'] for t in rows))
        for t in rows:
            prefix=t['title']+'：'
            result['計画・対象版と公式資料'].append(prefix+prep['versions']+'\n'+text([refs[id] for id in t['reference_ids']]))
            result['計画・期待結果'].append(prefix+text(t['acceptance']))
            result['計画・検証手順'].append(prefix+text(t['steps']))
            result['計画・ツールと入力'].append(prefix+t['tools']+'\n'+text(t['input_ids']))
            result['計画・開始条件'].append(prefix+t['start_condition'])
    return {k:'\n'.join(v) for k,v in result.items()}


def expected_learning_commands(plan):
    result=[]
    for ref in plan.get('learning',{}).get('command_sources',[]):
        raw=(ROOT/ref['record']).read_bytes()
        if hashlib.sha256(raw).hexdigest()!=ref['sha256']:raise ValueError('Learning evidence hash mismatch')
        data=json.loads(raw)
        entries=data if isinstance(data,list) else data.get('commands',[])
        record=data if ref.get('root_record') else entries[ref['index']]
        command=record.get('command')
        if command is None:command=shlex.join(record['argv'])
        elif isinstance(command,list):command=shlex.join(command)
        result.append({**ref,'pointer':('' if ref.get('root_record') else '/'+str(ref['index']) if isinstance(data,list) else '/commands/'+str(ref['index'])),
                       'command':command,'exit_code':record['exit_code'],'started_at':(record.get('started_at') or record['started']),
                       'environment_recorded':'virtual_env_override' in record,'virtual_env_override':record.get('virtual_env_override'),
                       'run_exit_code':data.get('exit_code') if isinstance(data,dict) else None})
    return result



def expected_execution_commands(prep):
    result=[]
    for ref in prep.get('execution_command_refs',[]):
        raw=(ROOT/ref['record']).read_bytes()
        if hashlib.sha256(raw).hexdigest()!=ref['sha256']:raise ValueError('Execution command source hash mismatch')
        entry=json.loads(raw)
        result.append({**ref,'command':shlex.join(entry['argv']),'exit_code':entry['exit_code'],'started_at':entry['started_at'],'completed_at':entry['completed_at']})
    return result


def check(built=False):
    raw=(ROOT/'management/poc/achernar.json').read_bytes();d=json.loads(raw);digest=hashlib.sha256(raw).hexdigest()
    payload=json.loads((ROOT/'docs/.vitepress/components/evaluation-data.json').read_text())
    if payload['source_sha256']!=digest:raise ValueError('Wiki data version mismatch')
    source={c['id']:c for c in d['cases']};obs={o['id']:o for o in d['observations']}
    if len(source)!=len(d['cases']) or len(obs)!=len(d['observations']):raise ValueError('Duplicate source ID')
    functions={};function_groups={};function_counts={}
    for plan in d['plans']:
        groups=[]
        for g in plan['function_groups']:
            middles=[]
            for middle in dict.fromkeys(i['middle'] for i in g['items']):
                leaves=[]
                for item in [i for i in g['items'] if i['middle']==middle]:
                    id=item['case_id'];cs=[] if id is None else [source[id]]
                    if id is not None:
                        if id in functions or source[id]['plan_id']!=plan['id']:raise ValueError('Duplicate or invalid function assignment')
                        functions[id]={'function_major':g['id']+' '+g['title'],'function_middle':middle,'function_minor':item['minor']}
                    leaves.append({**item,'total':len(cs),**{status:sum(c['final_status']==status for c in cs) for status in ['合格','不合格','未検証','対象外']}})
                values={key:sum(i[key] for i in leaves) for key in ['total','合格','不合格','未検証','対象外']}
                middles.append({'title':middle,'items':leaves,**values})
            values={key:sum(m[key] for m in middles) for key in ['total','合格','不合格','未検証','対象外']}
            function_counts[g['id']]=values
            groups.append({'id':g['id'],'title':g['title'],'middles':middles,**values})
        function_groups[plan['id']]=groups
    if set(functions)!=set(source) or payload['function_by_plan']!=function_groups:raise ValueError('Function hierarchy mismatch')
    if payload['management_view']!=d['management_view']:raise ValueError('Management view mismatch')
    preps={p['sprint']:p for p in d.get('sprint_preparations',[])}
    outlook=[{**r,'status':preps[r['sprint']]['status'] if r['sprint'] in preps else 'Done' if r['kind']=='実績要約' else r['kind']} for r in d['management_view']['sprint_outlook']]
    if payload['sprint_outlook']!=outlook:raise ValueError('Sprint outlook mismatch')
    wiki={r['id']:r for r in payload['rows']}
    if len(wiki)!=len(payload['rows']) or source.keys()!=wiki.keys():raise ValueError('Wiki case ID mismatch')
    if payload.get('preparations',[])!=d.get('sprint_preparations',[]):raise ValueError('Preparation metadata mismatch')
    for key,source_key in [('plans','plans'),('issues','issues'),('tips','tips'),('references','references'),('gates','completion_gates'),('review_status','review_status'),('categories','evaluation_categories')]:
        if payload[key]!=d[source_key]:raise ValueError('Wiki metadata mismatch: '+key)
    learning={p['id']:expected_learning_commands(p) for p in d['plans'] if p.get('learning')}
    if payload.get('learning_commands',{})!=learning:raise ValueError('Recorded command payload mismatch')
    sheets=read_sheets(ROOT/'public/downloads/achernar-tests.xlsx')
    check_workbook_presentation(ROOT/'public/downloads/achernar-tests.xlsx')
    excel=records(sheets[SHEETS[1]],['項目ID']);expected_excel={};expected_actual={}
    fields={'項目ID':'id','計画ID':'plan_id','機能大分類':'function_major','機能中分類':'function_middle','機能小分類':'function_minor','評価対象':'evaluation_target','検証方法（計画）':'verification_method','大項目':'major_name','中項目':'middle_name','小項目':'minor','項目名':'title','検証目的':'purpose','期待結果':'expected','最終判定':'final_status','利用可否・制約':'availability','判定根拠':'final_reason','期待値根拠':'expectation_basis','公式文書・対象版':'reference_locator','前提条件':'preconditions','手順':'procedure','仕様差異':'spec_difference','備考・Tips':'notes','選択履歴':'selected_observation','実施Sprint':'executed_sprints','候補Sprint':'planned_sprints','期待値改訂':'revision'}
    refs={r['id']:r for r in d['references']}
    for id,c in source.items():
        selected=obs.get(c['selected_observation']);actual=selected['result'] if selected else ('評価対象の実行履歴が未選択です。' if c['observation_ids'] else '未実施。実機結果なし。');history=[obs[x] for x in c['observation_ids']]
        expected_row={**c,**functions[id],'actual_result':actual,'history':history}
        if wiki[id]!=expected_row:raise ValueError('Wiki evaluation mismatch: '+id)
        values={col:expected_row[key] for col,key in fields.items()};values['実機結果']=actual
        values['現在の証跡']=('' if selected is None else selected['evidence'])+(' '+text(selected['evidence_files']) if selected and selected.get('evidence_files') else '')
        values['全履歴ID・過去判定']=[o['id']+': '+o['status']+' / 期待値改訂 '+o['expectation_revision'] for o in history]
        values['旧ID']=[m['old_id'] for m in d['legacy_mapping'] if m['case_id']==id]
        values['公式参照URL・版・該当箇所']=[refs[r] for r in c['reference_ids']]
        values.update(preparation_values(d,id,refs))
        expected_excel[(id,)]=values
        expected_actual[id]={'expected':c['expected'],'actual_result':actual,'final_status':c['final_status'],'evaluation_target':c['evaluation_target'],'verification_method':c['verification_method']}
    compare(excel,expected_excel,'Excel evaluation')
    counts={'total':len(source),**{s:sum(c['final_status']==s for c in source.values()) for s in ['合格','不合格','未検証','対象外']}}
    if payload['counts']!=counts:raise ValueError('Wiki counts mismatch')
    migration={'old':len(d['legacy_mapping']),'migrated':len({m['case_id'] for m in d['legacy_mapping']})}
    migration['added']=len(source)-migration['migrated']
    if payload['migration']!=migration:raise ValueError('Migration counts mismatch')
    plans=records(sheets[SHEETS[0]],['区分','計画ID']);expected_plans={};summaries=[]
    plan_fields={'計画ID':'id','名称':'title','開発世代':'generation','Product Goal（業務目的）':'product_goal','研究課題':'research_question','検証目的':'purpose','対象技術':'technologies','検証範囲':'scope','評価基準':'evaluation_criteria','完了条件':'completion','位置付け':'phase','主管と境界':'boundary','9評価軸':'evaluation_axes','状態':'review_status','評価要約':'result_summary','利用できる範囲':'can_use','残課題・制約':'limitations'}
    expected_plans[('総合','Achernar')]={'区分':'総合','計画ID':'Achernar','名称':d['title'],'検証目的':d['principles'],'状態':d['review_status'],'項目数':len(source),**{s:counts[s] for s in ['合格','不合格','未検証','対象外']},'資料・版・出典':'management/poc/achernar.json SHA-256: '+digest}
    for p in d['plans']:
        cs=[c for c in source.values() if c['plan_id']==p['id']];n=Counter(c['final_status'] for c in cs)
        values={'区分':'個別計画',**{col:p[key] for col,key in plan_fields.items()},'項目数':len(cs),**{s:n[s] for s in ['合格','不合格','未検証','対象外']}}
        expected_plans[('個別計画',p['id'])]=values
        summaries.append([p['id'],p['title'],len(cs),*[n[s] for s in ['合格','不合格','未検証','対象外']],p['review_status']])
        if f'plan-id="{p["id"]}"' not in (ROOT/f'docs/testing/plan-{p["id"][-1].lower()}.md').read_text():raise ValueError('Missing plan view')
    for key,value in d['management_view'].items():
        if key!='sprint_outlook':expected_plans[('管理方針',key)]={'区分':'管理方針','計画ID':key,'評価要約':value}
    for r in outlook:
        expected_plans[('Sprint見通し',r['sprint'])]={'区分':'Sprint見通し','計画ID':r['sprint'],'名称':r['summary'],'状態':r['status'],'対応範囲':r['kind'],'関連項目ID':r['case_ids'],'資料・版・出典':r.get('record','')}
    for plan in d['plans']:
        for g in plan['function_groups']:
            expected_plans[('機能分類集計',g['id'])]={'区分':'機能分類集計','計画ID':g['id'],'名称':g['title'],'項目数':function_counts[g['id']]['total'],**{status:function_counts[g['id']][status] for status in ['合格','不合格','未検証','対象外']}}
        if plan.get('detail_candidates'):expected_plans[('詳細化候補',plan['id'])]={'区分':'詳細化候補','計画ID':plan['id'],'評価要約':plan['detail_candidates'],'状態':'方向性のみ・新規項目に含めない'}
    for plan in d['plans']:
        e=plan.get('executive')
        if not e:continue
        expected_plans[('判断概要',plan['id'])]={'区分':'判断概要','計画ID':plan['id'],'名称':'業務への適用見通し','状態':e['decision'],'評価要約':e['headline']+'\n確認済み：'+e['confirmed'],'業務上の活用価値':e['business_value'],'利用できる範囲':e['conditions'],'残課題・制約':e['limitations']}
        for f in e['features']:
            key=plan['id']+'/'+f['id']
            expected_plans[('機能別評価',key)]={'区分':'機能別評価','計画ID':key,'名称':f['title'],'状態':f['availability'],'評価要約':f['result'],'業務上の活用価値':f['business_value'],'利用できる範囲':f['conditions'],'関連項目ID':f['case_ids'],'関連課題ID':f['issue_ids']}
        for n in e['next_checks']:
            key=plan['id']+'/'+n['id']
            expected_plans[('推奨検証',key)]={'区分':'推奨検証','計画ID':key,'名称':n['title'],'状態':n['status'],'評価要約':n['reason'],'関連課題ID':n['issue_ids']}
    for plan in d['plans']:
        lesson=plan.get('learning')
        if not lesson:continue
        for t in lesson['glossary']:
            key=plan['id']+'/'+t['id']
            expected_plans[('技術用語',key)]={'区分':'技術用語','計画ID':key,'名称':t['label'],'評価要約':t['explanation'],'状態':'解説（評価判定ではない）'}
        for c in learning[plan['id']]:
            key=plan['id']+'/'+c['id'];env=('VIRTUAL_ENV='+(str(c['virtual_env_override']) if c['virtual_env_override'] is not None else 'null（記録上の上書きなし）')) if c['environment_recorded'] else '共通VIRTUAL_ENV欄は未記録（別形式は原本参照）'
            expected_plans[('保存コマンド',key)]={'区分':'保存コマンド','計画ID':key,'名称':c['title'],'対象技術':c['sprint'],'評価要約':'CLI終了コード '+str(c['exit_code'])+'／run全体 '+(str(c['run_exit_code']) if c['run_exit_code'] is not None else '未記録')+'／'+env+'／記録開始日時 '+c['started_at']+('／'+c['record_note'] if c.get('record_note') else ''),'状態':'保存証跡から取得','準備手順':c['command'],'資料・版・出典':c['record']+'#'+c['pointer']+'\nSHA-256: '+c['sha256'],'検証範囲':{'入力':c['inputs'],'出力':c['outputs'],'ログ':c['logs']},'関連項目ID':c['case_ids']}
    for prep in d.get('sprint_preparations',[]):
        expected_plans[('Sprint準備',prep['sprint'])]={'区分':'Sprint準備','計画ID':prep['sprint'],'名称':prep['theme'],'検証目的':prep['goal'],'対象技術':prep['versions'],'検証範囲':prep['scope']+'\n'+text([i['id']+'：'+i['design']+'\n独立正解：'+i['oracle']+'\n準備状況：'+i['readiness'] for i in prep['inputs']]),'評価基準':prep['expectation_policy'],'完了条件':prep['completion_criteria'],'状態':prep['status'],'評価要約':prep['preparation_checks'],'項目数':len(prep['case_ids']),'9評価軸':prep['evaluation_axes'],'利用できる範囲':prep['environment']['decision'],'残課題・制約':prep['environment'],'関連項目ID':prep['case_ids'],'補助証拠ID':prep['supporting_case_ids'],'対応範囲':prep['drive_application'],'準備手順':prep['command_templates'],'開始条件':prep['start_gates']}
        for asset in prep.get('database_assets',[]):
            expected_plans[('SprintDB資材',prep['sprint']+'/'+asset['id'])]={'区分':'SprintDB資材','計画ID':prep['sprint']+'/'+asset['id'],'名称':asset['title'],'状態':asset['status'],'検証範囲':{k:asset[k] for k in ['cache_path','db_path','db_sha256','db_bytes','metadata_path','metadata_sha256']},'評価要約':asset['metadata'],'資料・版・出典':{k:asset[k] for k in ['recorded_at','provenance','source_record','source_record_sha256']},'関連項目ID':prep['case_ids']}
        for stage in prep.get('comparison_sequence',[]):
            expected_plans[('Sprint照合工程',prep['sprint']+'/'+stage['phase'])]={'区分':'Sprint照合工程','計画ID':prep['sprint']+'/'+stage['phase'],'名称':stage['title'],'対象技術':stage['db_asset_id'],'検証範囲':stage['cache_path'],'準備手順':stage['steps'],'評価基準':stage['acceptance'],'状態':stage['status'],'関連項目ID':stage['case_ids']}
        for n in prep.get('negative_cases',[]):
            expected_plans[('Sprint異常系ケース',prep['sprint']+'/'+n['scenario'])]={'区分':'Sprint異常系ケース','計画ID':prep['sprint']+'/'+n['scenario'],'名称':n['title'],'状態':n['status'],'対象技術':n['rejection_layer'],'検証範囲':{'専用コピー':n['cache_path'],'異常入力':n['mutation'],'Trivy起動予定':n['trivy_invoked_in_plan']},'準備手順':n['steps'],'評価基準':n['acceptance'],'関連項目ID':[n['case_id']]}
        if prep.get('negative_case_review'):
            expected_plans[('Sprint異常系対応',prep['sprint']+'/negative-cases')]={'区分':'Sprint異常系対応','計画ID':prep['sprint']+'/negative-cases','名称':'正常系・異常系の条件と件数','状態':prep['negative_case_review']['status'],'評価要約':prep['negative_case_review'],'関連項目ID':prep['case_ids']}
        for r in prep.get('scenario_results',[]):
            raw=(ROOT/r['record']).read_bytes()
            if hashlib.sha256(raw).hexdigest()!=r['record_sha256']:raise ValueError('Scenario source digest mismatch')
            source_record=json.loads(raw)[r['record_collection']][r['record_index']]
            if source_record!=r['observed_values'] or source_record['expected']!=r['expected']:raise ValueError('Scenario source value mismatch')
            observed_code=source_record['cli_exit_code'] if r['kind']=='正常系' else source_record['observed_exit_code']
            if observed_code!=r['exit_code']:raise ValueError('Scenario exit code mismatch')
            expected_plans[('Sprint実行ケース',prep['sprint']+'/'+r['id'])]={'区分':'Sprint実行ケース','計画ID':prep['sprint']+'/'+r['id'],'名称':r['title'],'状態':r['verdict'],'評価基準':r['expected'],'評価要約':r['measured'],'対象技術':r['rejection_layer'],'残課題・制約':r['judgment_scope'],'関連項目ID':[r['case_id']],'資料・版・出典':r['evidence']}
        for c in expected_execution_commands(prep):
            expected_plans[('Sprint実行コマンド',prep['sprint']+'/'+c['id'])]={'区分':'Sprint実行コマンド','計画ID':prep['sprint']+'/'+c['id'],'名称':c['title'],'状態':'保存証跡から取得','評価要約':'終了コード '+str(c['exit_code'])+'／'+c['started_at']+' ～ '+c['completed_at'],'準備手順':c['command'],'検証目的':c['role'],'資料・版・出典':{'path':c['record'],'sha256':c['sha256']},'関連項目ID':[c['case_id']]}
        for index,o in enumerate(prep.get('execution_options',[])):
            expected_plans[('Sprintコマンド解説',prep['sprint']+'/'+str(index+1))]={'区分':'Sprintコマンド解説','計画ID':prep['sprint']+'/'+str(index+1),'名称':o['option'],'評価要約':o['description'],'状態':'実行済み条件の解説'}
        for index,section in enumerate(prep.get('execution_report',{}).get('sections',[])):
            expected_plans[('Sprint検証報告',prep['sprint']+'/'+str(index+1))]={'区分':'Sprint検証報告','計画ID':prep['sprint']+'/'+str(index+1),'名称':section['heading'],'評価要約':section['body'],'状態':prep['status'],'関連項目ID':prep['case_ids']}
        if prep.get('goal_assessment'):
            goal=prep['goal_assessment']
            expected_plans[('Sprint Goal評価',prep['sprint'])]={'区分':'Sprint Goal評価','計画ID':prep['sprint'],'名称':'Sprint Goal（個別合否とは別評価）','検証目的':prep['goal'],'状態':goal['status'],'評価要約':goal['reason'],'残課題・制約':goal['owner_decision'],'関連項目ID':prep['case_ids']}
        for t in prep['targets']:
            key=prep['sprint']+'/'+t['topic']
            expected_plans[('Sprint準備観点',key)]={'区分':'Sprint準備観点','計画ID':key,'名称':t['title'],'計画優先度':t['priority'],'対象技術':t['tools'],'検証範囲':t['input_ids'],'評価基準':t['acceptance'],'状態':t.get('assessment',{}).get('status',prep['status']),'評価要約':t.get('assessment',{}).get('result',''),'関連項目ID':[t['case_id']],'資料・版・出典':[refs[id] for id in t['reference_ids']],'準備手順':t['steps'],'開始条件':t['start_condition']}
    if payload['summary']!=summaries:raise ValueError('Summary mismatch')
    for g in d['completion_gates']:expected_plans[('総合完了条件',g['id'])]={'区分':'総合完了条件','計画ID':g['id'],'名称':g['title'],'状態':g['decision'],'関連項目ID':g['case_ids'],'補助証拠ID':g.get('supporting_case_ids',[]),'対応範囲':g.get('scope_note','')}
    classifications={}
    for plan in [None]+[p['id'] for p in d['plans']]:
        rows=[]
        for category in d['evaluation_categories']:
            cs=[c for c in source.values() if (plan is None or c['plan_id']==plan) and (c['evaluation_target'],c['verification_method'])==(category['evaluation_target'],category['verification_method'])]
            row={**category,'total':len(cs),**{s:sum(c['final_status']==s for c in cs) for s in ['合格','不合格','未検証','対象外']}};rows.append(row)
            kind='評価区分' if plan is None else '計画別評価区分';key=category['id'] if plan is None else plan+'/'+category['id']
            expected_plans[(kind,key)]={'区分':kind,'計画ID':key,'名称':row['title'],'評価対象':row['evaluation_target'],'検証方法（計画）':row['verification_method'],'項目数':row['total'],**{s:row[s] for s in ['合格','不合格','未検証','対象外']}}
        if sum(r['total'] for r in rows)!=sum(plan is None or c['plan_id']==plan for c in source.values()):raise ValueError('Incomplete evaluation classification')
        classifications[plan]=rows
    if payload['category_summary']!=classifications[None] or payload['category_by_plan']!={k:v for k,v in classifications.items() if k is not None}:raise ValueError('Classification summary mismatch')
    for r in d['references']:expected_plans[('参照資料',r['id'])]={'区分':'参照資料','計画ID':r['id'],'名称':r['section'],'資料・版・出典':r}
    for p in d['drive_principles']:expected_plans[('DRIVE',p['letter'])]={'区分':'DRIVE','計画ID':p['letter'],'名称':p['name'],'検証目的':p['meaning'],'資料・版・出典':p['management']}
    expected_plans[('出典','DRIVE')]={'区分':'出典','計画ID':'DRIVE','資料・版・出典':d['drive_source']}
    compare(plans,expected_plans,'Excel plan')
    tips=records(sheets[SHEETS[2]],['区分','ID']);expected_tips={}
    for r in d['issues']:expected_tips[('課題',r['id'])]={'区分':'課題','ID':r['id'],'名称':r['title'],'対象項目ID':r['case_ids'],'優先度':r['priority'],'状態':r['status'],'理由・原因':r['reason'],'開始条件':r['start_condition'],'必要な承認':r['required_approval'],'必要証跡':r['required_evidence']}
    for r in d['tips']:expected_tips[('Tips',r['id'])]={'区分':'Tips','ID':r['id'],'名称':r['kind'],'対象項目ID':r['case_ids'],'理由・原因':r['cause'],'原因種別':r['cause_type'],'変更・対処':r['change'],'成功条件':r['success_condition'],'残課題・制約':r['limitation']+(' 関連Tips：'+'、'.join(r['related_tip_ids']) if r.get('related_tip_ids') else '')+('\n公式参照：'+'／'.join(id+'：'+(refs[id]['url'] or refs[id]['local'])+'；'+refs[id]['version']+'；'+refs[id]['checked_at'] for id in r['reference_ids']) if r.get('reference_ids') else ''),'証跡':r['evidence']}
    compare(tips,expected_tips,'Excel tips')
    db_ids=[m['case_id'] for m in d['legacy_mapping'] if m['old_id'] in ['S1-04-01-001','S1-04-01-002']]
    if len(db_ids)!=2 or db_ids[0]!=db_ids[1]:raise ValueError('DB retry counted twice')
    if built:
        for prep in d.get('sprint_preparations',[]):
            plan_page=VisibleEvaluations();plan_page.feed((ROOT/'site/docs/testing/plans.html').read_text());body=normalize(' '.join(plan_page.all_parts))
            strings=[prep[k] for k in ['sprint','theme','goal','status','scope','versions','expectation_policy']]+list(prep['environment'].values())+prep['start_gates']+prep['completion_criteria']+prep['command_templates']+list(prep['evaluation_axes'].values())+list(prep['drive_application'].values())
            for t in prep['targets']:strings += [t[k] for k in ['title','case_id','priority','tools','start_condition']]+t['steps']+t['acceptance']+t['reference_ids']
            if prep.get('goal_assessment'):strings+=list(prep['goal_assessment'].values())
            for t in prep['targets']:strings+=list(t.get('assessment',{}).values())
            for r in prep['inputs']:strings+=list(r.values())
            for asset in prep.get('database_assets',[]):
                strings += [asset[k] for k in ['cache_path','db_path','db_sha256','metadata_path','metadata_sha256','recorded_at','provenance','source_record','source_record_sha256','status']]
                if normalize(json.dumps(asset['metadata'],ensure_ascii=False,indent=2)) not in normalize(''.join(plan_page.all_parts)):raise ValueError('Built preparation DB metadata mismatch: '+asset['id'])
            for stage in prep.get('comparison_sequence',[]):
                strings += [stage[k] for k in ['phase','title','db_asset_id','cache_path','status']]+stage['steps']+stage['acceptance']
            for n in prep.get('negative_cases',[]):
                strings += [n[k] for k in ['title','case_id','cache_path','mutation','rejection_layer','status']]+n['steps']+n['acceptance']
            if prep.get('negative_case_review'):strings += [str(v) for v in prep['negative_case_review'].values()]
            missing=next((value for value in strings if normalize(value) not in body),None)
            if missing is not None:raise ValueError('Built preparation content mismatch: '+prep['sprint']+' / '+str(missing)[:300])
            number=int(prep['sprint'].split()[-1])
            sprint=VisibleEvaluations();sprint.feed((ROOT/f'site/docs/sprints/sprint-{number:02d}.html').read_text());sprint_body=normalize(' '.join(sprint.all_parts))
            if any(normalize(prep[k]) not in sprint_body for k in ['theme','status','goal']):raise ValueError('Built sprint entry mismatch')
            if prep.get('execution_report'):
                report_html=(ROOT/f'site/docs/verification/sprint{number}-report.html').read_text()
                report=VisibleEvaluations();report.feed(report_html);report_body=normalize(' '.join(report.all_parts))
                required=[prep['status'],prep['goal']]+prep['case_ids']+[r['heading'] for r in prep['execution_report']['sections']]
                if prep.get('goal_assessment'):required+=list(prep['goal_assessment'].values())
                for r in prep.get('scenario_results',[]):required+=[r['title'],r['measured'],r['verdict'],r['judgment_scope'],r['rejection_layer']]+r['expected']
                for o in prep.get('execution_options',[]):required += [o['option'],o['description']]
                if any(normalize(v) not in report_body for v in required):raise ValueError('Built Sprint report mismatch: '+prep['sprint'])
                if prep.get('execution_command_refs'):
                    check_marked(report_html,'data-execution-command','data-execution-command-value',{c['id']:{'command':c['command']} for c in expected_execution_commands(prep)})
                hrefs={urljoin('https://local/docs/verification/sprint'+str(number)+'-report.html',href) for href in report.hrefs}
                for r in prep.get('scenario_results',[]):
                    for evidence in r['evidence']:
                        if 'https://local/'+evidence['path'] not in hrefs:raise ValueError('Missing direct scenario evidence link: '+r['id'])
        found={}
        for p in d['plans']:
            html=(ROOT/f'site/docs/testing/plan-{p["id"][-1].lower()}.html').read_text()
            parser=VisibleEvaluations();parser.feed(html)
            check_marked(html,'data-function-group','data-function-value',{g['id']:function_counts[g['id']] for g in p['function_groups']})
            check_marked(html,'data-category','data-category-value',{r['id']:{k:r[k] for k in ['title','evaluation_target','verification_method','total','合格','不合格','未検証','対象外']} for r in classifications[p['id']]})
            body=normalize(' '.join(parser.all_parts))
            if p.get('learning'):
                check_marked(html,'data-command-id','data-command-value',{c['id']:{'command':c['command']} for c in learning[p['id']]})
                glossary_body=body
                if p['id']=='TP-A':
                    glossary_html=(ROOT/'site/docs/glossary.html').read_text()
                    glossary_parser=VisibleEvaluations()
                    glossary_parser.feed(glossary_html)
                    glossary_body=normalize(' '.join(glossary_parser.all_parts))
                    glossary_anchors=re.findall(r'\bid="(term-[^"<>]+)"',glossary_html)
                    expected_anchors={'term-'+term['id'] for term in p['learning']['glossary']}
                    if set(glossary_anchors)!=expected_anchors or len(glossary_anchors)!=len(expected_anchors):
                        raise ValueError('Built glossary anchor mismatch')
                for term in p['learning']['glossary']:
                    if normalize(term['explanation']) not in glossary_body:
                        raise ValueError('Built glossary mismatch: '+term['id'])
            if p.get('executive'):
                check_marked(html,'data-feature','data-feature-value',{f['id']:{k:f[k] for k in ['title','availability','result','business_value','conditions']} for f in p['executive']['features']})
                check_marked(html,'data-executive','data-executive-value',{p['id']:{k:p['executive'][k] for k in ['decision','headline','confirmed','business_value','limitations','conditions']}})
            for field in ['title','generation','product_goal','research_question','purpose','scope','evaluation_criteria','completion','phase','boundary','result_summary','can_use','limitations']:
                if normalize(p[field]) not in body:raise ValueError('Built plan metadata differs: '+p['id']+' / '+field)
            for value in [*p['technologies'],*p['evaluation_axes'].values()]:
                if normalize(value) not in body:raise ValueError('Built plan evaluation criteria differ')
            if set(found)&set(parser.rows):raise ValueError('Duplicate built case')
            found.update(parser.rows)
        if found.keys()!=source.keys():raise ValueError('Built HTML case ID mismatch')
        for id,values in expected_actual.items():
            if any(normalize(found[id].get(k,''))!=normalize(v) for k,v in values.items()):raise ValueError('Built HTML differs: '+id)
        for name in ['index.html','docs/testing/index.html']:
            html=(ROOT/'site'/name).read_text();parser=VisibleEvaluations();parser.feed(html)
            if parser.counts!={k:str(v) for k,v in counts.items()}:raise ValueError('Built overview count mismatch: '+name)
            check_marked(html,'data-product-goal','data-goal-value',{p['id']:{'product_goal':p['product_goal'],'total':sum(c['plan_id']==p['id'] for c in source.values()),**{status:sum(c['plan_id']==p['id'] and c['final_status']==status for c in source.values()) for status in ['合格','不合格','未検証','対象外']}} for p in d['plans']})
            check_marked(html,'data-outlook','data-outlook-value',{r['sprint']:{'summary':r['summary'],'status':r['status']} for r in outlook})
            check_marked(html,'data-category','data-category-value',{r['id']:{k:r[k] for k in ['title','evaluation_target','verification_method','total','合格','不合格','未検証','対象外']} for r in classifications[None]})
            check_marked(html,'data-gate','data-gate-value',{g['id']:{'case_ids':'、'.join(g['case_ids']),**({'supporting_case_ids':'、'.join(g['supporting_case_ids'])} if 'supporting_case_ids' in g else {}),**({'scope_note':g['scope_note']} if g.get('scope_note') else {}),'decision':g['decision']} for g in d['completion_gates']})
        tips_page=VisibleEvaluations();tips_page.feed((ROOT/'site/docs/testing/issues.html').read_text());tips_body=normalize(' '.join(tips_page.all_parts))
        for record,fields in [(r,['title','reason','start_condition','required_approval','required_evidence']) for r in d['issues']]+[(r,['kind','cause','change','success_condition','limitation']) for r in d['tips']]:
            if any(normalize(record[k]) not in tips_body for k in fields):raise ValueError('Built tips/issues differ: '+record['id'])
        urls=[r['local'] for r in d['references'] if r.get('local')]+[t['evidence'] for t in d['tips']]
        for o in obs.values():
            urls+=re.findall(r'\[[^\]]+\]\(([^)]+)\)',o['evidence'])
            urls+=['/'+e['path'] for e in o.get('evidence_files',[])]
        for href in urls:
            if href.startswith(('http://','https://')):continue
            u=urlsplit(urljoin('https://local/docs/testing/plan-a.html',href));path=unquote(u.path)
            if path.endswith('.md'):path=path[:-3]+'.html'
            target=ROOT/'site'/path.lstrip('/')
            if not target.is_file():raise ValueError('Collapsed reference missing: '+href)
            if u.fragment and path.endswith('.html') and unquote(u.fragment) not in set(re.findall(r'\bid="([^"<>]+)"',target.read_text())):raise ValueError('Collapsed anchor missing: '+href)
    return {'sheets':list(SHEETS),'cases':len(source),'plans':len(d['plans']),'counts':counts,'preparations':[{'sprint':p['sprint'],'cases':len(p['case_ids']),'topics':len(p['targets']),'execution_authorized':p['execution_authorized']} for p in d.get('sprint_preparations',[])],'classifications':classifications[None],'gate_roles_checked':True,'excel_presentation_checked':True,'db_retry_counted':1,'old_ids_preserved':len(d['legacy_mapping']),'metadata_and_tips_checked':True,'built_html_checked':built,'result':'passed'}


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--built',action='store_true');args=p.parse_args();print(json.dumps(check(args.built),ensure_ascii=False))


if __name__=='__main__':main()
