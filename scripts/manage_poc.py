#!/usr/bin/env python3
"""PoC管理データからWikiとXLSXを決定的に生成する。PoCは実行しない。"""
import argparse
from datetime import datetime
import posixpath
import subprocess
import sys
from collections import Counter
import hashlib
import io
import json
from pathlib import Path
import re
import zipfile
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'management/poc/achernar.json'
NS = 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'
FIELDS = [('検証目的','purpose'),('公式文書・該当箇所・対象版','reference_locator'),('期待値の根拠','expectation_basis'),('前提条件・入力','preconditions'),('実行手順','procedure'),('期待結果','expected'),('公式仕様との差異','spec_difference'),('利用可否・制約','availability'),('備考・技術Tips','notes')]


def load(path=None):
    path = SOURCE if path is None else Path(path)
    data = json.loads(path.read_text())
    validate(data)
    original=(ROOT/'docs/verification/sprint1-test-cases.md').read_bytes()
    if hashlib.sha256(original).hexdigest()!=data['legacy_source_sha256']:
        raise ValueError('Historical source digest mismatch')
    parts=re.split(r'^#### (S1-\d{2}-\d{2}-\d{3})：[^\n]+\n',original.decode(),flags=re.M)
    frozen={}
    for old_id,body in zip(parts[1::2],parts[2::2]):
        fields=dict(re.findall(r'^\| ([^|]+) \| (.+) \|$',body,flags=re.M));fields.pop('記録項目',None);frozen[old_id]=fields
    if {a['old_id']:a['fields'] for a in data['legacy_archive']}!=frozen:
        raise ValueError('Legacy archive differs from frozen source')
    for o in data['observations']:
        if o['id'] not in {m['observation_id'] for m in data['legacy_mapping']}:
            for evidence in o['evidence_files']:
                target=ROOT/evidence['path']
                if any(parent.is_symlink() for parent in [target,*target.parents]) or not target.is_file() or hashlib.sha256(target.read_bytes()).hexdigest()!=evidence['sha256']:
                    raise ValueError('Execution evidence file mismatch')
    return data


