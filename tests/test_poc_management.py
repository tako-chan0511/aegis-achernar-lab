"""管理機構だけのテスト。Trivy・DB・SprintのPoCは呼び出さない。"""
import copy
import io
import unittest
import zipfile
import xml.etree.ElementTree as ET
from scripts.manage_poc import load, validate, outputs, workbook


class ManagementTests(unittest.TestCase):
    def setUp(self):
        self.data = load()

    def test_legacy_failure_and_retry_count_once(self):
        mappings = self.data['legacy_mapping']
        failure = next(m for m in mappings if m['old_id'] == 'S1-04-01-001')
        retry = next(m for m in mappings if m['old_id'] == 'S1-04-01-002')
        self.assertEqual(failure['case_id'], retry['case_id'])
        self.assertNotEqual(failure['observation_id'], retry['observation_id'])
        case = next(c for c in self.data['cases'] if c['id'] == failure['case_id'])
        self.assertEqual(case['final_status'], '合格')
        self.assertEqual(len(case['observation_ids']), 2)
        self.assertEqual(len({m['case_id'] for m in mappings}), 40)

    def test_recorded_commands_and_environment_come_from_evidence(self):
        import json,shlex
        from scripts.manage_poc import learning_commands,ROOT
        plan=next(p for p in self.data['plans'] if p['id']=='TP-A')
        commands=learning_commands(plan)
        generated=[c for c in commands if c['id'].startswith('s2-') and not c.get('root_record')]
        self.assertEqual(len(generated),4)
        self.assertEqual([c['exit_code'] for c in generated],[0]*4)
        self.assertEqual([c['run_exit_code'] for c in generated],[1]*4)
        self.assertEqual([bool(c['virtual_env_override']) for c in generated],[False,False,True,True])
        source=json.loads((ROOT/generated[0]['record']).read_text())
        for c,record in zip(generated,source['commands']):self.assertEqual(shlex.split(c['command']),record['argv'])
        self.assertEqual(next(c for c in commands if c.get('root_record'))['exit_code'],0)

    def test_command_digest_and_private_paths_are_rejected(self):
        from scripts.manage_poc import learning_commands
        plan=next(p for p in self.data['plans'] if p['id']=='TP-A')
        plan['learning']['command_sources'][0]['sha256']='0'*64
        with self.assertRaisesRegex(ValueError,'hash mismatch'):learning_commands(plan)
        plan['learning']['command_sources'][0]['record']='.exchange/private.json'
        with self.assertRaises(ValueError):validate(self.data)

    def test_revised_expectation_cannot_inherit_old_pass(self):
        data = copy.deepcopy(self.data)
        next(c for c in data['cases'] if c['final_status'] == '合格')['revision'] = '2'
        with self.assertRaisesRegex(ValueError, 'Unsubstantiated'):
            validate(data)

    def test_missing_legacy_mapping_is_rejected(self):
        self.data['legacy_mapping'].pop()
        with self.assertRaisesRegex(ValueError, 'Incomplete legacy'):
            validate(self.data)

    def test_orphan_evidence_is_rejected(self):
        self.data['observations'][0]['case_id'] = 'TP-X-01-01-001'
        with self.assertRaises(ValueError):
            validate(self.data)

    def test_unknown_classification_and_gate_role_overlap_are_rejected(self):
        for kind in ['classification','gate']:
            with self.subTest(kind=kind):
                data=copy.deepcopy(self.data)
                if kind=='classification':data['cases'][0]['verification_method']='unknown method'
                else:data['completion_gates'][0]['supporting_case_ids'].append(data['completion_gates'][0]['case_ids'][0])
                with self.assertRaises(ValueError):validate(data)

    def test_reference_locator_requires_matching_structured_ids(self):
        case=next(c for c in self.data['cases'] if c['id']=='TP-D-04-04-001')
        case['reference_ids']=['REF-PENDING']
        with self.assertRaisesRegex(ValueError,'locator/ID mismatch'):validate(self.data)

    def test_unit_and_cli_results_are_counted_separately(self):
        from scripts.manage_poc import category_summary
        rows={r['id']:r for r in category_summary(self.data)}
        self.assertEqual((rows['unit']['total'],rows['unit']['合格']),(10,10))
        self.assertEqual((rows['integration']['total'],rows['integration']['合格']),(4,4))
        self.assertEqual(sum(r['total'] for r in rows.values()),len(self.data['cases']))

    def test_function_assignments_and_live_counts(self):
        from scripts.manage_poc import function_assignments, function_summary
        self.assertEqual(set(function_assignments(self.data)),{c['id'] for c in self.data['cases']})
        self.assertEqual([(r['total'],r['合格'],r['未検証']) for r in function_summary(self.data,'TP-A')],
                         [(2, 2, 0), (6, 6, 0), (10, 10, 0), (5, 5, 0), (14, 14, 0), (3, 3, 0), (4, 3, 0), (30, 26, 0)])
        self.assertEqual([sum(g['total'] for g in function_summary(self.data,p['id'])) for p in self.data['plans']],[74,4,3,6])
        case=next(c for c in self.data['cases'] if c['id']=='TP-A-06-03-001')
        case['final_status']='不合格'
        group=next(g for g in function_summary(self.data,'TP-A') if g['id']=='A-02')
        self.assertEqual((group['合格'],group['不合格']),(5,1))

    def test_missing_duplicate_and_cross_plan_function_assignments_are_rejected(self):
        for kind in ['missing','duplicate','cross_plan']:
            with self.subTest(kind=kind):
                data=copy.deepcopy(self.data);items=data['plans'][0]['function_groups'][0]['items']
                if kind=='missing':items.pop()
                elif kind=='duplicate':items.append(copy.deepcopy(items[0]))
                else:items[0]['case_id']='TP-B-10-01-004'
                with self.assertRaisesRegex(ValueError,'function assignment'):validate(data)

    def test_status_cells_have_distinct_colors_and_keep_verdict_text(self):
        ns={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
        verdicts=['合格','不合格','未検証','対象外']
        with zipfile.ZipFile(io.BytesIO(workbook([('test',[['最終判定']]+[[s] for s in verdicts])]))) as z:
            styles=ET.fromstring(z.read('xl/styles.xml'));fills=styles.find('s:fills',ns);xfs=styles.find('s:cellXfs',ns)
            rows=ET.fromstring(z.read('xl/worksheets/sheet1.xml')).findall('s:sheetData/s:row',ns)
            actual=[]
            for row in rows[1:]:
                cell=row[0];self.assertEqual(cell.get('t'),'inlineStr')
                actual.append(fills[int(xfs[int(cell.get('s'))].get('fillId'))].find('s:patternFill/s:fgColor',ns).get('rgb'))
            self.assertEqual(actual,['FFE2F0D9','FFFCE4D6','FFFFF2CC','FFE7E6E6'])
            self.assertEqual([''.join(row[0].itertext()) for row in rows[1:]],verdicts)

    def test_outputs_are_deterministic_and_workbook_matches_source(self):
        a = outputs(self.data, 'test-digest')
        self.assertEqual(a, outputs(self.data, 'test-digest'))
        with zipfile.ZipFile(io.BytesIO(a['public/downloads/achernar-tests.xlsx'])) as z:
            for name in z.namelist():
                ET.fromstring(z.read(name))
            ns = {'s': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
            sheet = ET.fromstring(z.read('xl/worksheets/sheet2.xml'))
            rows = sheet.findall('s:sheetData/s:row', ns)
            self.assertEqual(len(rows), len(self.data['cases']) + 1)
            ids = [r.find('s:c/s:is/s:t', ns).text for r in rows[1:]]
            self.assertEqual(ids, [c['id'] for c in self.data['cases']])

    def test_excel_text_is_not_interpreted_as_formula(self):
        blob = workbook([('text', [['value'], ['=1+1'], ['<unsafe>&']])])
        with zipfile.ZipFile(io.BytesIO(blob)) as z:
            sheet = ET.fromstring(z.read('xl/worksheets/sheet1.xml'))
            ns = {'s': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
            self.assertFalse(sheet.findall('.//s:f', ns))
            values = [t.text for t in sheet.findall('.//s:t', ns)]
            self.assertEqual(values, ['value', '=1+1', '<unsafe>&'])

    def test_excel_priority_columns_and_collapsed_details(self):
        from scripts.manage_poc import excel_tables, EXCEL_PRIORITY
        tables=excel_tables(self.data,'test-digest')
        ns={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
        with zipfile.ZipFile(io.BytesIO(workbook(tables))) as z:
            for i,((name,rows),priority) in enumerate(zip(tables,EXCEL_PRIORITY),1):
                self.assertEqual(rows[0][:len(priority)],priority)
                sheet=ET.fromstring(z.read(f'xl/worksheets/sheet{i}.xml'))
                columns=sheet.findall('s:cols/s:col',ns)
                self.assertTrue(all(c.get('hidden') is None for c in columns[:len(priority)]))
                self.assertTrue(all(c.get('hidden')=='1' and c.get('outlineLevel')=='1' for c in columns[len(priority):-1]))
                self.assertEqual(columns[-1].get('collapsed'),'1')
        headers=tables[0][1][0]
        reference_text=next(row[headers.index('資料・版・出典')] for row in tables[0][1][1:] if row[headers.index('区分')]=='参照資料')
        self.assertIn('公式URL：',reference_text)
        self.assertNotIn('{',reference_text)

    def test_preparation_review_is_not_execution_approval(self):
        self.data['sprint_preparations'][0]['status']='計画レビュー待ち'
        self.data['sprint_preparations'][0]['execution_authorized']=True
        with self.assertRaisesRegex(ValueError,'not execution approval'):validate(self.data)

    def test_sprint5_expectations_can_be_registered_without_execution_permission(self):
        prep=next(p for p in self.data['sprint_preparations'] if p['sprint']=='Sprint 5')
        self.assertTrue(prep['expectations_adopted'])
        self.assertTrue(prep['execution_authorized'])
        prep['execution_authorized']=False
        validate(self.data)
        prep.pop('approval_basis')
        with self.assertRaisesRegex(ValueError,'explicit approval basis'):validate(self.data)

    def test_executive_availability_requires_passed_technology_evidence(self):
        for kind in ['unverified','unit','unknown','coverage']:
            with self.subTest(kind=kind):
                data=copy.deepcopy(self.data)
                e=next(p['executive'] for p in data['plans'] if p['id']=='TP-A')
                if kind=='unverified':e['features'][0]['case_ids']=['TP-A-10-01-002']
                elif kind=='unit':e['features'][0]['case_ids']=['TP-A-05-02-001']
                elif kind=='unknown':e['features'][0]['issue_ids']=['ISS-UNKNOWN']
                else:e['features']=[f for f in e['features'] if f['id']!='aibom']
                with self.assertRaises(ValueError):validate(data)

    def test_stale_executive_basis_requires_review(self):
        e=next(p['executive'] for p in self.data['plans'] if p['id']=='TP-A')
        first=e['features'][0]
        first['evidence_basis'][first['case_ids'][0]]['selected_observation']='OBS-OUTDATED'
        with self.assertRaisesRegex(ValueError,'Stale executive evidence basis'):validate(self.data)

    def test_preparation_topics_share_existing_case_ids_without_extra_cases(self):
        from scripts.manage_poc import excel_tables
        prep=self.data['sprint_preparations'][0];self.assertEqual(len(prep['targets']),5);self.assertEqual(len({t['case_id'] for t in prep['targets']}),3)
        before=copy.deepcopy(self.data);generated=outputs(self.data,'test-digest');self.assertEqual(before,self.data)
        rows=excel_tables(self.data,'test-digest')[0][1];header=rows[0]
        row=next(r for r in rows[1:] if r[header.index('区分')]=='Sprint準備')
        self.assertEqual(row[header.index('項目数')],'3');self.assertEqual(len(self.data['cases']),87)
        self.assertIn('docs/sprints/sprint-02.md',generated)

    def test_preparation_requires_known_inputs_and_references(self):
        for field,value in [('input_ids',['unknown']),('reference_ids',['REF-UNKNOWN'])]:
            with self.subTest(field=field):
                data=copy.deepcopy(self.data);data['sprint_preparations'][0]['targets'][0][field]=value
                with self.assertRaises(ValueError):validate(data)


class CrossViewConsistencyTests(unittest.TestCase):
    """実ファイル形式での値のずれを検出する。PoCは実行しない。"""
    def setUp(self):
        import tempfile
        from pathlib import Path
        from unittest.mock import patch
        import scripts.check_poc_consistency as checker
        self.checker=checker
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)
        data=load()
        self.data=data
        from scripts.manage_poc import ROOT
        import shutil
        for plan in data['plans']:
            for ref in plan.get('learning',{}).get('command_sources',[]):
                path=self.root/ref['record'];path.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/ref['record'],path)
        extra={r['record'] for prep in data.get('sprint_preparations',[]) for r in prep.get('scenario_results',[])}
        extra.update(r['record'] for prep in data.get('sprint_preparations',[]) for r in prep.get('execution_command_refs',[]))
        for name in extra:
            path=self.root/name;path.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/name,path)
        (self.root/'management/poc').mkdir(parents=True)
        import json, hashlib
        raw=json.dumps(data,ensure_ascii=False).encode()
        (self.root/'management/poc/achernar.json').write_bytes(raw)
        for name,content in outputs(data,hashlib.sha256(raw).hexdigest()).items():
            p=self.root/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(content)
        self.patch=patch.object(checker,'ROOT',self.root)
        self.patch.start();self.addCleanup(self.patch.stop)

    def test_source_excel_and_wiki_values_agree(self):
        self.assertEqual(self.checker.check()['cases'],87)

    def test_recorded_command_payload_drift_is_rejected(self):
        import json
        p=self.root/'docs/.vitepress/components/evaluation-data.json';data=json.loads(p.read_text())
        data['learning_commands']['TP-A'][0]['command']='invented command'
        p.write_text(json.dumps(data))
        with self.assertRaisesRegex(ValueError,'Recorded command payload mismatch'):self.checker.check()

    def test_executive_excel_value_drift_is_rejected(self):
        path=self.root/'public/downloads/achernar-tests.xlsx'
        with zipfile.ZipFile(path) as z:contents={n:z.read(n) for n in z.namelist()}
        ns={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
        name='xl/worksheets/sheet1.xml';sheet=ET.fromstring(contents[name]);rows=sheet.findall('s:sheetData/s:row',ns);headers=[''.join(c.itertext()) for c in rows[0]]
        row=next(r for r in rows[1:] if ''.join(r[headers.index('区分')].itertext())=='機能別評価')
        row[headers.index('業務上の活用価値')].find('s:is/s:t',ns).text='根拠のない業務効果'
        contents[name]=ET.tostring(sheet)
        with zipfile.ZipFile(path,'w') as z:
            for filename,content in contents.items():z.writestr(filename,content)
        with self.assertRaisesRegex(ValueError,'Excel plan mismatch'):self.checker.check()

    def test_wiki_result_drift_is_rejected(self):
        import json
        p=self.root/'docs/.vitepress/components/evaluation-data.json'
        data=json.loads(p.read_text());data['rows'][0]['actual_result']='incorrect result'
        p.write_text(json.dumps(data))
        with self.assertRaisesRegex(ValueError,'evaluation mismatch'):
            self.checker.check()

    def test_classification_summary_drift_is_rejected(self):
        import json
        p=self.root/'docs/.vitepress/components/evaluation-data.json'
        data=json.loads(p.read_text());data['category_by_plan']['TP-A'][1]['合格']=19
        p.write_text(json.dumps(data))
        with self.assertRaisesRegex(ValueError,'Classification summary mismatch'):self.checker.check()

    def test_preparation_draft_drift_is_rejected(self):
        import json
        p=self.root/'docs/.vitepress/components/evaluation-data.json';data=json.loads(p.read_text())
        data['preparations'][0]['targets'][0]['acceptance']=['changed draft']
        p.write_text(json.dumps(data))
        with self.assertRaisesRegex(ValueError,'Preparation metadata mismatch'):self.checker.check()

    def test_preparation_excel_acceptance_drift_is_rejected(self):
        path=self.root/'public/downloads/achernar-tests.xlsx';ns={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
        with zipfile.ZipFile(path) as z:contents={name:z.read(name) for name in z.namelist()}
        name='xl/worksheets/sheet1.xml';sheet=ET.fromstring(contents[name]);rows=sheet.findall('s:sheetData/s:row',ns);headers=[''.join(c.itertext()) for c in rows[0]]
        target=next(row for row in rows[1:] if ''.join(row[headers.index('区分')].itertext())=='Sprint準備観点')
        target[headers.index('評価基準')].find('s:is/s:t',ns).text='unexpected acceptance'
        contents[name]=ET.tostring(sheet)
        with zipfile.ZipFile(path,'w') as z:
            for filename,content in contents.items():z.writestr(filename,content)
        with self.assertRaisesRegex(ValueError,'Excel plan mismatch'):self.checker.check()

    def test_gate_support_role_drift_is_rejected(self):
        import json
        p=self.root/'docs/.vitepress/components/evaluation-data.json'
        data=json.loads(p.read_text());data['gates'][0]['case_ids']+=data['gates'][0]['supporting_case_ids']
        p.write_text(json.dumps(data))
        with self.assertRaisesRegex(ValueError,'metadata mismatch'):self.checker.check()

    def test_hidden_priority_or_wrong_status_color_is_rejected(self):
        path=self.root/'public/downloads/achernar-tests.xlsx'
        original=path.read_bytes();ns={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
        for kind in ['hidden','color']:
            with self.subTest(kind=kind):
                with zipfile.ZipFile(io.BytesIO(original)) as z:contents={n:z.read(n) for n in z.namelist()}
                name='xl/worksheets/sheet3.xml';sheet=ET.fromstring(contents[name]);rows=sheet.findall('s:sheetData/s:row',ns);headers=[''.join(c.itertext()) for c in rows[0]]
                if kind=='hidden':
                    number=headers.index('優先度')+1
                    column=next(c for c in sheet.findall('s:cols/s:col',ns) if int(c.get('min'))<=number<=int(c.get('max')))
                    column.set('hidden','1')
                else:rows[1][headers.index('状態')].set('s','0')
                contents[name]=ET.tostring(sheet)
                with zipfile.ZipFile(path,'w') as z:
                    for n,content in contents.items():z.writestr(n,content)
                with self.assertRaisesRegex(ValueError,'hidden|color mismatch'):self.checker.check()

    def test_excel_result_drift_is_rejected(self):
        path=self.root/'public/downloads/achernar-tests.xlsx'
        with zipfile.ZipFile(path) as z:
            contents={name:z.read(name) for name in z.namelist()}
        ns={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
        xml=ET.fromstring(contents['xl/worksheets/sheet2.xml'])
        row=xml.findall('s:sheetData/s:row',ns)[1]
        headers=[x.find('s:is/s:t',ns).text for x in xml.findall('s:sheetData/s:row',ns)[0].findall('s:c',ns)]
        row.findall('s:c',ns)[headers.index('実機結果')].find('s:is/s:t',ns).text='incorrect result'
        contents['xl/worksheets/sheet2.xml']=ET.tostring(xml)
        with zipfile.ZipFile(path,'w') as z:
            for name,content in contents.items():z.writestr(name,content)
        with self.assertRaisesRegex(ValueError,'evaluation mismatch'):
            self.checker.check()





    def test_tips_drift_is_rejected(self):
        import json
        p=self.root/'docs/.vitepress/components/evaluation-data.json'
        data=json.loads(p.read_text());data['tips'][0]['cause']='incorrect cause'
        p.write_text(json.dumps(data))
        with self.assertRaisesRegex(ValueError,'metadata mismatch'):
            self.checker.check()

    def test_sheet_order_does_not_determine_meaning(self):
        path=self.root/'public/downloads/achernar-tests.xlsx'
        with zipfile.ZipFile(path) as z:contents={n:z.read(n) for n in z.namelist()}
        doc=ET.fromstring(contents['xl/workbook.xml'])
        sheets=doc.find('{http://schemas.openxmlformats.org/spreadsheetml/2006/main}sheets')
        sheets[:]=list(reversed(list(sheets)))
        contents['xl/workbook.xml']=ET.tostring(doc)
        with zipfile.ZipFile(path,'w') as z:
            for name,value in contents.items():z.writestr(name,value)
        self.assertEqual(self.checker.check()['cases'],87)


class ExecutionLifecycleTests(unittest.TestCase):
    def setUp(self):
        self.data=load()

    def append_trial(self,data,case_id='TP-B-10-01-003'):
        import hashlib
        c=next(c for c in data['cases'] if c['id']==case_id)
        o={'id':'OBS-TEST-NEW','case_id':c['id'],'legacy_id':None,'observed_at':'2026-12-27T00:00:00+00:00','sprint':'TEST-ONLY','kind':'自作テスト用・実PoCなし','status':'合格','result':'DUMMY observed result','evidence':'自作テスト証跡','run_ids':['TEST-RUN'],'cause_type':'該当なし','cause':'','change':'','success_conditions':'テスト期待値に一致','expectation_revision':c['revision'],'expected_snapshot':c['expected'],'evidence_files':[{'path':'results/test-only/proof.txt','sha256':hashlib.sha256(b'dummy evidence').hexdigest()}]}
        data['observations'].append(o);c['observation_ids'].append(o['id']);c['selected_observation']=o['id'];c['final_status']='合格';c['final_reason']='自作テストの判定'
        return c,o

    def test_new_execution_for_new_case_is_accepted(self):
        c,o=self.append_trial(self.data)
        validate(self.data)
        self.assertEqual(len(c['observation_ids']),1)
        self.assertEqual(len(self.data['legacy_mapping']),41)

    def test_new_failure_can_replace_current_pass_without_changing_legacy(self):
        import json
        before_failures=sum(c['final_status']=='不合格' for c in self.data['cases'])
        before_passes=sum(c['final_status']=='合格' for c in self.data['cases'])
        c,o=self.append_trial(self.data,'TP-A-04-01-001')
        o.update(status='不合格',cause='自作試験での環境要因',success_conditions='')
        c['final_status']='不合格'
        for plan in self.data['plans']:
            for feature in plan.get('executive',{}).get('features',[]):
                if c['id'] in feature['case_ids']:
                    feature['availability']='利用判断保留'
                    feature['evidence_basis'][c['id']]={k:c[k] for k in ['revision','selected_observation','final_status']}
        validate(self.data)
        generated=outputs(self.data,'test-digest')
        payload=json.loads(generated['docs/.vitepress/components/evaluation-data.json'])
        self.assertEqual(payload['counts']['不合格'],before_failures+1)
        self.assertEqual(payload['counts']['合格'],before_passes-1)
        self.assertIn('DB初回取得の現在の判定は不合格',generated['docs/testing/summary.md'].decode())
        current=next(r for r in payload['rows'] if r['id']==c['id'])
        self.assertEqual([h['status'] for h in current['history']],['不合格','合格','不合格'])

    def test_evidence_is_required(self):
        c,o=self.append_trial(self.data);o['evidence_files']=[]
        with self.assertRaises(ValueError):validate(self.data)

    def test_expected_value_change_without_revision_rejected(self):
        c,o=self.append_trial(self.data);c['expected']='changed without revision'
        with self.assertRaisesRegex(ValueError,'without revision'):validate(self.data)

    def test_legacy_result_is_frozen(self):
        self.data['observations'][0]['result']='changed legacy result'
        with self.assertRaisesRegex(ValueError,'Historical'):validate(self.data)

    def test_new_execution_must_not_reuse_legacy_id(self):
        c,o=self.append_trial(self.data);o['legacy_id']='S1-01-01-001'
        with self.assertRaisesRegex(ValueError,'impersonate'):validate(self.data)

    def test_load_checks_evidence_content(self):
        import tempfile,json,hashlib,shutil
        from pathlib import Path
        from unittest.mock import patch
        import scripts.manage_poc as manage
        original_root=manage.ROOT
        c,o=self.append_trial(self.data)
        with tempfile.TemporaryDirectory() as name:
            root=Path(name);source=root/'management/poc/achernar.json';source.parent.mkdir(parents=True)
            target=root/'docs/verification/sprint1-test-cases.md';target.parent.mkdir(parents=True);target.write_bytes((original_root/'docs/verification/sprint1-test-cases.md').read_bytes())
            paths={e['path'] for row in self.data['observations'] for e in row.get('evidence_files',[]) if row['id']!=o['id']}
            for plan in self.data['plans']:
                for ref in plan.get('learning',{}).get('command_sources',[]):
                    paths.update([ref['record'],*ref['inputs'],*ref['outputs'],*ref['logs']])
            for path in paths:
                destination=root/path;destination.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(original_root/path,destination)
            evidence=root/o['evidence_files'][0]['path'];evidence.parent.mkdir(parents=True);evidence.write_bytes(b'dummy evidence')
            source.write_text(json.dumps(self.data))
            with patch.object(manage,'ROOT',root),patch.object(manage,'SOURCE',source):
                manage.load()
                evidence.write_text('changed proof')
                with self.assertRaisesRegex(ValueError,'evidence file mismatch'):manage.load()





if __name__ == '__main__':
    unittest.main()
