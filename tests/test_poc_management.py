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
        reference_text=next(row[-1] for row in tables[0][1][1:] if row[0]=='参照資料')
        self.assertIn('公式URL：',reference_text)
        self.assertNotIn('{',reference_text)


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
        (self.root/'management/poc').mkdir(parents=True)
        import json, hashlib
        raw=json.dumps(data,ensure_ascii=False).encode()
        (self.root/'management/poc/achernar.json').write_bytes(raw)
        for name,content in outputs(data,hashlib.sha256(raw).hexdigest()).items():
            p=self.root/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(content)
        self.patch=patch.object(checker,'ROOT',self.root)
        self.patch.start();self.addCleanup(self.patch.stop)

    def test_source_excel_and_wiki_values_agree(self):
        self.assertEqual(self.checker.check()['cases'],50)

    def test_wiki_result_drift_is_rejected(self):
        import json
        p=self.root/'docs/.vitepress/components/evaluation-data.json'
        data=json.loads(p.read_text());data['rows'][0]['actual_result']='incorrect result'
        p.write_text(json.dumps(data))
        with self.assertRaisesRegex(ValueError,'evaluation mismatch'):
            self.checker.check()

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
        self.assertEqual(self.checker.check()['cases'],50)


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
        c,o=self.append_trial(self.data,'TP-A-04-01-001')
        o.update(status='不合格',cause='自作試験での環境要因',success_conditions='')
        c['final_status']='不合格'
        validate(self.data)
        generated=outputs(self.data,'test-digest')
        payload=json.loads(generated['docs/.vitepress/components/evaluation-data.json'])
        self.assertEqual(payload['counts']['不合格'],1)
        self.assertEqual(payload['counts']['合格'],18)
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
        import tempfile,json,hashlib
        from pathlib import Path
        from unittest.mock import patch
        import scripts.manage_poc as manage
        original_root=manage.ROOT
        c,o=self.append_trial(self.data)
        with tempfile.TemporaryDirectory() as name:
            root=Path(name);source=root/'management/poc/achernar.json';source.parent.mkdir(parents=True)
            target=root/'docs/verification/sprint1-test-cases.md';target.parent.mkdir(parents=True);target.write_bytes((original_root/'docs/verification/sprint1-test-cases.md').read_bytes())
            evidence=root/o['evidence_files'][0]['path'];evidence.parent.mkdir(parents=True);evidence.write_bytes(b'dummy evidence')
            source.write_text(json.dumps(self.data))
            with patch.object(manage,'ROOT',root),patch.object(manage,'SOURCE',source):
                manage.load()
                evidence.write_text('changed proof')
                with self.assertRaisesRegex(ValueError,'evidence file mismatch'):manage.load()





if __name__ == '__main__':
    unittest.main()
