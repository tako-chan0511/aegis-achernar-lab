import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from scripts.verify_public import checked_file, normalized_text, safe_relative, scan_text, source_inventory, verify_site


class PublicBoundaryTests(unittest.TestCase):
    def test_parent_traversal_rejected(self):
        with self.assertRaises(ValueError):
            safe_relative('docs/../hidden.txt')

    def test_absolute_and_platform_path_rejected(self):
        for name in ['/absolute.txt', 'Z:' + '\\' + 'data.txt', 'docs//data.txt']:
            with self.subTest(name=name), self.assertRaises(ValueError):
                safe_relative(name)

    def test_private_directory_rejected(self):
        for path in ['.aws/credentials', '.git/config']:
            with self.subTest(path=path), self.assertRaises(ValueError):
                safe_relative(path)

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
