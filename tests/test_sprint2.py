"""自作比較器の単体試験。Trivy CLI試験・Schema適合の証拠とは別に扱う。"""
import copy
import unittest
from scripts.run_sprint2 import compare, normalized, verify_freeze


class Sprint2ComparisonTests(unittest.TestCase):
    def test_extra_and_missing_libraries_are_not_suppressed(self):
        oracle = {'libraries': {'known': {'version': '1', 'purl': 'pkg:pypi/known@1', 'licenses': []}}, 'edges': []}
        actual = normalized({'components': [{'type': 'library', 'name': 'extra', 'version': '1', 'purl': 'pkg:pypi/extra@1'}]}, 'cyclonedx')
        result = compare(actual, oracle)
        self.assertFalse(result['facets']['components'])
        self.assertEqual({d['name'] for d in result['differences']['components']}, {'known', 'extra'})

    def test_schema_shape_does_not_prove_completeness(self):
        actual = normalized({'bomFormat': 'CycloneDX', 'specVersion': '1.7', 'version': 1}, 'cyclonedx')
        result = compare(actual, {'libraries': {'a': {'version': '1', 'purl': 'pkg:pypi/a@1', 'licenses': ['MIT']}}, 'edges': []})
        self.assertFalse(result['passed'])
        self.assertFalse(result['facets']['licenses'])

    def test_reverse_spdx_dependencies_and_wrapper_are_separate(self):
        doc = {'SPDXID': 'SPDXRef-DOCUMENT', 'packages': [
            {'SPDXID': 'SPDXRef-a', 'name': 'a', 'versionInfo': '1', 'externalRefs': [{'referenceType': 'purl', 'referenceLocator': 'pkg:pypi/a@1'}]},
            {'SPDXID': 'SPDXRef-b', 'name': 'b', 'versionInfo': '1', 'externalRefs': [{'referenceType': 'purl', 'referenceLocator': 'pkg:pypi/b@1'}]}],
            'relationships': [{'spdxElementId': 'SPDXRef-b', 'relatedSpdxElement': 'SPDXRef-a', 'relationshipType': 'DEPENDENCY_OF'},
                              {'spdxElementId': 'SPDXRef-DOCUMENT', 'relatedSpdxElement': 'SPDXRef-a', 'relationshipType': 'DESCRIBES'}]}
        actual = normalized(doc, 'spdx-json')
        self.assertEqual(actual['edges'], [['a', 'b']])
        self.assertEqual(len(actual['other_relationships']), 1)
        doc['relationships'][0]['relatedSpdxElement'] = 'SPDXRef-missing'
        self.assertTrue(normalized(doc, 'spdx-json')['errors'])

    def test_declared_and_concluded_raw_values_and_unknown_preserved(self):
        node = {'SPDXID': 'SPDXRef-a', 'name': 'a', 'versionInfo': '1', 'externalRefs': [{'referenceType': 'purl', 'referenceLocator': 'pkg:pypi/a@1'}],
                'licenseDeclared': 'NOASSERTION', 'licenseConcluded': 'NONE'}
        actual = normalized({'packages': [node]}, 'spdx-json')['libraries']['a']
        self.assertEqual(actual['licenses'], [])
        self.assertEqual(actual['raw_license'], {'licenseDeclared': 'NOASSERTION', 'licenseConcluded': 'NONE'})
        node['licenseDeclared'] = 'MIT'; node['licenseConcluded'] = 'Apache-2.0'
        self.assertEqual(normalized({'packages': [node]}, 'spdx-json')['libraries']['a']['licenses'], ['Apache-2.0', 'MIT'])

    def test_duplicate_ids_and_dangling_leaf_refs_are_errors(self):
        doc = {'components': [{'type': 'library', 'name': 'a', 'bom-ref': 'a'}, {'type': 'library', 'name': 'b', 'bom-ref': 'a'}],
               'dependencies': [{'ref': 'unknown', 'dependsOn': []}]}
        actual = normalized(doc, 'cyclonedx')
        self.assertEqual(len(actual['errors']), 2)

    def test_spdx_library_with_missing_purl_is_not_hidden_as_wrapper(self):
        actual = normalized({'packages': [{'SPDXID': 'a', 'name': 'a', 'primaryPackagePurpose': 'LIBRARY'}]}, 'spdx-json')
        self.assertIn('a', actual['libraries'])
        self.assertIsNone(actual['libraries']['a']['purl'])
        unknown = normalized({'packages': [{'SPDXID': 'b', 'name': 'b'}]}, 'spdx-json')
        self.assertTrue(unknown['errors'])

    def test_frozen_inputs_still_match(self):
        path, frozen = verify_freeze()
        self.assertGreaterEqual(len(frozen['files']), 19)


if __name__ == '__main__':
    unittest.main()
