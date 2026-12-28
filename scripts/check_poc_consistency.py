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
import xml.etree.ElementTree as ET
import zipfile
from urllib.parse import urljoin, urlsplit, unquote

ROOT=Path(__file__).resolve().parents[1]
NS={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
SHEETS=('総合・個別テスト計画','テスト項目・評価結果','技術課題・制約・Tips')


def text(value):
    if isinstance(value,list):return '\n'.join(text(x) for x in value)
    if isinstance(value,dict):
        labels={'id':'参照ID','url':'公式URL','section':'該当箇所','version':'対象バージョン','checked_at':'確認日','local':'保存資料','title':'資料名','sha256':'SHA-256','path':'証跡パス'}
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
        super().__init__(convert_charrefs=True);self.rows={};self.case=None;self.key=None;self.tag=None;self.details=0;self.parts=[];self.counts={};self.all_parts=[];self.ignored=0
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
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


def normalize(s):return re.sub(r'\s+',' ',s.replace('`','')).strip()


def compare(actual,expected,label):
    if set(actual)!=set(expected):raise ValueError(label+' record ID mismatch')
    columns=set().union(*(set(v) for v in expected.values()))
    if any(set(row)!=columns for row in actual.values()):raise ValueError(label+' column mismatch')
    for id,values in expected.items():
        for col in columns:
            if actual[id].get(col)!=text(values.get(col,'')):raise ValueError(f'{label} mismatch: {id} / {col}')


def check(built=False):
    raw=(ROOT/'management/poc/achernar.json').read_bytes();d=json.loads(raw);digest=hashlib.sha256(raw).hexdigest()
    payload=json.loads((ROOT/'docs/.vitepress/components/evaluation-data.json').read_text())
    if payload['source_sha256']!=digest:raise ValueError('Wiki data version mismatch')
    source={c['id']:c for c in d['cases']};obs={o['id']:o for o in d['observations']}
    if len(source)!=len(d['cases']) or len(obs)!=len(d['observations']):raise ValueError('Duplicate source ID')
    wiki={r['id']:r for r in payload['rows']}
    if len(wiki)!=len(payload['rows']) or source.keys()!=wiki.keys():raise ValueError('Wiki case ID mismatch')
    for key,source_key in [('plans','plans'),('issues','issues'),('tips','tips'),('references','references'),('gates','completion_gates'),('review_status','review_status')]:
        if payload[key]!=d[source_key]:raise ValueError('Wiki metadata mismatch: '+key)
    sheets=read_sheets(ROOT/'public/downloads/achernar-tests.xlsx')
    excel=records(sheets[SHEETS[1]],['項目ID']);expected_excel={};expected_actual={}
    fields={'項目ID':'id','計画ID':'plan_id','大項目':'major_name','中項目':'middle_name','小項目':'minor','項目名':'title','検証目的':'purpose','期待結果':'expected','最終判定':'final_status','利用可否・制約':'availability','判定根拠':'final_reason','期待値根拠':'expectation_basis','公式文書・対象版':'reference_locator','前提条件':'preconditions','手順':'procedure','仕様差異':'spec_difference','備考・Tips':'notes','選択履歴':'selected_observation','実施Sprint':'executed_sprints','候補Sprint':'planned_sprints','期待値改訂':'revision'}
    refs={r['id']:r for r in d['references']}
    for id,c in source.items():
        selected=obs.get(c['selected_observation']);actual=selected['result'] if selected else ('評価対象の実行履歴が未選択です。' if c['observation_ids'] else '未実施。実機結果なし。');history=[obs[x] for x in c['observation_ids']]
        expected_row={**c,'actual_result':actual,'history':history}
        if wiki[id]!=expected_row:raise ValueError('Wiki evaluation mismatch: '+id)
        values={col:c[key] for col,key in fields.items()};values['実機結果']=actual
        values['現在の証跡']=('' if selected is None else selected['evidence'])+(' '+text(selected['evidence_files']) if selected and selected.get('evidence_files') else '')
        values['全履歴ID・過去判定']=[o['id']+': '+o['status']+' / 期待値改訂 '+o['expectation_revision'] for o in history]
        values['旧ID']=[m['old_id'] for m in d['legacy_mapping'] if m['case_id']==id]
        values['公式参照URL・版・該当箇所']=[refs[r] for r in c['reference_ids']]
        expected_excel[(id,)]=values
        expected_actual[id]={'expected':c['expected'],'actual_result':actual,'final_status':c['final_status']}
    compare(excel,expected_excel,'Excel evaluation')
    counts={'total':len(source),**{s:sum(c['final_status']==s for c in source.values()) for s in ['合格','不合格','未検証','対象外']}}
    if payload['counts']!=counts:raise ValueError('Wiki counts mismatch')
    migration={'old':len(d['legacy_mapping']),'migrated':len({m['case_id'] for m in d['legacy_mapping']})}
    migration['added']=len(source)-migration['migrated']
    if payload['migration']!=migration:raise ValueError('Migration counts mismatch')
    plans=records(sheets[SHEETS[0]],['区分','計画ID']);expected_plans={};summaries=[]
    plan_fields={'計画ID':'id','名称':'title','研究課題':'research_question','検証目的':'purpose','対象技術':'technologies','検証範囲':'scope','評価基準':'evaluation_criteria','完了条件':'completion','位置付け':'phase','主管と境界':'boundary','9評価軸':'evaluation_axes','状態':'review_status','評価要約':'result_summary','利用できる範囲':'can_use','残課題・制約':'limitations'}
    expected_plans[('総合','Achernar')]={'区分':'総合','計画ID':'Achernar','名称':d['title'],'検証目的':d['principles'],'状態':d['review_status'],'項目数':len(source),**{s:counts[s] for s in ['合格','不合格','未検証','対象外']},'資料・版・出典':'management/poc/achernar.json SHA-256: '+digest}
    for p in d['plans']:
        cs=[c for c in source.values() if c['plan_id']==p['id']];n=Counter(c['final_status'] for c in cs)
        values={'区分':'個別計画',**{col:p[key] for col,key in plan_fields.items()},'項目数':len(cs),**{s:n[s] for s in ['合格','不合格','未検証','対象外']}}
        expected_plans[('個別計画',p['id'])]=values
        summaries.append([p['id'],p['title'],len(cs),*[n[s] for s in ['合格','不合格','未検証','対象外']],p['review_status']])
        if f'plan-id="{p["id"]}"' not in (ROOT/f'docs/testing/plan-{p["id"][-1].lower()}.md').read_text():raise ValueError('Missing plan view')
    if payload['summary']!=summaries:raise ValueError('Summary mismatch')
    for g in d['completion_gates']:expected_plans[('総合完了条件',g['id'])]={'区分':'総合完了条件','計画ID':g['id'],'名称':g['title'],'状態':g['decision'],'関連項目ID':g['case_ids']}
    for r in d['references']:expected_plans[('参照資料',r['id'])]={'区分':'参照資料','計画ID':r['id'],'名称':r['section'],'資料・版・出典':r}
    for p in d['drive_principles']:expected_plans[('DRIVE',p['letter'])]={'区分':'DRIVE','計画ID':p['letter'],'名称':p['name'],'検証目的':p['meaning'],'資料・版・出典':p['management']}
    expected_plans[('出典','DRIVE')]={'区分':'出典','計画ID':'DRIVE','資料・版・出典':d['drive_source']}
    compare(plans,expected_plans,'Excel plan')
    tips=records(sheets[SHEETS[2]],['区分','ID']);expected_tips={}
    for r in d['issues']:expected_tips[('課題',r['id'])]={'区分':'課題','ID':r['id'],'名称':r['title'],'対象項目ID':r['case_ids'],'優先度':r['priority'],'状態':r['status'],'理由・原因':r['reason'],'開始条件':r['start_condition'],'必要証跡':r['required_evidence']}
    for r in d['tips']:expected_tips[('Tips',r['id'])]={'区分':'Tips','ID':r['id'],'名称':r['kind'],'対象項目ID':r['case_ids'],'理由・原因':r['cause'],'原因種別':r['cause_type'],'変更・対処':r['change'],'成功条件':r['success_condition'],'残課題・制約':r['limitation'],'証跡':r['evidence']}
    compare(tips,expected_tips,'Excel tips')
    db_ids=[m['case_id'] for m in d['legacy_mapping'] if m['old_id'] in ['S1-04-01-001','S1-04-01-002']]
    if len(db_ids)!=2 or db_ids[0]!=db_ids[1]:raise ValueError('DB retry counted twice')
    if built:
        found={}
        for p in d['plans']:
            parser=VisibleEvaluations();parser.feed((ROOT/f'site/docs/testing/plan-{p["id"][-1].lower()}.html').read_text())
            body=normalize(' '.join(parser.all_parts))
            for field in ['title','research_question','purpose','scope','evaluation_criteria','completion','phase','boundary','result_summary','can_use','limitations']:
                if normalize(p[field]) not in body:raise ValueError('Built plan metadata differs: '+p['id']+' / '+field)
            for value in [*p['technologies'],*p['evaluation_axes'].values()]:
                if normalize(value) not in body:raise ValueError('Built plan evaluation criteria differ')
            if set(found)&set(parser.rows):raise ValueError('Duplicate built case')
            found.update(parser.rows)
        if found.keys()!=source.keys():raise ValueError('Built HTML case ID mismatch')
        for id,values in expected_actual.items():
            if any(normalize(found[id].get(k,''))!=normalize(v) for k,v in values.items()):raise ValueError('Built HTML differs: '+id)
        for name in ['index.html','docs/testing/index.html']:
            parser=VisibleEvaluations();parser.feed((ROOT/'site'/name).read_text())
            if parser.counts!={k:str(v) for k,v in counts.items()}:raise ValueError('Built overview count mismatch: '+name)
        tips_page=VisibleEvaluations();tips_page.feed((ROOT/'site/docs/testing/issues.html').read_text());tips_body=normalize(' '.join(tips_page.all_parts))
        for record,fields in [(r,['title','reason','start_condition','required_evidence']) for r in d['issues']]+[(r,['kind','cause','change','success_condition','limitation']) for r in d['tips']]:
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
    return {'sheets':list(SHEETS),'cases':len(source),'plans':len(d['plans']),'counts':counts,'db_retry_counted':1,'old_ids_preserved':len(d['legacy_mapping']),'metadata_and_tips_checked':True,'built_html_checked':built,'result':'passed'}


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--built',action='store_true');args=p.parse_args();print(json.dumps(check(args.built),ensure_ascii=False))


if __name__=='__main__':main()
