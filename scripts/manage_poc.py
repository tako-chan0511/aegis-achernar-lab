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
import shlex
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
    for plan in data['plans']:
        if plan.get('learning'):learning_commands(plan)
    for prep in data.get('sprint_preparations',[]):
        recorded_execution_commands(prep)
        verify_execution_scenarios(prep)
    return data


def evidence_bytes(path):
    target=ROOT/path
    if any(p.is_symlink() for p in [target,*target.parents]) or not target.is_file():raise ValueError('Invalid learning evidence path')
    return target.read_bytes()


def learning_commands(plan):
    result=[]
    for ref in plan.get('learning',{}).get('command_sources',[]):
        raw=evidence_bytes(ref['record'])
        if hashlib.sha256(raw).hexdigest()!=ref['sha256']:raise ValueError('Learning command evidence hash mismatch')
        source=json.loads(raw)
        commands=source if isinstance(source,list) else source.get('commands',[])
        record=source if ref.get('root_record') else commands[ref['index']]
        command=record.get('command')
        if command is None:command=shlex.join(record['argv'])
        elif isinstance(command,list):command=shlex.join(command)
        if not isinstance(command,str) or not command:raise ValueError('Missing recorded command')
        for name in ref['inputs']+ref['outputs']+ref['logs']:evidence_bytes(name)
        result.append({**ref,'pointer':('' if ref.get('root_record') else '/'+str(ref['index']) if isinstance(source,list) else '/commands/'+str(ref['index'])),'command':command,'exit_code':record['exit_code'],'started_at':(record.get('started_at') or record['started']),
                       'environment_recorded':'virtual_env_override' in record,'virtual_env_override':record.get('virtual_env_override'),
                       'run_exit_code':source.get('exit_code') if isinstance(source,dict) else None})
    return result



def recorded_execution_commands(prep):
    result=[]
    for ref in prep.get('execution_command_refs',[]):
        raw=evidence_bytes(ref['record'])
        if hashlib.sha256(raw).hexdigest()!=ref['sha256']:raise ValueError('Execution command evidence hash mismatch')
        record=json.loads(raw)
        result.append({**ref,'argv':record['argv'],'command':shlex.join(record['argv']),'exit_code':record['exit_code'],'started_at':record['started_at'],'completed_at':record['completed_at']})
    return result


def verify_execution_scenarios(prep):
    for item in prep.get('scenario_results',[]):
        raw=evidence_bytes(item['record'])
        if hashlib.sha256(raw).hexdigest()!=item['record_sha256']:raise ValueError('Scenario record hash mismatch')
        source=json.loads(raw)
        entry=source[item['record_collection']][item['record_index']]
        code=entry['cli_exit_code'] if item['kind']=='正常系' else entry['observed_exit_code']
        if source['exit_code']!=0 or entry!=item['observed_values'] or entry['expected']!=item['expected'] or code!=item['exit_code']:raise ValueError('Scenario differs from saved execution')
        if item['verdict']!='合格' or entry['status'] not in ['正常系の期待条件を充足','期待する異常拒否を確認']:raise ValueError('Unsubstantiated scenario verdict')
        for evidence in item['evidence']:
            if hashlib.sha256(evidence_bytes(evidence['path'])).hexdigest()!=evidence['sha256']:raise ValueError('Scenario evidence hash mismatch')


def evidence_links(items):
    return '／'.join('['+item['label']+'](../../'+item['path']+')' for item in items)


def execution_report_markdown(prep,d,banner):
    number=int(prep['sprint'].split()[-1])
    body=table(['項目','実行状況'],[['Sprint Goal',prep['goal']],['状態',prep['status']],['入力固定',prep.get('input_freeze',{})],['Goal評価',prep.get('goal_assessment',{})]])+'\n'
    body+=f"## {len(prep['targets'])}観点と{len(prep['case_ids'])}つの個別テスト\n\n"+table(['観点','対応ID','優先度','観点評価','実機結果・制約'],[[t['title'],t['case_id'],t['priority'],t.get('assessment',{}).get('status','未検証'),t.get('assessment',{}).get('result','未実施')] for t in prep['targets']])+'\n'
    body+=table(['テストID','現在判定','適用期待値改訂','判定根拠・利用条件'],[[c['id'],c['final_status'],c['revision'],c['final_reason']+' '+c['availability']] for c in d['cases'] if c['id'] in prep['case_ids']])+'\n'
    if prep.get('scenario_results'):
        body+='## 全8ケースの期待結果・実測結果・判定・直接証跡\n\n'
        body+='ケース数8とテストID数3は別の集計です。負のテストの終了1は、指定の拒否を確認した場合に限り合格としています。\n\n'
        for item in prep['scenario_results']:
            body+='### '+item['id']+'：'+item['title']+' {#s3-case-'+item['id'].lower()+'}\n\n'
            body+='対象：['+item['case_id']+'](../testing/plan-a.md#'+item['case_id'].lower()+')。'+evidence_links(item['evidence'])+'\n\n'
            body+=table(['項目','内容'],[['種別',item['kind']],['期待結果',item['expected']],['実測結果',item['measured']],['判定',item['verdict']],['判定範囲',item['judgment_scope']],['終了コード',item['exit_code']],['観測した拒否層',item['rejection_layer']],['Trivy起動',item['trivy_invoked']],['実測日時',item['observed_at']]])+'\n'
    for section in prep['execution_report']['sections']:
        body+='## '+section['heading']+'\n\n'+section['body']+'\n\n'
        if section.get('include_commands'):
            body+='### 初心者向け：何を実行したコマンドか\n\n以下は8ケースの主処理です。版確認等を含む全工程は各実行記録へ保存しています。Trivyの終了0は安全の証明ではなく、異常系の終了1は期待した拒否の確認です。\n\n'
            for command in recorded_execution_commands(prep):
                body+='#### '+command['id']+'：'+command['title']+'\n\n'+command['role']+'\n\n'
                body+='[実行コマンドの原記録](../../'+command['record']+')。終了コード '+str(command['exit_code'])+'。'+command['started_at']+' ～ '+command['completed_at']+'。\n\n'
                body+='<div data-execution-command="'+command['id']+'"><pre class="recorded-command"><code data-execution-command-value="command">'+escape(command['command'])+'</code></pre></div>\n\n'
                attached=[{'label':label,'path':path} for label,key in [('入力','inputs'),('出力','outputs'),('ログ','logs')] for path in command[key]]
                body+=evidence_links(attached)+'\n\n'
            body+='### オプションの意味と指定理由\n\n'+table(['コマンド・オプション','初心者向け解説'],[[o['option'],o['description']] for o in prep.get('execution_options',[])])+'\n'
    return (f'# Sprint {number}：実機検証結果・DRIVE分析\n\n'+banner+body).encode()


