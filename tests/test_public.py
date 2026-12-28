import hashlib
import json
from pathlib import Path
import tempfile
import unittest
import io
import zipfile

from scripts.verify_public import checked_file, normalized_text, safe_relative, scan_file, scan_text, source_inventory, verify_site
from scripts.manage_poc import workbook, SHEET_NAMES


class PublicBoundaryTests(unittest.TestCase):
    def test_parent_traversal_rejected(self):
        with self.assertRaises(ValueError):
            safe_relative('docs/../hidden.txt')

    def test_absolute_and_platform_path_rejected(self):
        for name in ['/absolute.txt', 'Z:' + '\\' + 'data.txt', 'docs//data.txt']:
            with self.subTest(name=name), self.assertRaises(ValueError):
                safe_relative(name)

    def test_private_directory_rejected(self):
        for path in ['.aws/credentials', '.git/config', '.exchange/chatgpt/review.md', 'assets/.exchange/review.txt', '.cache/private.json']:
            with self.subTest(path=path), self.assertRaises(ValueError):
                safe_relative(path)

    def test_compressed_excel_all_cells_are_scanned(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'test.xlsx'
            path.write_bytes(workbook([(name, [['value'], ['/' + 'home/' + 'dummy/private']]) for name in SHEET_NAMES]))
            self.assertIn('machine_path', scan_file(path))

    def test_excel_extra_metadata_and_formula_are_rejected(self):
        blob = workbook([(name, [['value'], ['dummy']]) for name in SHEET_NAMES])
        for kind in ['metadata', 'formula', 'external']:
            with self.subTest(kind=kind), tempfile.TemporaryDirectory() as directory:
                path = Path(directory) / 'test.xlsx'
                with zipfile.ZipFile(io.BytesIO(blob)) as source, zipfile.ZipFile(path, 'w') as target:
                    for name in source.namelist():
                        value = source.read(name)
                        if kind == 'formula' and name == 'xl/worksheets/sheet1.xml':
                            value = value.replace(b'<is>', b'<f>1+1</f><is>', 1)
                        if kind == 'external' and name == '_rels/.rels':
                            value = value.replace(b'<Relationship Id=', b'<Relationship TargetMode="External" Id=', 1)
                        target.writestr(name, value)
                    if kind == 'metadata':
                        target.writestr('docProps/core.xml', '<private/>')
                with self.assertRaises(ValueError):
                    scan_file(path)

    def test_wildcard_is_not_an_allowlist_entry(self):
        with self.assertRaises(ValueError):
            safe_relative('docs/*.md')

    def test_symbolic_link_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'original.txt').write_text('dummy')
            (root / 'alias.txt').symlink_to('original.txt')
            with self.assertRaises(ValueError):
                checked_file(root, 'alias.txt')

    def test_added_file_is_not_implicitly_approved(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'PUBLIC_FILES.json').write_text(json.dumps({'files': []}))
            (root / 'unexpected.txt').write_text('dummy')
            with self.assertRaises(ValueError):
                source_inventory(root)

    def test_modified_file_invalidates_inventory(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            entry = {'path': 'sample.txt', 'sha256': hashlib.sha256(b'approved').hexdigest()}
            (root / 'PUBLIC_FILES.json').write_text(json.dumps({'files': [entry]}))
            (root / 'sample.txt').write_text('changed')
            with self.assertRaises(ValueError):
                source_inventory(root)

    def test_encoded_sensitive_shape_detected(self):
        prefix = ''.join(['A', 'K', 'I', 'A'])
        token = prefix + '0' * 16
        encoded = ''.join('\\u' + format(ord(char), '04x') for char in token)
        self.assertIn('cloud_access_key', scan_text(encoded))

    def test_public_dummy_text_is_accepted(self):
        self.assertEqual(scan_text('Achernar: public dummy record'), [])
        self.assertEqual(normalized_text('A&amp;B'), 'A&B')

    def test_sealed_site_detects_modified_asset(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'site').mkdir()
            file = root / 'site/404.html'
            file.write_text('public dummy page')
            inventory = {'files': [], 'site_files': [{'path': 'site/404.html',
                         'sha256': hashlib.sha256(file.read_bytes()).hexdigest()}]}
            self.assertEqual(verify_site(root, inventory), 1)
            file.write_text('changed after verification')
            with self.assertRaises(ValueError):
                verify_site(root, inventory)


if __name__ == '__main__':
    unittest.main()