def validate(d):
    def indexed(key):
        records=d[key]; ids=[r['id'] for r in records]
        if len(ids)!=len(set(ids)): raise ValueError('Duplicate ID: '+key)
        return {r['id']:r for r in records}
    plans=indexed('plans');cases=indexed('cases');obs=indexed('observations');refs=indexed('references')
    for key in ['issues','tips','completion_gates']: indexed(key)
    for c in cases.values():
        if c['plan_id'] not in plans or not re.fullmatch(re.escape(c['plan_id'])+r'-\d{2}-\d{2}-\d{3}',c['id']): raise ValueError('Invalid plan/case ID')
        if c['id']!=f"{c['plan_id']}-{c['major']}-{c['middle']}-{c['minor']}": raise ValueError('Hierarchy mismatch')
        if any(not c.get(k) for _,k in FIELDS): raise ValueError('Missing required case field')
        if not c['reference_ids'] or set(c['reference_ids'])-refs.keys(): raise ValueError('Unknown reference')
        if set(c['related_plan_ids'])-plans.keys(): raise ValueError('Unknown related plan')
        if c['final_status'] not in ['合格','不合格','未検証','対象外']: raise ValueError('Unknown verdict')
        for oid in c['observation_ids']:
            if oid not in obs or obs[oid]['case_id']!=c['id']: raise ValueError('Broken observation link')
        selected=c['selected_observation']
        if selected and selected not in c['observation_ids']: raise ValueError('Unlinked selected observation')
        if c['final_status'] in ['合格','不合格']:
            if not selected or obs[selected]['status']!=c['final_status'] or obs[selected]['expectation_revision']!=c['revision']: raise ValueError('Unsubstantiated verdict')
        if not c['final_reason']: raise ValueError('Missing verdict reason')
    for o in obs.values():
        if o['case_id'] not in cases or o['id'] not in cases[o['case_id']]['observation_ids']: raise ValueError('Orphan observation')
        if not o['evidence'] or not o['result']: raise ValueError('Missing execution evidence')
    archive={r['old_id']:r for r in d['legacy_archive']}
    old=[m['old_id'] for m in d['legacy_mapping']]
    if len(old)!=len(set(old)) or set(old)!={a['old_id'] for a in d['legacy_archive']}: raise ValueError('Incomplete legacy migration')
    mapped=set()
    def evidence_text(text,folder):
        def replace(m):
            label,path=m.groups()
            if '://' not in path and not path.startswith('#'):path=posixpath.normpath(posixpath.join(folder,path))
            return '['+label+']('+path+')'
        return re.sub(r'\[([^\]]+)\]\(([^)]+)\)',replace,text)
    for m in d['legacy_mapping']:
        if m['case_id'] not in cases or m['observation_id'] not in obs:raise ValueError('Broken migration')
        o=obs[m['observation_id']];f=archive[m['old_id']]['fields']
        if o.get('legacy_id')!=m['old_id'] or o['case_id']!=m['case_id'] or m['old_status']!=f['テスト判定']:raise ValueError('Broken migration')
        if o['result']!=f['実機結果'] or o['status']!=f['テスト判定'] or evidence_text(o['evidence'],'docs/testing')!=evidence_text(f['証跡・考察'],'docs/verification'):
            raise ValueError('Historical observation changed')
        mapped.add(o['id'])
    for o in obs.values():
        if o['id'] in mapped:continue
        if o.get('legacy_id') is not None:raise ValueError('New execution must not impersonate legacy record')
        if o['status'] not in ['合格','不合格']:raise ValueError('Execution must have observed verdict')
        for field in ['sprint','kind','cause_type','expectation_revision','expected_snapshot','run_ids','evidence_files']:
            if not o.get(field):raise ValueError('Missing new execution field: '+field)
        try:
            stamp=datetime.fromisoformat(o['observed_at'])
            if stamp.tzinfo is None:raise ValueError()
        except (KeyError,ValueError,TypeError):raise ValueError('Execution timestamp must include timezone') from None
        if not isinstance(o['run_ids'],list) or not all(isinstance(x,str) and x.strip() for x in o['run_ids']):raise ValueError('Invalid run IDs')
        if not isinstance(o['evidence_files'],list):raise ValueError('Missing evidence file list')
        for evidence in o['evidence_files']:
            path=evidence.get('path','')
            if not path.startswith('results/') or '\\' in path or any(x.startswith('.') or not x for x in path.split('/')) or not re.fullmatch(r'[a-f0-9]{64}',evidence.get('sha256','')):
                raise ValueError('Invalid execution evidence reference')
        c=cases[o['case_id']]
        if o['expectation_revision']==c['revision'] and o['expected_snapshot']!=c['expected']:raise ValueError('Expectation changed without revision')
        if o['status']=='不合格' and not o.get('cause'):raise ValueError('Missing failure cause')
        if o['status']=='合格' and not o.get('success_conditions'):raise ValueError('Missing success conditions')
        for field in ['cause','change']:
            if field not in o:raise ValueError('Missing cause/change record')
    for key in ['issues','tips','completion_gates']:
        for r in d[key]:
            if set(r['case_ids'])-cases.keys(): raise ValueError('Unknown linked case: '+key)
    for s in d['sprint_links']:
        if s['plan_id'] not in plans: raise ValueError('Unknown sprint plan')


def flat(v):
    if isinstance(v,list): return '、'.join(flat(x) for x in v)
    if isinstance(v,dict): return json.dumps(v,ensure_ascii=False,sort_keys=True)
    return '' if v is None else str(v)


def table(headers,rows):
    def cell(x):
        if isinstance(x,dict): x='\n'.join(k+'：'+flat(v) for k,v in x.items())
        return flat(x).replace('|','&#124;').replace('\n','<br>')
    return '\n'.join(['| '+' | '.join(headers)+' |','| '+' | '.join(['---']*len(headers))+' |']+['| '+' | '.join(cell(x) for x in row)+' |' for row in rows])+'\n'


def summary(d):
    return [[p['id'],p['title'],len(cs),*[Counter(c['final_status'] for c in cs)[s] for s in ['合格','不合格','未検証','対象外']],p['review_status']] for p in d['plans'] for cs in [[c for c in d['cases'] if c['plan_id']==p['id']]]]



def evaluation_rows(d):
    """WikiとExcelに共通する現在の評価行。履歴と選択された現在値を分離する。"""
    observations={o['id']:o for o in d['observations']}
    rows=[]
    for c in d['cases']:
        selected=observations.get(c['selected_observation'])
        rows.append({**c, 'actual_result':selected['result'] if selected else ('評価対象の実行履歴が未選択です。' if c['observation_ids'] else '未実施。実機結果なし。'),
                     'history':[observations[i] for i in c['observation_ids']]})
    return rows


