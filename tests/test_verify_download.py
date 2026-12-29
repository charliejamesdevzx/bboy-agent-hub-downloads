"""Black-box tests for the offline download check."""

import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "tools" / "verify_download.py"


class VerifyDownloadTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory(prefix="agent hub ")
        self.addCleanup(folder.cleanup)
        directory = Path(folder.name)
        self.asset = directory / "BBOY-Agent-Hub_0.1.0_Windows_x64-setup.exe"
        self.manifest = directory / "SHA256SUMS.txt"
        data = bytes(1024 * 1024) + b"\x00\xfftail"
        self.asset.write_bytes(data)
        self.digest = hashlib.sha256(data).hexdigest()
        self.entry = f"{self.digest}  {self.asset.name}\n"
        self.manifest.write_text(self.entry, encoding="utf-8")

    def check_result(self, status, message):
        result = subprocess.run(
            [sys.executable, "-I", str(SCRIPT), str(self.asset)],
            capture_output=True,
            text=True,
            timeout=10,
        )
        self.assertEqual(result.returncode, status, result.stderr)
        self.assertIn(message, result.stderr if status else result.stdout)
        if status:
            self.assertEqual(result.stdout, "")

    def test_checks_only_named_asset_in_multi_file_manifest(self):
        other = f"{'0' * 64}  missing.rpm\n"
        self.manifest.write_text(other + self.entry, encoding="utf-8")
        self.check_result(0, "Match")

    def test_supports_crlf_binary_marker_and_uppercase_digest(self):
        entry = f"{self.digest.upper()} *{self.asset.name}\r\n"
        self.manifest.write_bytes(entry.encode("ascii"))
        self.check_result(0, "Match")

    def test_detects_changes_beyond_first_chunk(self):
        with self.asset.open("ab") as handle:
            handle.write(b"changed")
        self.check_result(1, "Mismatch")

    def test_requires_exact_name(self):
        self.manifest.write_text(self.entry.rstrip() + ".old\n", encoding="utf-8")
        self.check_result(2, "No entry")

    def test_rejects_ambiguous_or_malformed_manifest(self):
        for extra in (self.entry, "invalid\n", f"{self.digest}  ../other\n"):
            with self.subTest(extra=extra):
                self.manifest.write_text(self.entry + extra, encoding="utf-8")
                self.check_result(2, "SHA256SUMS.txt")

    def test_rejects_unreadable_manifest_text(self):
        self.manifest.write_bytes(b"\xff\x00")
        self.check_result(2, "Cannot read")

    def test_missing_manifest(self):
        self.manifest.rename(self.manifest.with_suffix(".old"))
        self.check_result(2, "SHA256SUMS.txt")

    def test_missing_download(self):
        self.asset.rename(self.asset.with_suffix(".old"))
        self.check_result(2, "download")


if __name__ == "__main__":
    unittest.main()
