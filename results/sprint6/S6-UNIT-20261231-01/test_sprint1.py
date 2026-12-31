"""検証を誤って成功扱いしないことを確認する。ネットワーク・Trivyは不要。"""
import copy
import unittest

from scripts.run_sprint1 import inspect


def sample_bom():
    libraries = [('requests', '2.19.1'), ('urllib3', '1.24.1'), ('Jinja2', '2.10.1')]
    components = [{'name': name, 'version': version,
                   'purl': f'pkg:pypi/{name.lower()}@{version}',
                   'bom-ref': f'pkg:pypi/{name.lower()}@{version}'} for name, version in libraries]
    return {'bomFormat': 'CycloneDX', 'specVersion': '1.7', 'components': components,
            'dependencies': [{'ref': c['bom-ref'], 'dependsOn': []} for c in components]}


def sample_scan():
    # 自作テストデータ。実在の脆弱性情報を意味しない。
    return {'Results': [{'Vulnerabilities': [{'PkgName': 'requests',
             'InstalledVersion': '2.19.1', 'VulnerabilityID': 'TEST-001', 'Severity': 'HIGH'}]}]}


class VerificationTests(unittest.TestCase):
    def test_findings_and_severity_are_counted(self):
        scan = sample_scan()
        second = copy.deepcopy(scan['Results'][0]['Vulnerabilities'][0])
        second.update(PkgName='urllib3', InstalledVersion='1.24.1')
        scan['Results'][0]['Vulnerabilities'].append(second)
        result = inspect(sample_bom(), scan)
        self.assertEqual(result['finding_count'], 2)
        self.assertEqual(result['unique_vulnerability_ids'], 1)
        self.assertEqual(result['severity_counts'], {'HIGH': 2})

    def test_generation_alone_is_allowed(self):
        self.assertEqual(inspect(sample_bom())['finding_count'], 0)

    def test_empty_scan_does_not_meet_detection_goal(self):
        with self.assertRaises(ValueError):
            inspect(sample_bom(), {'Results': []})

    def test_unrelated_findings_do_not_meet_detection_goal(self):
        scan = sample_scan()
        scan['Results'][0]['Vulnerabilities'][0]['InstalledVersion'] = '0.0.0'
        with self.assertRaises(ValueError):
            inspect(sample_bom(), scan)

    def test_missing_input_component_is_rejected(self):
        bom = sample_bom()
        bom['components'].pop()
        with self.assertRaises(ValueError):
            inspect(bom)

    def test_dangling_dependency_is_rejected(self):
        bom = sample_bom()
        bom['dependencies'][0]['dependsOn'] = ['missing-component']
        with self.assertRaises(ValueError):
            inspect(bom)

    def test_wrong_format_is_rejected(self):
        bom = sample_bom()
        bom['bomFormat'] = 'SPDX'
        with self.assertRaises(ValueError):
            inspect(bom)


    def test_duplicate_bom_ref_is_rejected(self):
        bom = sample_bom()
        bom['components'][1]['bom-ref'] = (
            bom['components'][0]['bom-ref']
        )
        with self.assertRaisesRegex(
            ValueError, 'bom-refが重複しています'
        ):
            inspect(bom)

    def test_missing_purl_is_rejected(self):
        bom = sample_bom()
        del bom['components'][0]['purl']
        with self.assertRaisesRegex(
            ValueError, '入力ライブラリのpurlがありません'
        ):
            inspect(bom)

    def test_missing_spec_version_is_rejected(self):
        bom = sample_bom()
        del bom['specVersion']
        with self.assertRaisesRegex(
            ValueError, 'specVersionを確認できません'
        ):
            inspect(bom)


if __name__ == '__main__':
    unittest.main()
