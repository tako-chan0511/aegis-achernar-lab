"""Regression tests for the approved decorative image."""
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from verify_public import scan_file


class AchernarImageTests(unittest.TestCase):

    def setUp(self):
        self.image = ROOT / "public/images/achernar.jpg"
        self.data = self.image.read_bytes()

    def test_approved_image(self):
        self.assertEqual(scan_file(self.image), [])

    def reject(self, name, data):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / name
            p.write_bytes(data)
            with self.assertRaises(ValueError):
                scan_file(p)

    def test_unapproved_name(self):
        self.reject("other.jpg", self.data)

    def test_invalid_header(self):
        self.reject("achernar.jpg", b"not a jpeg")

    def test_trailing_data(self):
        self.reject("achernar.jpg", self.data + b"extra")

    def test_modified_content(self):
        data = bytearray(self.data)
        data[len(data) // 2] ^= 1
        self.reject("achernar.jpg", bytes(data))


if __name__ == "__main__":
    unittest.main()