def validate(d):
    def indexed(key):
        records=d[key]; ids=[r['id'] for r in records]
        if len(ids)!=len(set(ids)): raise ValueError('Duplicate ID: '+key)
        return {r['id']:r for r in records}
    plans=indexed('plans');cases=indexed('cases');obs=indexed('observations');refs=indexed('references')
    assigned=[];group_ids=[]
    for p in plans.values():
        if not p.get('generation') or not p.get('product_goal'):raise ValueError('Missing Product Goal')
        for g in p['function_groups']:
            group_ids.append(g['id'])
            if not re.fullmatch(p['id'][-1]+r'-\d{2}',g['id']) or not g['title'] or not g['items']:raise ValueError('Invalid function group')
            for item in g['items']:
                if not item['middle'] or not item['minor']:raise ValueError('Missing function hierarchy')
                id=item['case_id']
                if id is None:
                    if p['id']=='TP-A' or '候補' not in item['minor']:raise ValueError('Invalid function candidate')
                elif id not in cases or cases[id]['plan_id']!=p['id']:raise ValueError('Invalid function assignment')
                else:assigned.append(id)
    if len(group_ids)!=len(set(group_ids)) or len(assigned)!=len(set(assigned)) or set(assigned)!=set(cases):raise ValueError('Incomplete or duplicate function assignment')
    view=d['management_view']
    if view['active_plan_id'] not in plans:raise ValueError('Invalid active Product Goal')
    for item in view['sprint_outlook']:
        if set(item['case_ids'])-cases.keys():raise ValueError('Unknown outlook case')
        if any(cases[id]['plan_id']!=view['active_plan_id'] for id in item['case_ids']):raise ValueError('Invalid outlook plan')
    categories=indexed('evaluation_categories')
    pairs=[(r.get('evaluation_target'),r.get('verification_method')) for r in categories.values()]
    if not categories or len(set(pairs))!=len(pairs) or any(not all([r.get('title'),*pair]) for r,pair in zip(categories.values(),pairs)):
        raise ValueError('Invalid evaluation categories')
    for key in ['issues','tips','completion_gates']: indexed(key)
    for c in cases.values():
        if c['plan_id'] not in plans or not re.fullmatch(re.escape(c['plan_id'])+r'-\d{2}-\d{2}-\d{3}',c['id']): raise ValueError('Invalid plan/case ID')
        if c['id']!=f"{c['plan_id']}-{c['major']}-{c['middle']}-{c['minor']}": raise ValueError('Hierarchy mismatch')
        if any(not c.get(k) for _,k in FIELDS): raise ValueError('Missing required case field')
        if (c.get('evaluation_target'),c.get('verification_method')) not in pairs:raise ValueError('Unknown evaluation classification')
        if not c['reference_ids'] or set(c['reference_ids'])-refs.keys(): raise ValueError('Unknown reference')
        if set(re.findall(r'\bREF-[A-Z][A-Z0-9-]*\b',c['reference_locator']))-set(c['reference_ids']):raise ValueError('Reference locator/ID mismatch')
        if set(c['related_plan_ids'])-plans.keys(): raise ValueError('Unknown related plan')
        if c['final_status'] not in ['合格','不合格','未検証','対象外']: raise ValueError('Unknown verdict')
        for oid in c['observation_ids']:
            if oid not in obs or obs[oid]['case_id']!=c['id']: raise ValueError('Broken observation link')
        selected=c['selected_observation']
        if selected and selected not in c['observation_ids']: raise ValueError('Unlinked selected observation')
        if c['final_status'] in ['合格','不合格']:
            if not selected or obs[selected]['status']!=c['final_status'] or obs[selected]['expectation_revision']!=c['revision']: raise ValueError('Unsubstantiated verdict')
        if not c['final_reason']: raise ValueError('Missing verdict reason')
        revisions=c.get('expectation_revisions',[])
        if len({r['revision'] for r in revisions})!=len(revisions) or any(not r.get('expected') or not r.get('reason') or r['revision']==c['revision'] for r in revisions):
            raise ValueError('Invalid expectation revision history')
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
    for tip in d['tips']:
        if set(tip.get('reference_ids',[]))-refs.keys():raise ValueError('Unknown Tips reference')
        if set(tip.get('related_tip_ids',[]))-{t['id'] for t in d['tips']} or tip['id'] in tip.get('related_tip_ids',[]):raise ValueError('Invalid related Tips reference')
    for g in d['completion_gates']:
        support=g.get('supporting_case_ids',[])
        if not isinstance(support,list) or set(support)-cases.keys():raise ValueError('Unknown supporting case')
        if len(g['case_ids'])!=len(set(g['case_ids'])) or len(support)!=len(set(support)) or set(support)&set(g['case_ids']):raise ValueError('Overlapping gate roles')
        if support and not g.get('scope_note'):raise ValueError('Missing gate scope')
    if any(not i.get('required_approval') for i in d['issues']):raise ValueError('Missing issue approval boundary')
    for prep in d.get('sprint_preparations',[]):
        assets=prep.get('database_assets',[])
        asset_ids=[a['id'] for a in assets]
        if len(asset_ids)!=len(set(asset_ids)):raise ValueError('Duplicate preparation DB asset')
        for asset in assets:
            for key in ['db_sha256','metadata_sha256','source_record_sha256']:
                if not re.fullmatch('[a-f0-9]{64}',asset.get(key,'')):raise ValueError('Invalid preparation DB hash')
            if not isinstance(asset.get('metadata',{}).get('Version'),int):raise ValueError('Missing preparation DB metadata schema')
        for stage in prep.get('comparison_sequence',[]):
            if stage['db_asset_id'] not in asset_ids or set(stage['case_ids'])-set(prep['case_ids']):raise ValueError('Invalid preparation comparison stage')
    for prep in d.get('sprint_preparations',[]):
        negatives=prep.get('negative_cases',[])
        if not negatives:continue
        review=prep['negative_case_review']
        if review['normal_case_count']!=len(prep.get('comparison_sequence',[])) or review['negative_case_count']!=len(negatives) or review['total_case_count']!=review['normal_case_count']+len(negatives):raise ValueError('Preparation scenario counts mismatch')
        if len({n['scenario'] for n in negatives})!=len(negatives):raise ValueError('Duplicate preparation negative scenario')
        for n in negatives:
            if n['case_id'] not in prep['case_ids'] or n['rejection_layer'] not in ['Trivyエラー','SHA-256検査で拒否']:raise ValueError('Invalid preparation negative scenario')
            if n['trivy_invoked_in_plan']!=(n['rejection_layer']=='Trivyエラー'):raise ValueError('Negative scenario rejection layer mismatch')
    for prep in d.get('sprint_preparations',[]):
        scenario_ids=[r['id'] for r in prep.get('scenario_results',[])]
        if len(scenario_ids)!=len(set(scenario_ids)):raise ValueError('Duplicate execution scenario')
        for r in prep.get('scenario_results',[]):
            if r['case_id'] not in prep['case_ids'] or r['kind'] not in ['正常系','異常系'] or r['verdict'] not in ['合格','不合格']:raise ValueError('Invalid execution scenario')
            if r['record_collection'] not in ['stages','cases'] or not r['record'].startswith('results/'):raise ValueError('Invalid scenario evidence locator')
        if scenario_ids and len(scenario_ids)!=prep['negative_case_review']['total_case_count']:raise ValueError('Execution scenario count mismatch')
    preparation_sprints=set()
    for prep in d.get('sprint_preparations',[]):
        if prep['sprint'] in preparation_sprints:raise ValueError('Duplicate sprint preparation')
        preparation_sprints.add(prep['sprint'])
        if prep['plan_id'] not in plans or not prep.get('goal') or not prep.get('status'):raise ValueError('Invalid preparation plan')
        if not isinstance(prep.get('execution_authorized'),bool):raise ValueError('Missing execution permission')
        if ('計画レビュー待ち' in prep['status'] or ('レビュー待ち' in prep['status'] and not prep.get('execution_report'))) and prep['execution_authorized']:raise ValueError('Preparation is not execution approval')
        if prep.get('expectations_adopted') and not prep.get('approval_basis'):raise ValueError('Expectation adoption requires explicit approval basis')
        goal=prep.get('goal_assessment')
        if goal and (goal.get('status') not in ['評価中','未達','達成'] or not goal.get('reason') or not goal.get('owner_decision')):raise ValueError('Invalid Sprint Goal assessment')
        selected=prep['case_ids'];support=prep.get('supporting_case_ids',[])
        if len(selected)!=len(set(selected)) or set(selected+support)-cases.keys() or set(selected)&set(support):raise ValueError('Invalid preparation case scope')
        if any(cases[id]['plan_id']!=prep['plan_id'] or prep['sprint'] not in cases[id]['planned_sprints'] for id in selected):raise ValueError('Unlinked preparation case')
        inputs={r['id'] for r in prep['inputs']}
        if len(inputs)!=len(prep['inputs']) or any(not r.get(k) for r in prep['inputs'] for k in ['title','design','oracle','readiness']):raise ValueError('Invalid preparation inputs')
        topics=set()
        for target in prep['targets']:
            if target['topic'] in topics or target['case_id'] not in selected:raise ValueError('Invalid preparation topic')
            topics.add(target['topic'])
            if target['priority'] not in ['P0','P1','P2'] or not target['reference_ids'] or set(target['reference_ids'])-refs.keys():raise ValueError('Invalid preparation references or priority')
            if not target['input_ids'] or set(target['input_ids'])-inputs:raise ValueError('Unknown preparation input')
            if any(not target.get(k) for k in ['title','tools','steps','acceptance','start_condition']):raise ValueError('Incomplete preparation target')
        if {r['case_id'] for r in prep['targets']}!=set(selected):raise ValueError('Preparation case coverage mismatch')
        if set(prep['evaluation_axes'])!=set(plans[prep['plan_id']]['evaluation_axes']):raise ValueError('Incomplete preparation evaluation axes')
        if any(not prep.get(k) for k in ['expectation_policy','environment','versions','command_templates','start_gates','completion_criteria','drive_application']):raise ValueError('Incomplete preparation boundaries')
    for s in d['sprint_links']:
        if s['plan_id'] not in plans: raise ValueError('Unknown sprint plan')
    issue_ids={i['id'] for i in d['issues']}
    for p in plans.values():
        learning=p.get('learning')
        if learning:
            ids=[t['id'] for t in learning['glossary']]
            if len(ids)!=len(set(ids)) or any(not re.fullmatch('[a-z][a-z0-9-]*',id) for id in ids):raise ValueError('Invalid glossary ID')
            for t in learning['glossary']:
                if not t.get('label') or not t.get('aliases') or not t.get('explanation'):raise ValueError('Incomplete glossary term')
            for ref in learning['command_sources']:
                if not re.fullmatch('[a-f0-9]{64}',ref.get('sha256','')):raise ValueError('Missing learning evidence digest')
                if not ref['record'].startswith('results/') or not ref['record'].endswith('.json') or not isinstance(ref['index'],int) or ref['index']<0:raise ValueError('Invalid command source')
                if set(ref['case_ids'])-cases.keys() or any(cases[id]['plan_id']!=p['id'] for id in ref['case_ids']):raise ValueError('Invalid command case link')
                for path in [ref['record'],*ref['inputs'],*ref['outputs'],*ref['logs']]:
                    if not path.startswith(('results/','samples/')) or any(part in {'..','.cache','.exchange','.git'} for part in path.split('/')):raise ValueError('Private learning link')
        e=p.get('executive')
        if not e:continue
        if any(not e.get(k) for k in ['decision','headline','confirmed','business_value','limitations','conditions','features','issue_impacts','next_checks']):raise ValueError('Incomplete executive summary')
        if e['decision'] not in ['確認範囲で条件付き利用可','利用判断保留']:raise ValueError('Unsupported executive decision')
        if e['decision']=='確認範囲で条件付き利用可' and not any(f['availability']=='条件付き利用可' for f in e['features']):raise ValueError('Unsubstantiated executive decision')
        impact_ids=[i['issue_id'] for i in e['issue_impacts']]
        if len(impact_ids)!=len(set(impact_ids)):raise ValueError('Duplicate executive issue')
        covered=set();seen=set()
        for f in e['features']:
            if f['id'] in seen or not re.fullmatch('[a-z][a-z0-9-]*',f['id']):raise ValueError('Invalid executive feature ID')
            seen.add(f['id'])
            if any(not f.get(k) for k in ['title','availability','result','business_value','conditions','case_ids']):raise ValueError('Incomplete executive feature')
            if set(f['case_ids'])-cases.keys() or set(f['issue_ids'])-issue_ids:raise ValueError('Unknown executive evidence')
            if len(f['case_ids'])!=len(set(f['case_ids'])) or set(f['issue_ids'])-set(impact_ids):raise ValueError('Invalid executive evidence links')
            if any(cases[id]['plan_id']!=p['id'] or cases[id]['evaluation_target']!='対象技術' for id in f['case_ids']):raise ValueError('Executive feature requires owned technology evidence')
            if f['availability'] not in ['条件付き利用可','利用判断保留']:raise ValueError('Unsupported executive availability')
            if f['availability']=='条件付き利用可' and any(cases[id]['final_status']!='合格' for id in f['case_ids']):raise ValueError('Unsubstantiated executive availability')
            if f.get('evidence_basis')!={id:{k:cases[id][k] for k in ['revision','selected_observation','final_status']} for id in f['case_ids']}:raise ValueError('Stale executive evidence basis')
            covered.update(f['case_ids'])
        if covered!={id for id,c in cases.items() if c['plan_id']==p['id'] and c['evaluation_target']=='対象技術'}:raise ValueError('Incomplete executive technology coverage')
        for item in e['issue_impacts']:
            if item['issue_id'] not in issue_ids or not item.get('impact'):raise ValueError('Invalid executive issue')
        for item in e['next_checks']:
            if not item.get('status') or not item.get('reason') or not item.get('title') or not item.get('issue_ids') or set(item['issue_ids'])-issue_ids:raise ValueError('Invalid executive next check')
            if set(item['issue_ids'])-set(impact_ids):raise ValueError('Unknown executive next-check link')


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