def evaluation_payload(d,digest):
    return {'source_sha256':digest,'plans':d['plans'],'rows':evaluation_rows(d),
            'summary':summary(d),'issues':d['issues'],'tips':d['tips'],'references':d['references'],
            'gates':d['completion_gates'],'review_status':d['review_status'],
            'counts':{'total':len(d['cases']),**{s:sum(c['final_status']==s for c in d['cases']) for s in ['合格','不合格','未検証','対象外']}},
            'migration':{'old':len(d['legacy_mapping']),'migrated':len({m['case_id'] for m in d['legacy_mapping']}),'added':len(d['cases'])-len({m['case_id'] for m in d['legacy_mapping']})}}


SHEET_NAMES = ('総合・個別テスト計画','テスト項目・評価結果','技術課題・制約・Tips')
PLAN_COLUMNS=[('計画ID','id'),('名称','title'),('研究課題','research_question'),('検証目的','purpose'),('対象技術','technologies'),('検証範囲','scope'),('評価基準','evaluation_criteria'),('完了条件','completion'),('位置付け','phase'),('主管と境界','boundary'),('9評価軸','evaluation_axes'),('状態','review_status'),('評価要約','result_summary'),('利用できる範囲','can_use'),('残課題・制約','limitations')]
CASE_COLUMNS=[('項目ID','id'),('計画ID','plan_id'),('項目名','title'),('期待結果','expected'),('実機結果','actual_result'),('最終判定','final_status'),('利用可否・制約','availability'),('大項目','major_name'),('中項目','middle_name'),('小項目','minor'),('検証目的','purpose'),('判定根拠','final_reason'),('期待値根拠','expectation_basis'),('公式文書・対象版','reference_locator'),('前提条件','preconditions'),('手順','procedure'),('仕様差異','spec_difference'),('備考・Tips','notes'),('選択履歴','selected_observation'),('実施Sprint','executed_sprints'),('候補Sprint','planned_sprints'),('期待値改訂','revision')]


# Excel表示専用。管理JSONやWiki本文の値は変更しない。
EXCEL_LABELS={'id':'参照ID','url':'公式URL','section':'該当箇所','version':'対象バージョン','checked_at':'確認日','local':'保存資料','title':'資料名','sha256':'SHA-256','path':'証跡パス'}
EXCEL_PRIORITY=(
 ['区分','計画ID','名称','検証目的','評価要約','状態','項目数','合格','不合格','未検証','対象外','残課題・制約'],
 ['項目ID','大項目','中項目','小項目','項目名','公式文書・対象版','期待値根拠','公式参照URL・版・該当箇所','期待結果','実機結果','最終判定','備考・Tips'],
 ['区分','ID','名称','理由・原因','変更・対処','成功条件','残課題・制約','開始条件'])

def excel_text(value):
    if isinstance(value,list):return '\n'.join(excel_text(v) for v in value)
    if isinstance(value,dict):return '\n'.join(EXCEL_LABELS.get(k,k)+'：'+excel_text(v) for k,v in value.items())
    return '' if value is None else str(value)


