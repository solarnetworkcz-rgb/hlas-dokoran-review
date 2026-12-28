#!/usr/bin/env python3
"""Offline regression tests for pinned media restore."""
import hashlib
import io
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import restore_hlas_media as m


class Response:
    def __init__(self, data):
        self.data = io.BytesIO(data)
        self.headers = {"Content-Type": "image/png"}
    def __enter__(self): return self
    def __exit__(self, *args): pass
    def read(self, n): return self.data.read(n)


class FakeOpener:
    def __init__(self, data):
        self.data = data
        self.calls = 0
    def open(self, request, timeout):
        self.calls += 1
        return Response(self.data)


class MediaRestoreTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dest = Path(self.tmp.name)
        self.data = b"\x89PNG\r\n\x1a\n" + b"x" * 64
        self.sha = hashlib.sha256(self.data).hexdigest()
        self.record = {
            "status": "OK", "identity": "test", "sha256": self.sha,
            "file": "assets/" + self.sha + ".png",
            "bytes": len(self.data),
            "url": "https://blogger.googleusercontent.com/asset.png",
        }

    def test_restore_download_and_reuse(self):
        opener = FakeOpener(self.data)
        with patch.object(m.urllib.request, "build_opener", return_value=opener):
            first = m.restore([self.record], self.dest)
            second = m.restore([self.record], self.dest)
        self.assertEqual((first["downloaded"], second["verified"], opener.calls), (1, 1, 1))
        self.assertEqual((self.dest / self.record["file"]).read_bytes(), self.data)

    def test_hash_mismatch_does_not_publish(self):
        opener = FakeOpener(b"bad" * 30)
        with patch.object(m.urllib.request, "build_opener", return_value=opener):
            result = m.restore([self.record], self.dest)
        self.assertEqual(len(result["failed"]), 1)
        self.assertFalse((self.dest / self.record["file"]).exists())

    def test_reject_url_and_traversal(self):
        for url in ("http://blogger.googleusercontent.com/x", "https://evil.invalid/x",
                    "https://blogger.googleusercontent.com:444/x",
                    "https://user@blogger.googleusercontent.com/x"):
            with self.subTest(url=url), self.assertRaises(ValueError):
                m.check_url(url)
        bad = dict(self.record, file="assets/../../" + self.sha + ".png")
        with self.assertRaises(ValueError):
            m.validate_record(bad)

    def test_existing_symlink_must_not_be_trusted(self):
        target = self.dest / "external"
        target.write_bytes(self.data)
        assets = self.dest / "assets"
        assets.mkdir()
        (assets / (self.sha + ".png")).symlink_to(target)
        with patch.object(m.urllib.request, "build_opener", return_value=FakeOpener(self.data)):
            result = m.restore([self.record], self.dest)
        self.assertNotEqual(result["verified"], 1, "symlink must not count as verified")

    def test_output_directory_symlink_must_be_rejected(self):
        outside = self.dest / "outside"
        outside.mkdir()
        target = self.dest / "out"
        target.symlink_to(outside, target_is_directory=True)
        with patch.object(m.urllib.request, "build_opener", return_value=FakeOpener(self.data)):
            result = m.restore([self.record], target)
        self.assertEqual(result["downloaded"], 0, "symlinked output must not be written")
        self.assertFalse((outside / self.record["file"]).exists())

    def test_unavailable_records_skipped(self):
        result = m.restore([dict(self.record, status="FAILED")], self.dest, dry_run=True)
        self.assertEqual(result["unavailable"], 1)


if __name__ == "__main__":
    unittest.main()