def category_summary(d,plan_id=None):
    result=[]
    for category in d['evaluation_categories']:
        cases=[c for c in d['cases'] if (plan_id is None or c['plan_id']==plan_id) and all(c[k]==category[k] for k in ['evaluation_target','verification_method'])]
        result.append({**category,'total':len(cases),**{s:sum(c['final_status']==s for c in cases) for s in ['合格','不合格','未検証','対象外']}})
    return result


def function_assignments(d):
    return {i['case_id']:{'function_major':g['id']+' '+g['title'],'function_middle':i['middle'],'function_minor':i['minor']}
            for p in d['plans'] for g in p['function_groups'] for i in g['items'] if i['case_id'] is not None}


def function_summary(d,plan_id):
    cases={c['id']:c for c in d['cases']};p=next(p for p in d['plans'] if p['id']==plan_id)
    def counts(ids):
        return {'total':len(ids),**{s:sum(cases[id]['final_status']==s for id in ids) for s in ['合格','不合格','未検証','対象外']}}
    result=[]
    for g in p['function_groups']:
        items=[{**i,**counts([i['case_id']] if i['case_id'] else [])} for i in g['items']]
        middles=[]
        for title in dict.fromkeys(i['middle'] for i in items):
            leaves=[i for i in items if i['middle']==title]
            middles.append({'title':title,'items':leaves,**counts([i['case_id'] for i in leaves if i['case_id']])})
        result.append({'id':g['id'],'title':g['title'],'middles':middles,**counts([i['case_id'] for i in items if i['case_id']])})
    return result


def sprint_outlook(d):
    preparations={p['sprint']:p for p in d.get('sprint_preparations',[])}
    return [{**s,'status':preparations[s['sprint']]['status'] if s['sprint'] in preparations else 'Done' if s['kind']=='実績要約' else s['kind']}
            for s in d['management_view']['sprint_outlook']]


def classification_table(d):
    return table(['評価区分','評価対象','検証方法（計画）','項目数','合格','不合格','未検証','対象外'],[[r[k] for k in ['title','evaluation_target','verification_method','total','合格','不合格','未検証','対象外']] for r in category_summary(d)])


def gates_table(d):
    return table(['条件ID','完了条件','必須条件対応ID','補助証拠ID','対応範囲','判断'],[[g['id'],g['title'],g['case_ids'],g.get('supporting_case_ids',[]),g.get('scope_note',''),g['decision']] for g in d['completion_gates']])


PREPARATION_COLUMNS=['準備計画','計画優先度','計画・対象版と公式資料','計画・期待結果','計画・検証手順','計画・ツールと入力','計画・開始条件']


