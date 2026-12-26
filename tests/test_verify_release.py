import hashlib
from pathlib import Path
import tempfile
import unittest

from tools.verify_release import read_manifest, verify_files, verify_metadata

class ReleaseIntegrityTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.directory = Path(self.temp.name)
        self.filename = "sample.zip"
        self.payload = b"fixture, not an actual release"
        self.digest = hashlib.sha256(self.payload).hexdigest()
        self.manifest = self.directory / "SHA256SUMS.txt"
        self.manifest.write_text(f"{self.digest}  {self.filename}\n")
        self.entries = read_manifest(self.manifest)

    def test_correct_bytes(self):
        (self.directory / self.filename).write_bytes(self.payload)
        self.assertEqual(verify_files(self.entries, self.directory), [self.filename])

    def test_modified_bytes_rejected(self):
        (self.directory / self.filename).write_bytes(b"modified")
        with self.assertRaisesRegex(ValueError, "checksum mismatch"):
            verify_files(self.entries, self.directory)

    def test_missing_bytes_rejected(self):
        with self.assertRaisesRegex(ValueError, "missing regular file"):
            verify_files(self.entries, self.directory)

    def test_duplicate_manifest_rejected(self):
        self.manifest.write_text(f"{self.digest}  {self.filename}\n" * 2)
        with self.assertRaisesRegex(ValueError, "duplicate"):
            read_manifest(self.manifest)

    def test_path_traversal_rejected(self):
        self.manifest.write_text(f"{self.digest}  ../secret.zip\n")
        with self.assertRaises(ValueError):
            read_manifest(self.manifest)

    def test_correct_metadata(self):
        metadata = {"assets": [{"name": self.filename, "state": "uploaded", "size": len(self.payload), "digest": f"sha256:{self.digest}"}]}
        self.assertEqual(verify_metadata(self.entries, metadata), [self.filename])

    def test_missing_digest_rejected(self):
        metadata = {"assets": [{"name": self.filename, "state": "uploaded", "size": len(self.payload)}]}
        with self.assertRaisesRegex(ValueError, "digest missing"):
            verify_metadata(self.entries, metadata)

    def test_missing_asset_rejected(self):
        with self.assertRaisesRegex(ValueError, "missing release asset"):
            verify_metadata(self.entries, {"assets": []})

if __name__ == "__main__":
    unittest.main()