def excel_tables(d,digest):
    counts=Counter(c['final_status'] for c in d['cases']);sums={r[0]:r for r in summary(d)}
    headers=['区分']+[h for h,k in PLAN_COLUMNS]+['項目数','合格','不合格','未検証','対象外','関連項目ID','資料・版・出典']
    def plan_record(kind,values):return [kind]+[excel_text(values.get(h,'')) for h in headers[1:]]
    plans=[headers,plan_record('総合',{'計画ID':'Achernar','名称':d['title'],'検証目的':d['principles'],'状態':d['review_status'],'項目数':len(d['cases']),**{s:counts[s] for s in ['合格','不合格','未検証','対象外']},'資料・版・出典':'management/poc/achernar.json SHA-256: '+digest})]
    for p in d['plans']:
        row={h:p[k] for h,k in PLAN_COLUMNS};row.update(dict(zip(['項目数','合格','不合格','未検証','対象外'],sums[p['id']][2:7])))
        plans.append(plan_record('個別計画',row))
    for g in d['completion_gates']:plans.append(plan_record('総合完了条件',{'計画ID':g['id'],'名称':g['title'],'状態':g['decision'],'関連項目ID':g['case_ids']}))
    for r in d['references']:plans.append(plan_record('参照資料',{'計画ID':r['id'],'名称':r['section'],'資料・版・出典':r}))
    for p in d['drive_principles']:plans.append(plan_record('DRIVE',{'計画ID':p['letter'],'名称':p['name'],'検証目的':p['meaning'],'資料・版・出典':p['management']}))
    plans.append(plan_record('出典',{'計画ID':'DRIVE','資料・版・出典':d['drive_source']}))
    obs={o['id']:o for o in d['observations']};refs={r['id']:r for r in d['references']}
    cases=[[h for h,k in CASE_COLUMNS]+['現在の証跡','全履歴ID・過去判定','旧ID','公式参照URL・版・該当箇所']]
    for r in evaluation_rows(d):
        o=obs.get(r['selected_observation']);evidence='' if o is None else o['evidence']
        if o and o.get('evidence_files'):evidence+=' '+excel_text(o['evidence_files'])
        cases.append([excel_text(r[k]) for h,k in CASE_COLUMNS]+[evidence,excel_text([o['id']+': '+o['status']+' / 期待値改訂 '+o['expectation_revision'] for o in r['history']]),excel_text([m['old_id'] for m in d['legacy_mapping'] if m['case_id']==r['id']]),excel_text([refs[id] for id in r['reference_ids']])])
    headers3=['区分','ID','名称','対象項目ID','優先度','状態','理由・原因','原因種別','変更・対処','成功条件','残課題・制約','開始条件','必要証跡','証跡']
    tips=[headers3]
    for r in d['issues']:tips.append(['課題',r['id'],r['title'],excel_text(r['case_ids']),r['priority'],r['status'],r['reason'],'','','','',r['start_condition'],r['required_evidence'],''])
    for t in d['tips']:tips.append(['Tips',t['id'],t['kind'],excel_text(t['case_ids']),'','',t['cause'],t['cause_type'],t['change'],t['success_condition'],t['limitation'],'','',t['evidence']])
    tables=[]
    for name,rows,priority in zip(SHEET_NAMES,[plans,cases,tips],EXCEL_PRIORITY):
        order=[rows[0].index(h) for h in priority]+[i for i,h in enumerate(rows[0]) if h not in priority]
        tables.append((name,[[row[i] for i in order] for row in rows]))
    return tables