def preparation_cells(d,case_id):
    refs={r['id']:r for r in d['references']};result={k:[] for k in PREPARATION_COLUMNS}
    for prep in d.get('sprint_preparations',[]):
        targets=[t for t in prep['targets'] if t['case_id']==case_id]
        if not targets:continue
        note='承認済み受入条件を現行改訂へ適用。過去期待値・履歴は保持。' if prep.get('expectations_adopted') else '受入条件はレビュー案。現行期待値は未変更。'
        result['準備計画'].append(prep['sprint']+'：'+prep['status']+'。'+note)
        result['計画優先度'].append(min(t['priority'] for t in targets))
        for target in targets:
            title=target['title']+'：'
            result['計画・対象版と公式資料'].append(title+prep['versions']+'\n'+excel_text([refs[id] for id in target['reference_ids']]))
            result['計画・期待結果'].append(title+excel_text(target['acceptance']))
            result['計画・検証手順'].append(title+excel_text(target['steps']))
            result['計画・ツールと入力'].append(title+target['tools']+'\n'+excel_text(target['input_ids']))
            result['計画・開始条件'].append(title+target['start_condition'])
    return {k:'\n'.join(v) for k,v in result.items()}


def preparation_markdown(prep):
    approved=prep.get('expectations_adopted',False)
    anchor=prep['sprint'].lower().replace(' ','-')+'-preparation'
    body=f'## {prep["sprint"]}：検証計画と実行状況 {{#{anchor}}}\n\n'
    body+=table(['項目','計画案'],[['テーマ',prep['theme']],['計画作成日',prep['prepared_at']],['状態',prep['status']],['Sprint Goal',prep['goal']],['対象ID',prep['case_ids']],['補助証拠（重複集計しない）',prep['supporting_case_ids']],['対象版',prep['versions']],['範囲',prep['scope']],['期待値の扱い',prep['expectation_policy']]])+'\n'
    if prep.get('goal_assessment'):
        body+='### Sprint Goalの評価（個別合否と別）\n\n'+table(['項目','内容'],list(prep['goal_assessment'].items()))+'\n'
    if prep.get('report_link'):body+='[実機検証の事実・差異分析・利用条件・実行証跡]('+prep['report_link']+')\n\n'
    body+='### 現在のWSL2環境\n\n'+table(['確認項目','事実・制約'],[[k,v] for k,v in [('確認日',prep['environment']['checked_at']),('確認範囲',prep['environment']['finding']),('環境',prep['environment']['os']),('既存ツール',prep['environment']['available']),('制約',prep['environment']['limitation']),('実施可否',prep['environment']['decision']),('必要な承認',prep['environment']['approval'])]])+'\n'
    body+='### 入力と独立正解の設計\n\n'+table(['入力ID','入力','作成・利用方法','正解と制約','準備状況'],[[r[k] for k in ['id','title','design','oracle','readiness']] for r in prep['inputs']])+'\n'
    for asset in prep.get('database_assets',[]):
        body+=f'### 固定DB資材 {asset["id"]}：{asset["title"]}\n\n'
        body+=table(['項目','保存記録に基づく固定値'],[['キャッシュ',asset['cache_path']],['DB本体',asset['db_path']],['DB SHA-256',asset['db_sha256']],['DBサイズ（bytes）',asset['db_bytes']],['metadata',asset['metadata_path']],['metadata SHA-256',asset['metadata_sha256']],['準備記録日時',asset['recorded_at']],['来歴',asset['provenance']],['記録元（配信リンクではない）',asset['source_record']],['記録元 SHA-256',asset['source_record_sha256']],['状態',asset['status']]])+'\n'
        body+='```json\n'+json.dumps(asset['metadata'],ensure_ascii=False,indent=2)+'\n```\n\n'
    if prep.get('comparison_sequence'):
        body+='### A→B→Aの照合条件'+('（実測結果反映済み）' if prep.get('scenario_results') else '（未実行）')+'\n\n'
        body+=table(['工程','資材','対象ID','専用作業キャッシュ','手順','受入条件','状態'],[[c['phase']+'：'+c['title'],c['db_asset_id'],c['case_ids'],c['cache_path'],c['steps'],c['acceptance'],c['status']] for c in prep['comparison_sequence']])+'\n'
    if prep.get('negative_case_review'):
        body+='### 正常系・異常系の件数と適用範囲\n\n'+table(['項目','確認状況'],list(prep['negative_case_review'].items()))+'\n'
    if prep.get('negative_cases'):
        body+='### 異常系5ケース（全てTP-A-04-03-001、'+('実測結果反映済み' if prep.get('scenario_results') else '未実行')+'）\n\n'
        body+='各ケースは正常系と分離した専用コピーを使用し、DB自動更新は禁止します。前4ケースのTrivyエラーと、DB破損のSHA-256検査による拒否を分けて採点します。\n\n'
        for n in prep['negative_cases']:
            body+='#### '+n['title']+'\n\n'+table(['項目','確定した計画条件'],[['対応ID',n['case_id']],['専用コピー',n['cache_path']],['異常入力',n['mutation']],['期待する拒否層',n['rejection_layer']],['Trivy起動予定',n['trivy_invoked_in_plan']],['手順',n['steps']],['受入条件',n['acceptance']],['状態',n['status']]])+'\n'
    for target in prep['targets']:
        body+=f'### {target["title"]}（{target["priority"]}）\n\n'
        body+=table(['項目','承認済み計画' if approved else '実行前レビュー用の案'],[['対応ID',target['case_id']],['公式資料ID',target['reference_ids']],['必要ツール',target['tools']],['入力ID',target['input_ids']],['実機手順' if approved else '実機手順（未実行）',target['steps']],['受入条件（現行改訂へ適用）' if approved else '受入条件案（現行期待値は未変更）',target['acceptance']],['開始条件',target['start_condition']]])+'\n'
        if target.get('assessment'):body+=table(['観点評価','実機結果・利用条件'],list(target['assessment'].items()))+'\n'
    body+='### コマンドテンプレート（各実行の引数・終了コードは証跡を参照）\n\n'
    for text in prep['command_templates']:body+='```text\n'+text+'\n```\n\n'
    body+='### 開始条件とSprint完了条件\n\n'+table(['区分','条件'],[['実行開始',prep['start_gates']],['実機検証後の完了条件',prep['completion_criteria']]])+'\n'
    body+='### DRIVEと9評価軸\n\n'+table(['力','適用'],list(prep['drive_application'].items()))+'\n'+table(['評価軸','対象・対象外の理由と見直し条件'],list(prep['evaluation_axes'].items()))+'\n'
    body+='### 公式資料・対象版・確認日\n\n'
    body+=table(['参照ID','公式資料','対象版・確認日','確認した範囲','本文SHA-256'],[[r['id'],f"[公式資料]({r['url']})" if r['url'] else (f"[保存参照]({r['local']})" if r['local'] else '自作資料'),r['version']+'／'+r['checked_at'],r['section'],r.get('sha256','文書URL参照。本文ハッシュの固定対象は別記')] for r in prep['_references']])+'\n'
    return body+prep['preparation_checks']+'\n'



def evaluation_rows(d):
    """WikiとExcelに共通する現在の評価行。履歴と選択された現在値を分離する。"""
    observations={o['id']:o for o in d['observations']}
    functions=function_assignments(d)
    rows=[]
    for c in d['cases']:
        selected=observations.get(c['selected_observation'])
        rows.append({**c, **functions[c['id']], 'actual_result':selected['result'] if selected else ('評価対象の実行履歴が未選択です。' if c['observation_ids'] else '未実施。実機結果なし。'),
                     'history':[observations[i] for i in c['observation_ids']]})
    return rows


def evaluation_payload(d,digest):
    return {'source_sha256':digest,'plans':d['plans'],'rows':evaluation_rows(d),
            'management_view':d['management_view'],'sprint_outlook':sprint_outlook(d),
            'function_by_plan':{p['id']:function_summary(d,p['id']) for p in d['plans']},
            'learning_commands':{p['id']:learning_commands(p) for p in d['plans'] if p.get('learning')},
            'preparations':d.get('sprint_preparations',[]),
            'categories':d['evaluation_categories'],'category_summary':category_summary(d),
            'category_by_plan':{p['id']:category_summary(d,p['id']) for p in d['plans']},
            'summary':summary(d),'issues':d['issues'],'tips':d['tips'],'references':d['references'],
            'gates':d['completion_gates'],'review_status':d['review_status'],
            'counts':{'total':len(d['cases']),**{s:sum(c['final_status']==s for c in d['cases']) for s in ['合格','不合格','未検証','対象外']}},
            'migration':{'old':len(d['legacy_mapping']),'migrated':len({m['case_id'] for m in d['legacy_mapping']}),'added':len(d['cases'])-len({m['case_id'] for m in d['legacy_mapping']})}}


SHEET_NAMES = ('総合・個別テスト計画','テスト項目・評価結果','技術課題・制約・Tips')
PLAN_COLUMNS=[('計画ID','id'),('名称','title'),('開発世代','generation'),('Product Goal（業務目的）','product_goal'),('開発世代','generation'),('Product Goal（業務目的）','product_goal'),('研究課題','research_question'),('検証目的','purpose'),('対象技術','technologies'),('検証範囲','scope'),('評価基準','evaluation_criteria'),('完了条件','completion'),('位置付け','phase'),('主管と境界','boundary'),('9評価軸','evaluation_axes'),('状態','review_status'),('評価要約','result_summary'),('利用できる範囲','can_use'),('残課題・制約','limitations')]
CASE_COLUMNS=[('項目ID','id'),('計画ID','plan_id'),('機能大分類','function_major'),('機能中分類','function_middle'),('機能小分類','function_minor'),('項目名','title'),('評価対象','evaluation_target'),('検証方法（計画）','verification_method'),('期待結果','expected'),('実機結果','actual_result'),('最終判定','final_status'),('利用可否・制約','availability'),('大項目','major_name'),('中項目','middle_name'),('小項目','minor'),('検証目的','purpose'),('判定根拠','final_reason'),('期待値根拠','expectation_basis'),('公式文書・対象版','reference_locator'),('前提条件','preconditions'),('手順','procedure'),('仕様差異','spec_difference'),('備考・Tips','notes'),('選択履歴','selected_observation'),('実施Sprint','executed_sprints'),('候補Sprint','planned_sprints'),('期待値改訂','revision')]


# Excel表示専用。管理JSONやWiki本文の値は変更しない。
EXCEL_LABELS={'id':'参照ID','url':'公式URL','section':'該当箇所','version':'対象バージョン','checked_at':'確認日','local':'保存資料','title':'資料名','sha256':'SHA-256','path':'証跡パス','finding':'確認範囲','os':'環境','available':'既存ツール','limitation':'制約','decision':'実施可否','approval':'必要な承認'}
EXCEL_PRIORITY=(
 ['区分','計画ID','名称','開発世代','Product Goal（業務目的）','計画優先度','評価対象','検証方法（計画）','検証目的','評価要約','状態','項目数','合格','不合格','未検証','対象外','利用できる範囲','残課題・制約','業務上の活用価値','関連課題ID','関連項目ID','補助証拠ID','対応範囲'],
 ['項目ID','機能大分類','機能中分類','機能小分類','項目名','評価対象','検証方法（計画）','準備計画','計画優先度','期待結果','実機結果','最終判定','利用可否・制約','公式文書・対象版','期待値根拠','公式参照URL・版・該当箇所','備考・Tips'],
 ['区分','ID','名称','優先度','状態','理由・原因','変更・対処','成功条件','残課題・制約','開始条件','必要な承認'])

def excel_text(value):
    if isinstance(value,list):return '\n'.join(excel_text(v) for v in value)
    if isinstance(value,dict):return '\n'.join(EXCEL_LABELS.get(k,k)+'：'+excel_text(v) for k,v in value.items())
    return '' if value is None else str(value)


def executive_records(plan):
    e=plan.get('executive')
    if not e:return []
    rows=[('判断概要',{'計画ID':plan['id'],'名称':'業務への適用見通し','状態':e['decision'],'評価要約':e['headline']+'\n確認済み：'+e['confirmed'],'業務上の活用価値':e['business_value'],'利用できる範囲':e['conditions'],'残課題・制約':e['limitations']})]
    for f in e['features']:
        rows.append(('機能別評価',{'計画ID':plan['id']+'/'+f['id'],'名称':f['title'],'状態':f['availability'],'評価要約':f['result'],'業務上の活用価値':f['business_value'],'利用できる範囲':f['conditions'],'関連項目ID':f['case_ids'],'関連課題ID':f['issue_ids']}))
    for n in e['next_checks']:
        rows.append(('推奨検証',{'計画ID':plan['id']+'/'+n['id'],'名称':n['title'],'状態':n['status'],'評価要約':n['reason'],'関連課題ID':n['issue_ids']}))
    return rows


def learning_records(plan):
    learning=plan.get('learning')
    if not learning:return []
    rows=[('技術用語',{'計画ID':plan['id']+'/'+t['id'],'名称':t['label'],'評価要約':t['explanation'],'状態':'解説（評価判定ではない）'}) for t in learning['glossary']]
    for c in learning_commands(plan):
        env=('VIRTUAL_ENV='+(str(c['virtual_env_override']) if c['virtual_env_override'] is not None else 'null（記録上の上書きなし）')) if c['environment_recorded'] else '共通VIRTUAL_ENV欄は未記録（別形式は原本参照）'
        rows.append(('保存コマンド',{'計画ID':plan['id']+'/'+c['id'],'名称':c['title'],'対象技術':c['sprint'],'評価要約':'CLI終了コード '+str(c['exit_code'])+'／run全体 '+(str(c['run_exit_code']) if c['run_exit_code'] is not None else '未記録')+'／'+env+'／記録開始日時 '+c['started_at']+('／'+c['record_note'] if c.get('record_note') else ''),'状態':'保存証跡から取得','準備手順':c['command'],'資料・版・出典':c['record']+'#'+c['pointer']+'\nSHA-256: '+c['sha256'],'検証範囲':{'入力':c['inputs'],'出力':c['outputs'],'ログ':c['logs']},'関連項目ID':c['case_ids']}))
    return rows