def workbook(sheets):
    """OOXML inline stringsのみ。数式の解釈を避け、依存ライブラリを追加しない。"""
    files={}
    def xml(name,body):files[name]=('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'+body).encode()
    def col(n):
        s=''
        while n:n,r=divmod(n-1,26);s=chr(65+r)+s
        return s
    overrides=[]
    for i,(name,rows) in enumerate(sheets,1):
        body=[]
        for r,row in enumerate(rows,1):
            cells=[]
            for c,value in enumerate(row,1):
                t=flat(value)
                if len(t)>32767:raise ValueError('Excel cell exceeds limit')
                cells.append(f'<c r="{col(c)}{r}" s="{1 if r==1 else 0}" t="inlineStr"><is><t xml:space="preserve">{escape(t)}</t></is></c>')
            body.append(f'<row r="{r}">'+''.join(cells)+'</row>')
        end=f'{col(len(rows[0]))}{len(rows)}'
        widths={'区分':16,'項目ID':27,'計画ID':15,'項目名':40,'名称':38,'ID':20,'期待結果':56,'実機結果':56,'最終判定':12,'項目数':10,'合格':10,'不合格':10,'未検証':10,'対象外':10}
        priority=EXCEL_PRIORITY[SHEET_NAMES.index(name)] if name in SHEET_NAMES else rows[0]
        detail_start=len(priority)+1
        columns=''.join(f'<col min="{n}" max="{n}" width="{widths.get(h,36)}" customWidth="1"{' hidden="1" outlineLevel="1"' if n>=detail_start else ''}/>' for n,h in enumerate(rows[0],1))
        xml(f'xl/worksheets/sheet{i}.xml',f'<worksheet xmlns="{NS}"><sheetPr><outlinePr summaryRight="1"/></sheetPr><dimension ref="A1:{end}"/><sheetViews><sheetView workbookViewId="0"><pane xSplit="3" ySplit="1" topLeftCell="D2" activePane="bottomRight" state="frozen"/></sheetView></sheetViews><sheetFormatPr defaultRowHeight="15" outlineLevelCol="1"/><cols>{columns}<col min="{len(rows[0])+1}" max="{len(rows[0])+1}" width="3" customWidth="1" collapsed="1"/></cols><sheetData>'+''.join(body)+f'</sheetData><autoFilter ref="A1:{end}"/></worksheet>')
        overrides.append(f'<Override PartName="/xl/worksheets/sheet{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>')
    xml('xl/styles.xml',f'<styleSheet xmlns="{NS}"><fonts count="2"><font><sz val="11"/><name val="Calibri"/></font><font><b/><sz val="11"/><name val="Calibri"/></font></fonts><fills count="2"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill></fills><borders count="1"><border/></borders><cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs><cellXfs count="2"><xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0" applyAlignment="1"><alignment vertical="top" wrapText="1"/></xf><xf numFmtId="0" fontId="1" fillId="0" borderId="0" xfId="0" applyAlignment="1"><alignment vertical="top" wrapText="1"/></xf></cellXfs><cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles></styleSheet>')
    xml('xl/workbook.xml',f'<workbook xmlns="{NS}" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets>'+''.join(f'<sheet name="{escape(name)}" sheetId="{i}" r:id="rId{i}"/>' for i,(name,_) in enumerate(sheets,1))+'</sheets></workbook>')
    relns='http://schemas.openxmlformats.org/package/2006/relationships'
    reltype='http://schemas.openxmlformats.org/officeDocument/2006/relationships/'
    xml('xl/_rels/workbook.xml.rels',f'<Relationships xmlns="{relns}">'+''.join(f'<Relationship Id="rId{i}" Type="{reltype}worksheet" Target="worksheets/sheet{i}.xml"/>' for i in range(1,len(sheets)+1))+f'<Relationship Id="styles" Type="{reltype}styles" Target="styles.xml"/></Relationships>')
    xml('_rels/.rels',f'<Relationships xmlns="{relns}"><Relationship Id="root" Type="{reltype}officeDocument" Target="xl/workbook.xml"/></Relationships>')
    xml('[Content_Types].xml','<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/><Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>'+''.join(overrides)+'</Types>')
    stream=io.BytesIO()
    with zipfile.ZipFile(stream,'w',compression=zipfile.ZIP_DEFLATED) as z:
        for path,content in sorted(files.items()):
            info=zipfile.ZipInfo(path,date_time=(1980,1,1,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;z.writestr(info,content)
    return stream.getvalue()


def outputs(d,digest):
    result={}
    banner=f'> `management/poc/achernar.json`から自動生成。直接編集禁止。データSHA-256: `{digest}`。{d["review_status"]}。生成処理はPoCを実行しません。\n\n'
    def page(name,title,body):result[f'docs/testing/{name}.md']=(f'# {title}\n\n'+banner+body).encode()
    sh=['計画ID','計画','項目数','合格','不合格','未検証','対象外','レビュー状態']
    page('index','Achernar総合PoCテスト計画',
         'Sprintは時間軸の活動管理、テスト計画は技術領域の評価単位です。計画・項目とSprintを多対多で関連付け、計画別に評価します。\n\n'+
         '基本方針: '+flat(d['principles'])+'。\n\nDRIVE思想: '+d['drive_definition']+' [参照元]('+d['drive_source']['url']+')\n\n'+table(['力','正式名称','行動原則の要約','管理項目との対応'],[[p['letter'],p['name'],p['meaning'],p['management']] for p in d['drive_principles']])+'\n実践サイクル: '+d['drive_cycle']+'。人間が評価・最終判断と責任を担います。\n\n'+
         'A〜Dの4計画を維持する提案です。DB・台帳はA、推論はB、API/MCPはC、規範・監査・共通検証方法はDを主管とし、関連計画から参照します。独立Eは追加せずDの共通基盤として扱い、負荷が大きくなれば分離を再検討します。\n\n'+
         '既存ロードマップ10テーマをA（01/02/03/07）、B（05）、C（04/06）、D（08/09/10）へ対応。09のDB操作はA、遮断・観測条件はDが主管です。Bや本格エージェント・OPA導入をv0.1必須条件へ追加したものではありません。\n\n'+
         '## 完了条件との対応\n\n'+table(['条件ID','Achernar完了条件','対応項目','判断'],[[g['id'],g['title'],g['case_ids'],g['decision']] for g in d['completion_gates']])+
         '\n## レビュー用資料\n\n- [個別テスト計画](./plans.md)\n- [大中小項目・詳細](./items.md)\n- [計画別評価サマリー](./summary.md)\n- [旧41項目との対応](./migration.md)\n- [検証課題・技術Tips](./issues.md)\n- [Sprint対応表](./sprints.md)\n- [共通データ・Excel/Wiki運用](../guide/test-management.md)\n- [Excel出力](/downloads/achernar-tests.xlsx)\n\n'+
         '## 実行前の条件\n\n公式版・該当箇所・正解データ・閾値・手順が未定の項目は実行可能な計画として完了扱いしません。9評価軸について機能・精度・性能・リソース・セキュリティ・閉域網・拡張性・運用性・再現性の対象と対象外を実行前に明記します。実行は設計レビュー後の別途指示が必要です。\n')
    body=''
    for p in d['plans']:
        body+=f"## {p['id']}：{p['title']}\n\n"+table(['項目','内容'],[[k,p[v]] for k,v in [('研究課題','research_question'),('検証目的','purpose'),('対象技術','technologies'),('検証範囲','scope'),('評価基準','evaluation_criteria'),('完了条件','completion'),('位置付け','phase'),('主管と境界','boundary'),('9評価軸','evaluation_axes'),('状態','review_status')]])+'\n'
    page('plans','個別テスト計画一覧',body)
    stats=Counter(c['final_status'] for c in d['cases'])
    migrated=len({m['case_id'] for m in d['legacy_mapping']})
    migration_note=f"旧{len(d['legacy_mapping'])}項目は{migrated}評価目的へ統合、将来課題{len(d['cases'])-migrated}項目を追加し計{len(d['cases'])}項目です。"
    page('summary','テスト計画別評価サマリー',table(sh,summary(d))+'\n集計単位は主管計画の一意な項目IDです。履歴回数・関連計画には加算しません。'+migration_note+'旧Sprint対象外'+str(sum(m['old_status']=='対象外' for m in d['legacy_mapping']))+'項目は今後の技術計画の対象として管理します。\n\n'+str(stats['合格'])+'件の合格は保存証跡の限定判定です。計画全体・公式仕様全面適合・Achernar完了の合格ではありません。設計レビューと計画別の利用判断は未完了です。\n')
    body=table(['計画','大項目','中項目','小項目ID・名称','最終判定'],[[c['plan_id'],c['major']+' '+c['major_name'],c['middle']+' '+c['middle_name'],f"[{c['id']}：{c['title']}](#{c['id'].lower()})",c['final_status']] for c in d['cases']])+'\n'
    obs={o['id']:o for o in d['observations']};refs={r['id']:r for r in d['references']}
    for c in d['cases']:
        body+=f"## {c['id']}：{c['title']} {{#{c['id'].lower()}}}\n\n"
        rows=[['計画・分類',f"{c['plan_id']} / {c['major']} {c['major_name']} / {c['middle']} {c['middle_name']} / {c['minor']}"],['期待値改訂',c['revision']]]+[[h,c[k]] for h,k in FIELDS]
        for rid in c['reference_ids']:
            r=refs[rid];rows.append(['参照 '+rid,(f"[公式文書]({r['url']}) " if r['url'] else '公式URL未選定／自作資料 ')+r['section']+'；'+r['version']+'；確認日 '+r['checked_at']+(f"；[保存参照]({r['local']})" if r['local'] else '')])
        rows += [['実施Sprint',c['executed_sprints'] or '未実施'],['候補Sprint',c['planned_sprints'] or '未割当'],['最終判定',c['final_status']],['判定根拠・選択履歴',c['final_reason']+' '+flat(c['selected_observation'])],['関連計画',c['related_plan_ids']]]
        body+=table(['管理項目','内容'],rows)+'\n'
        body+=table(['履歴ID・旧ID','実機結果','判定','原因・変更・成功条件','証跡'],[[o['id']+' / '+(o.get('legacy_id') or '新規実行'),o['result'],o['status'],o['cause']+' / '+o['change']+' / '+o['success_conditions'],o['evidence']] for o in [obs[i] for i in c['observation_ids']]]) if c['observation_ids'] else '実機履歴なし。未実行。\n'
        body+='\n'
    page('items','大中小分類・テスト項目と実行履歴',body)
    page('migration','旧41項目と新IDの対応', '旧版の文書・判定・証跡は変更しません。DB初回失敗と再試行成功だけを同じ目的へ統合し、他の項目を削除していません。\n\n'+table(['旧ID','新項目ID','履歴ID','旧判定','原本'],[[m['old_id'],m['case_id'],m['observation_id'],m['old_status'],f"[旧項目]({m['source']})"] for m in d['legacy_mapping']]))
    page('issues','検証課題・技術Tips', '## 検証課題\n\n'+table(['課題ID','課題・理由','対象ID','優先度・状態','開始条件','必要証跡'],[[i['id'],i['title']+'：'+i['reason'],i['case_ids'],i['priority']+'・'+i['status'],i['start_condition'],i['required_evidence']] for i in d['issues']])+'\n## 技術Tips\n\n'+table(['Tips ID','対象ID','原因種別・原因','変更','成功条件','制約・証跡'],[[t['id'],t['case_ids'],t['kind']+'／'+t['cause_type']+'：'+t['cause'],t['change'],t['success_condition'],t['limitation']+f" [証跡]({t['evidence']})"] for t in d['tips']]))
    page('sprints','Sprintとテスト計画の対応',table(['Sprint','計画ID','関係','状態'],[[s['sprint'],s['plan_id'],s['relation'],s['status']] for s in d['sprint_links']])+'\nSprint 1のA/B/C/Dへの関連は、旧対象外項目の整理を含みます。B/C/Dの新規実行を意味しません。項目ごとの実施Sprintは実行履歴、候補Sprintは別欄で管理します。未割当は着手の許可ではありません。\n')
    result['public/downloads/achernar-tests.xlsx']=workbook(excel_tables(d,digest))
    payload=evaluation_payload(d,digest)
    result['docs/.vitepress/components/evaluation-data.json']=(json.dumps(payload,ensure_ascii=False,indent=2)+'\n').encode()
    # 旧URL・詳細資料は維持し、現行評価の入口を先頭に追加する。
    db_case_id=next(m['case_id'] for m in d['legacy_mapping'] if m['old_id']=='S1-04-01-001')
    db_status=next(c['final_status'] for c in d['cases'] if c['id']==db_case_id)
    for name in ['plans','items','summary','issues','migration','sprints']:
        key=f'docs/testing/{name}.md'
        text=result[key].decode();split=text.index('\n\n')+2
        text=text[:split]+f'> 過去判定は履歴です。現在の機能評価は[総合評価](./index.md)・各計画ページを参照してください。DB初回取得の現在の判定は{db_status}です。再試験を含め同一目的の1項目として集計します。\n\n'+text[split:]
        result[key]=text.encode()
    page('index','総合テスト計画・評価','<EvaluationOverview />\n')
    for p in d['plans']:
        slug='plan-'+p['id'][-1].lower()
        page(slug,'テスト計画'+p['id'][-1]+'：'+p['title'],f'<PlanEvaluation plan-id="{p["id"]}" />\n')
        key=f'docs/testing/{slug}.md'
        result[key]=('---\naside: false\n---\n'+result[key].decode()).encode()

    for key in ['docs/testing/index.md']+[f'docs/testing/plan-{p["id"][-1].lower()}.md' for p in d['plans']]:
        result[key]=result[key].replace(banner.encode(),b'')
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--check',action='store_true');parser.add_argument('--refresh',action='store_true',help='生成後にWikiビルドと整合検査まで実行');args=parser.parse_args()
    if args.check and args.refresh:parser.error('--check and --refresh cannot be combined')
    raw=SOURCE.read_bytes();d=load();generated=outputs(d,hashlib.sha256(raw).hexdigest());bad=[]
    for name,content in generated.items():
        path=ROOT/name
        if path.is_symlink():raise ValueError('Symbolic generated output forbidden')
        if args.check:
            if not path.exists() or path.read_bytes()!=content:bad.append(name)
        else:path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(content)
    if bad:raise ValueError('Generated output differs: '+', '.join(bad))
    if args.refresh:
        subprocess.run(['npm','run','docs:build'],cwd=ROOT,check=True)
    print(f'{"Checked" if args.check else "Generated"}: {len(d["cases"])} cases, {len(d["observations"])} observations, {len(generated)} Wiki/Excel outputs')


if __name__=='__main__':main()