def excel_tables(d,digest):
    counts=Counter(c['final_status'] for c in d['cases']);sums={r[0]:r for r in summary(d)}
    headers=['区分']+[h for h,k in PLAN_COLUMNS]+['評価対象','検証方法（計画）','項目数','合格','不合格','未検証','対象外','関連項目ID','補助証拠ID','対応範囲','資料・版・出典','計画優先度','準備手順','開始条件','業務上の活用価値','関連課題ID']
    def plan_record(kind,values):return [kind]+[excel_text(values.get(h,'')) for h in headers[1:]]
    plans=[headers,plan_record('総合',{'計画ID':'Achernar','名称':d['title'],'検証目的':d['principles'],'状態':d['review_status'],'項目数':len(d['cases']),**{s:counts[s] for s in ['合格','不合格','未検証','対象外']},'資料・版・出典':'management/poc/achernar.json SHA-256: '+digest})]
    for key,value in d['management_view'].items():
        if key!='sprint_outlook':plans.append(plan_record('管理方針',{'計画ID':key,'評価要約':value}))
    for s in sprint_outlook(d):
        plans.append(plan_record('Sprint見通し',{'計画ID':s['sprint'],'名称':s['summary'],'状態':s['status'],'対応範囲':s['kind'],'関連項目ID':s['case_ids'],'資料・版・出典':s.get('record','')}))
    for p in d['plans']:
        for g in function_summary(d,p['id']):
            plans.append(plan_record('機能分類集計',{'計画ID':g['id'],'名称':g['title'],'項目数':g['total'],**{s:g[s] for s in ['合格','不合格','未検証','対象外']}}))
        if p.get('detail_candidates'):plans.append(plan_record('詳細化候補',{'計画ID':p['id'],'評価要約':p['detail_candidates'],'状態':'方向性のみ・新規項目に含めない'}))
        row={h:p[k] for h,k in PLAN_COLUMNS};row.update(dict(zip(['項目数','合格','不合格','未検証','対象外'],sums[p['id']][2:7])))
        plans.append(plan_record('個別計画',row))
        for kind,values in executive_records(p):plans.append(plan_record(kind,values))
        for kind,values in learning_records(p):plans.append(plan_record(kind,values))
    refs={r['id']:r for r in d['references']}
    for prep in d.get('sprint_preparations',[]):
        plans.append(plan_record('Sprint準備',{'計画ID':prep['sprint'],'名称':prep['theme'],'検証目的':prep['goal'],'対象技術':prep['versions'],'検証範囲':prep['scope']+'\n'+excel_text([i['id']+'：'+i['design']+'\n独立正解：'+i['oracle']+'\n準備状況：'+i['readiness'] for i in prep['inputs']]),'評価基準':prep['expectation_policy'],'完了条件':prep['completion_criteria'],'状態':prep['status'],'評価要約':prep['preparation_checks'],'項目数':len(prep['case_ids']),'9評価軸':prep['evaluation_axes'],'利用できる範囲':prep['environment']['decision'],'残課題・制約':prep['environment'],'関連項目ID':prep['case_ids'],'補助証拠ID':prep['supporting_case_ids'],'対応範囲':prep['drive_application'],'準備手順':prep['command_templates'],'開始条件':prep['start_gates']}))
        for asset in prep.get('database_assets',[]):
            plans.append(plan_record('SprintDB資材',{'計画ID':prep['sprint']+'/'+asset['id'],'名称':asset['title'],'状態':asset['status'],'検証範囲':{k:asset[k] for k in ['cache_path','db_path','db_sha256','db_bytes','metadata_path','metadata_sha256']},'評価要約':asset['metadata'],'資料・版・出典':{k:asset[k] for k in ['recorded_at','provenance','source_record','source_record_sha256']},'関連項目ID':prep['case_ids']}))
        for stage in prep.get('comparison_sequence',[]):
            plans.append(plan_record('Sprint照合工程',{'計画ID':prep['sprint']+'/'+stage['phase'],'名称':stage['title'],'対象技術':stage['db_asset_id'],'検証範囲':stage['cache_path'],'準備手順':stage['steps'],'評価基準':stage['acceptance'],'状態':stage['status'],'関連項目ID':stage['case_ids']}))
        for n in prep.get('negative_cases',[]):
            plans.append(plan_record('Sprint異常系ケース',{'計画ID':prep['sprint']+'/'+n['scenario'],'名称':n['title'],'状態':n['status'],'対象技術':n['rejection_layer'],'検証範囲':{'専用コピー':n['cache_path'],'異常入力':n['mutation'],'Trivy起動予定':n['trivy_invoked_in_plan']},'準備手順':n['steps'],'評価基準':n['acceptance'],'関連項目ID':[n['case_id']]}))
        if prep.get('negative_case_review'):
            plans.append(plan_record('Sprint異常系対応',{'計画ID':prep['sprint']+'/negative-cases','名称':'正常系・異常系の条件と件数','状態':prep['negative_case_review']['status'],'評価要約':prep['negative_case_review'],'関連項目ID':prep['case_ids']}))
        for r in prep.get('scenario_results',[]):
            plans.append(plan_record('Sprint実行ケース',{'計画ID':prep['sprint']+'/'+r['id'],'名称':r['title'],'状態':r['verdict'],'評価基準':r['expected'],'評価要約':r['measured'],'対象技術':r['rejection_layer'],'残課題・制約':r['judgment_scope'],'関連項目ID':[r['case_id']],'資料・版・出典':r['evidence']}))
        for c in recorded_execution_commands(prep):
            plans.append(plan_record('Sprint実行コマンド',{'計画ID':prep['sprint']+'/'+c['id'],'名称':c['title'],'状態':'保存証跡から取得','評価要約':'終了コード '+str(c['exit_code'])+'／'+c['started_at']+' ～ '+c['completed_at'],'準備手順':c['command'],'検証目的':c['role'],'資料・版・出典':{'path':c['record'],'sha256':c['sha256']},'関連項目ID':[c['case_id']]}))
        for index,o in enumerate(prep.get('execution_options',[])):
            plans.append(plan_record('Sprintコマンド解説',{'計画ID':prep['sprint']+'/'+str(index+1),'名称':o['option'],'評価要約':o['description'],'状態':'実行済み条件の解説'}))
        for index,section in enumerate(prep.get('execution_report',{}).get('sections',[])):
            plans.append(plan_record('Sprint検証報告',{'計画ID':prep['sprint']+'/'+str(index+1),'名称':section['heading'],'評価要約':section['body'],'状態':prep['status'],'関連項目ID':prep['case_ids']}))
        if prep.get('goal_assessment'):
            goal=prep['goal_assessment']
            plans.append(plan_record('Sprint Goal評価',{'計画ID':prep['sprint'],'名称':'Sprint Goal（個別合否とは別評価）','検証目的':prep['goal'],'状態':goal['status'],'評価要約':goal['reason'],'残課題・制約':goal['owner_decision'],'関連項目ID':prep['case_ids']}))
        for t in prep['targets']:
            plans.append(plan_record('Sprint準備観点',{'計画ID':prep['sprint']+'/'+t['topic'],'名称':t['title'],'計画優先度':t['priority'],'対象技術':t['tools'],'検証範囲':t['input_ids'],'評価基準':t['acceptance'],'状態':t.get('assessment',{}).get('status',prep['status']),'評価要約':t.get('assessment',{}).get('result',''),'関連項目ID':[t['case_id']],'資料・版・出典':[refs[id] for id in t['reference_ids']],'準備手順':t['steps'],'開始条件':t['start_condition']}))
    for g in d['completion_gates']:plans.append(plan_record('総合完了条件',{'計画ID':g['id'],'名称':g['title'],'状態':g['decision'],'関連項目ID':g['case_ids'],'補助証拠ID':g.get('supporting_case_ids',[]),'対応範囲':g.get('scope_note','')}))
    for plan in [None]+[p['id'] for p in d['plans']]:
        for r in category_summary(d,plan):
            plans.append(plan_record('評価区分' if plan is None else '計画別評価区分',{'計画ID':r['id'] if plan is None else plan+'/'+r['id'],'名称':r['title'],'評価対象':r['evaluation_target'],'検証方法（計画）':r['verification_method'],'項目数':r['total'],**{s:r[s] for s in ['合格','不合格','未検証','対象外']}}))
    for r in d['references']:plans.append(plan_record('参照資料',{'計画ID':r['id'],'名称':r['section'],'資料・版・出典':r}))
    for p in d['drive_principles']:plans.append(plan_record('DRIVE',{'計画ID':p['letter'],'名称':p['name'],'検証目的':p['meaning'],'資料・版・出典':p['management']}))
    plans.append(plan_record('出典',{'計画ID':'DRIVE','資料・版・出典':d['drive_source']}))
    obs={o['id']:o for o in d['observations']};refs={r['id']:r for r in d['references']}
    cases=[[h for h,k in CASE_COLUMNS]+['現在の証跡','全履歴ID・過去判定','旧ID','公式参照URL・版・該当箇所']+PREPARATION_COLUMNS]
    for r in evaluation_rows(d):
        o=obs.get(r['selected_observation']);evidence='' if o is None else o['evidence']
        if o and o.get('evidence_files'):evidence+=' '+excel_text(o['evidence_files'])
        draft=preparation_cells(d,r['id'])
        cases.append([excel_text(r[k]) for h,k in CASE_COLUMNS]+[evidence,excel_text([o['id']+': '+o['status']+' / 期待値改訂 '+o['expectation_revision'] for o in r['history']]),excel_text([m['old_id'] for m in d['legacy_mapping'] if m['case_id']==r['id']]),excel_text([refs[id] for id in r['reference_ids']])]+[draft[k] for k in PREPARATION_COLUMNS])
    headers3=['区分','ID','名称','対象項目ID','優先度','状態','理由・原因','原因種別','変更・対処','成功条件','残課題・制約','開始条件','必要な承認','必要証跡','証跡']
    tips=[headers3]
    for r in d['issues']:tips.append(['課題',r['id'],r['title'],excel_text(r['case_ids']),r['priority'],r['status'],r['reason'],'','','','',r['start_condition'],r['required_approval'],r['required_evidence'],''])
    for t in d['tips']:tips.append(['Tips',t['id'],t['kind'],excel_text(t['case_ids']),'','',t['cause'],t['cause_type'],t['change'],t['success_condition'],t['limitation']+(' 関連Tips：'+ '、'.join(t['related_tip_ids']) if t.get('related_tip_ids') else '')+('\n公式参照：'+'／'.join(id+'：'+(refs[id]['url'] or refs[id]['local'])+'；'+refs[id]['version']+'；'+refs[id]['checked_at'] for id in t['reference_ids']) if t.get('reference_ids') else ''),'','','',t['evidence']])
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
                style=0;header=rows[0][c-1]
                if r==1:style=1
                elif header in {'最終判定','状態'}:
                    style={'合格':2,'不合格':3,'未検証':4,'対象外':5,'達成':2,'未達':3,'評価中':4,'条件付き利用可':2,'利用判断保留':4,'確認範囲で条件付き利用可':4}.get(t,3 if t.startswith(('未達','不合格')) else 2 if t.startswith(('解決','確認済み')) else 4 if t.startswith(('未','候補','一部','承認','実機一部','計画承認')) else 0)
                elif header in {'優先度','計画優先度'}:style={'高':6,'中':4,'低':5,'P0':6,'P1':4,'P2':5}.get(t,0)
                elif header in {'合格','不合格','未検証','対象外'} and t.isdigit() and int(t)>0:style={'合格':2,'不合格':3,'未検証':4,'対象外':5}[header]
                cells.append(f'<c r="{col(c)}{r}" s="{style}" t="inlineStr"><is><t xml:space="preserve">{escape(t)}</t></is></c>')
            body.append(f'<row r="{r}">'+''.join(cells)+'</row>')
        end=f'{col(len(rows[0]))}{len(rows)}'
        widths={'区分':16,'項目ID':27,'計画ID':15,'項目名':40,'名称':38,'ID':20,'期待結果':56,'実機結果':56,'最終判定':12,'項目数':10,'合格':10,'不合格':10,'未検証':10,'対象外':10}
        priority=EXCEL_PRIORITY[SHEET_NAMES.index(name)] if name in SHEET_NAMES else rows[0]
        detail_start=len(priority)+1
        columns=''.join(f'<col min="{n}" max="{n}" width="{widths.get(h,36)}" customWidth="1"{' hidden="1" outlineLevel="1"' if n>=detail_start else ''}/>' for n,h in enumerate(rows[0],1))
        xml(f'xl/worksheets/sheet{i}.xml',f'<worksheet xmlns="{NS}"><sheetPr><outlinePr summaryRight="1"/></sheetPr><dimension ref="A1:{end}"/><sheetViews><sheetView workbookViewId="0"><pane xSplit="3" ySplit="1" topLeftCell="D2" activePane="bottomRight" state="frozen"/></sheetView></sheetViews><sheetFormatPr defaultRowHeight="15" outlineLevelCol="1"/><cols>{columns}<col min="{len(rows[0])+1}" max="{len(rows[0])+1}" width="3" customWidth="1" collapsed="1"/></cols><sheetData>'+''.join(body)+f'</sheetData><autoFilter ref="A1:{end}"/></worksheet>')
        overrides.append(f'<Override PartName="/xl/worksheets/sheet{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>')
    colors=['FF17365D','FFE2F0D9','FFFCE4D6','FFFFF2CC','FFE7E6E6','FFF8CBAD']
    fills='<fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill>'+''.join(f'<fill><patternFill patternType="solid"><fgColor rgb="{color}"/><bgColor indexed="64"/></patternFill></fill>' for color in colors)
    styles=''.join(f'<xf numFmtId="0" fontId="{1 if i==1 else 0}" fillId="{0 if i==0 else i+1}" borderId="0" xfId="0" applyAlignment="1" applyFill="1"><alignment vertical="top" wrapText="1"/></xf>' for i in range(7))
    xml('xl/styles.xml',f'<styleSheet xmlns="{NS}"><fonts count="2"><font><sz val="11"/><color rgb="FF202020"/><name val="Calibri"/></font><font><b/><sz val="11"/><color rgb="FFFFFFFF"/><name val="Calibri"/></font></fonts><fills count="8">{fills}</fills><borders count="1"><border/></borders><cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs><cellXfs count="7">{styles}</cellXfs><cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles></styleSheet>')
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
    body='## 業務目的とSprint見通し\n\n<ManagementOutlook />\n\n'
    for p in d['plans']:
        body+=f"## {p['id']}：{p['title']}\n\n"+table(['項目','内容'],[[k,p[v]] for k,v in [('開発世代','generation'),('Product Goal（業務目的）','product_goal'),('研究課題','research_question'),('検証目的','purpose'),('対象技術','technologies'),('検証範囲','scope'),('評価基準','evaluation_criteria'),('完了条件','completion'),('位置付け','phase'),('主管と境界','boundary'),('9評価軸','evaluation_axes'),('状態','review_status')]])+'\n'
    for prep in d.get('sprint_preparations',[]):
        selected_refs={id for t in prep['targets'] for id in t['reference_ids']}
        body+=preparation_markdown({**prep,'_references':[r for r in d['references'] if r['id'] in selected_refs]})+'\n'
        if prep.get('execution_report'):
            number=int(prep['sprint'].split()[-1])
            result[f'docs/verification/sprint{number}-report.md']=execution_report_markdown(prep,d,banner)
        if prep['sprint']=='Sprint 2':
            result['docs/sprints/sprint-02.md']=(f'# Sprint 2：{prep["theme"]}\n\n'+banner+f'状態: **{prep["status"]}**。開発世代: v0.1 Achernar。\n\n'+
                '## Sprint Goal\n\n'+prep['goal']+'\n\n'+
                '## 計画レビューの入口\n\n'+
                '- [対象3 ID・5観点の検証準備計画、公式資料・期待結果案・手順・WSL2条件](../testing/plans.md#sprint-2-preparation)\n'+
                '- [現在の計画A・判定・過去証跡](../testing/plan-a.md)\n'+
                '- [課題・制約・開始条件](../testing/issues.md)\n'+
                '- [DRIVEと共通管理方式](../guide/test-management.md)\n'+
                '- [PoC検証標準](../guide/poc-verification.md)\n'+
                '- [Achernarの完了条件・ロードマップ](../architecture/research-roadmap.md#achernar-completion)\n\n'+
                (('## 実行状況とSprint Goal評価\n\n'+prep['preparation_checks']+'\n\n'+table(['項目','内容'],list(prep.get('goal_assessment',{}).items()))+'\n'+('[実機結果・DRIVE分析・利用条件]('+prep['report_link']+')\n' if prep.get('report_link') else '')) if prep.get('execution_authorized') else '実機検証は未着手です。計画レビューと対象範囲を明示した実行指示の後に開始します。追加導入は別途承認が必要です。\n')).encode()
        else:
            number=int(prep['sprint'].split()[-1])
            anchor=prep['sprint'].lower().replace(' ','-')+'-preparation'
            result[f'docs/sprints/sprint-{number:02d}.md']=(f'# {prep["sprint"]}：{prep["theme"]}\n\n'+banner+
                f'状態: **{prep["status"]}**。開発世代: v0.1 Achernar。\n\n## Sprint Goal\n\n'+prep['goal']+'\n\n'+
                '- [対象ID・受入条件案・手順・証跡保存計画](../testing/plans.md#'+anchor+')\n'+
                '- [計画Aの現在判定・証跡](../testing/plan-a.md)\n'+
                ('- [G4と完了条件](../architecture/research-roadmap.md#achernar-completion)\n' if number==3 else '- [Achernarの完了条件](../architecture/research-roadmap.md#achernar-completion)\n')+
                '- [課題・制約・開始条件](../testing/issues.md)\n'+
                '- [DRIVEと共通管理方式](../guide/test-management.md)\n\n'+prep['preparation_checks']+'\n'+(('\n## 検証結果・第三者レビュー\n\n[全ケースの実測・証跡・初心者向け解説]('+prep['report_link']+')\n\n'+table(['項目','状況'],list(prep.get('goal_assessment',{}).items()))) if prep.get('report_link') else '')).encode()
    page('plans','個別テスト計画一覧',body)
    stats=Counter(c['final_status'] for c in d['cases'])
    migrated=len({m['case_id'] for m in d['legacy_mapping']})
    migration_note=f"旧{len(d['legacy_mapping'])}項目は{migrated}評価目的へ統合、将来課題{len(d['cases'])-migrated}項目を追加し計{len(d['cases'])}項目です。"
    page('summary','テスト計画別評価サマリー',table(sh,summary(d))+'\n集計単位は主管計画の一意な項目IDです。履歴回数・関連計画には加算しません。'+migration_note+'旧Sprint対象外'+str(sum(m['old_status']=='対象外' for m in d['legacy_mapping']))+'項目は今後の技術計画の対象として管理します。\n\n'+str(stats['合格'])+'件の合格は保存証跡の限定判定です。計画全体・公式仕様全面適合・Achernar完了の合格ではありません。設計レビュー・利用判断の現在の状態は各計画の最新評価を参照してください。\n\n## 評価対象・検証方法別の内訳\n\n分類は計画上の検証方法です。実施済みかどうかは実機結果・判定・履歴で確認し、自作単体テストの合格を対象技術のCLI試験合格へ拡張しません。\n\n'+classification_table(d)+'\n## 完了条件の必須条件と補助証拠\n\n補助証拠は必須条件に追加せず、項目数・合格数にも重複加算しません。\n\n'+gates_table(d))
    functions=function_assignments(d)
    body=table(['計画','機能大分類','機能中分類','機能小分類','既存テストID','最終判定'],[[c['plan_id'],*[functions[c['id']][k] for k in ['function_major','function_middle','function_minor']],f"[{c['id']}](#{c['id'].lower()})",c['final_status']] for c in d['cases']])+'\n'+table(['計画','大項目','中項目','小項目ID・名称','最終判定'],[[c['plan_id'],c['major']+' '+c['major_name'],c['middle']+' '+c['middle_name'],f"[{c['id']}：{c['title']}](#{c['id'].lower()})",c['final_status']] for c in d['cases']])+'\n'
    obs={o['id']:o for o in d['observations']};refs={r['id']:r for r in d['references']}
    for c in d['cases']:
        body+=f"## {c['id']}：{c['title']} {{#{c['id'].lower()}}}\n\n"
        rows=[['機能分類',' / '.join(functions[c['id']].values())],['計画・分類（ID発行時の分類）',f"{c['plan_id']} / {c['major']} {c['major_name']} / {c['middle']} {c['middle_name']} / {c['minor']}"],['評価対象',c['evaluation_target']],['検証方法（計画）',c['verification_method']],['期待値改訂',c['revision']]]+[[h,c[k]] for h,k in FIELDS]
        for rid in c['reference_ids']:
            r=refs[rid];rows.append(['参照 '+rid,(f"[公式文書]({r['url']}) " if r['url'] else '公式URL未選定／自作資料 ')+r['section']+'；'+r['version']+'；確認日 '+r['checked_at']+(f"；[保存参照]({r['local']})" if r['local'] else '')])
        rows += [['実施Sprint',c['executed_sprints'] or '未実施'],['候補Sprint',c['planned_sprints'] or '未割当'],['最終判定',c['final_status']],['判定根拠・選択履歴',c['final_reason']+' '+flat(c['selected_observation'])],['関連計画',c['related_plan_ids']]]
        body+=table(['管理項目','内容'],rows)+'\n'
        body+=table(['履歴ID・旧ID','実機結果','判定','原因・変更・成功条件','証跡'],[[o['id']+' / '+(o.get('legacy_id') or '新規実行'),o['result'],o['status'],o['cause']+' / '+o['change']+' / '+o['success_conditions'],o['evidence']] for o in [obs[i] for i in c['observation_ids']]]) if c['observation_ids'] else '実機履歴なし。未実行。\n'
        body+='\n'
    page('items','大中小分類・テスト項目と実行履歴',body)
    page('migration','旧41項目と新IDの対応', '旧版の文書・判定・証跡は変更しません。DB初回失敗と再試行成功だけを同じ目的へ統合し、他の項目を削除していません。\n\n'+table(['旧ID','新項目ID','履歴ID','旧判定','原本'],[[m['old_id'],m['case_id'],m['observation_id'],m['old_status'],f"[旧項目]({m['source']})"] for m in d['legacy_mapping']]))
    page('issues','検証課題・技術Tips', '## 検証課題\n\n候補登録と実行承認は別です。期待値改訂・実機履歴・選択証跡に基づく現在判定を管理し、過去の期待値と証跡を保持します。\n\n'+table(['課題ID','課題・理由','対象ID','優先度・状態','開始条件','必要な承認','必要証跡'],[[i['id'],i['title']+'：'+i['reason'],i['case_ids'],i['priority']+'・'+i['status'],i['start_condition'],i['required_approval'],i['required_evidence']] for i in d['issues']])+'\n## 技術Tips\n\n'+table(['Tips ID','対象ID','原因種別・原因','変更','成功条件','制約・証跡'],[[f"<span id=\"{t['id'].lower()}\">{t['id']}</span>",t['case_ids'],t['kind']+'／'+t['cause_type']+'：'+t['cause'],t['change'],t['success_condition'],t['limitation']+f" [証跡]({t['evidence']})"+(' 関連Tips：'+'、'.join(f'[{id}](#'+id.lower()+')' for id in t['related_tip_ids']) if t.get('related_tip_ids') else '')+(' 公式参照：'+'／'.join('['+id+']('+(refs[id]['url'] or refs[id]['local'])+') '+refs[id]['version']+'；'+refs[id]['checked_at'] for id in t['reference_ids']) if t.get('reference_ids') else '')] for t in d['tips']]))
    page('sprints','Sprintとテスト計画の対応','<ManagementOutlook />\n\n'+table(['Sprint','計画ID','関係','状態'],[[s['sprint'],s['plan_id'],s['relation'],s['status']] for s in d['sprint_links']])+'\nSprint 1のA/B/C/Dへの関連は、旧対象外項目の整理を含みます。B/C/Dの新規実行を意味しません。項目ごとの実施Sprintは実行履歴、候補Sprintは別欄で管理します。未割当は着手の許可ではありません。\n')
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
        heading='テスト計画'+p['id'][-1]+'：'+p['title']
        if p.get('learning'):
            aliases={alias:t['id'] for t in p['learning']['glossary'] for alias in t['aliases']}
            heading=re.sub('|'.join(re.escape(a) for a in sorted(aliases,key=len,reverse=True)),lambda m:'['+m[0]+'](#term-'+aliases[m[0]]+')',heading)
        page(slug,heading,f'<PlanEvaluation plan-id="{p["id"]}" />\n')
        key=f'docs/testing/{slug}.md'
        result[key]=('---\naside: false\ntitle: '+json.dumps('テスト計画'+p['id'][-1]+'：'+p['title'],ensure_ascii=False)+'\n---\n'+result[key].decode()).encode()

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
