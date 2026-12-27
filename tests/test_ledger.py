import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class Checks(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "测试 space"
        shutil.copytree(ROOT / "examples", self.root)
        self.path = self.root / "ledger.json"
        self.doc = json.loads(self.path.read_text(encoding="utf8"))

    def verify(self, code, raw=None):
        self.path.write_text(raw if raw is not None else json.dumps(self.doc), encoding="utf8")
        p = subprocess.run([sys.executable, "-B", str(ROOT / "task-checklist/scripts/check.py"), str(self.path)],
                           capture_output=True, cwd=self.root)
        self.assertEqual(p.returncode, code, p.stdout + p.stderr)
        result = json.loads(p.stdout)
        self.assertEqual(result["status"], ["PASS", "FAIL", "INVALID"][code])
        return result

    def test_example(self):
        self.verify(0)

    def test_duplicate_json(self):
        self.verify(2, '{"x":1,"x":2}')

    def test_unknown_field(self):
        self.doc["typo"] = 1
        self.verify(2)

    def test_reviewed_fixture(self):
        self.doc = json.loads((self.root / "reviewed-demo.json").read_text(encoding="utf8"))
        self.verify(0)
        (self.root / "review-demo.md").write_bytes(b"changed")
        self.verify(1)

    def test_change(self):
        (self.root / "result.txt").write_bytes(b"different")
        self.verify(1)

    def test_blank(self):
        raw = b" \n\t"
        (self.root / "result.txt").write_bytes(raw)
        self.doc["tasks"][0]["evidence"][0]["sha256"] = hashlib.sha256(raw).hexdigest()
        self.verify(1)

    def test_missing(self):
        self.doc["tasks"][0]["evidence"] = []
        self.verify(1)

    def test_blocked(self):
        self.doc["tasks"][0]["status"] = "blocked"
        self.verify(1)

    def test_exit(self):
        self.doc["tasks"][0]["evidence"][0].update(command="never execute", exit=1)
        self.verify(1)

    def test_escape(self):
        self.doc["tasks"][0]["evidence"][0]["file"] = "../other"
        self.verify(2)

    def test_review(self):
        self.doc["require_independent"] = True
        rev = self.verify(1)["checks"][-2]["revision"]
        (self.root / "review.txt").write_bytes(b"synthetic review")
        self.doc["review"] = dict(kind="independent", reviewer="reader", revision=rev,
            verdict="pass", file="review.txt", sha256=hashlib.sha256(b"synthetic review").hexdigest())
        self.verify(0)
        self.doc["review"]["reviewer"] = " WRITER "
        self.verify(1)
        self.doc["review"]["reviewer"] = "reader"
        self.doc["tasks"][0]["criterion"] += " changed"
        self.verify(1)

    def test_unicode_blank_evidence(self):
        for codec in ("utf-8-sig", "utf-16", "utf-32"):
            with self.subTest(codec=codec):
                raw = "\u3000\u00a0\u200b\n".encode(codec)
                (self.root / "result.txt").write_bytes(raw)
                self.doc["tasks"][0]["evidence"][0]["sha256"] = hashlib.sha256(raw).hexdigest()
                self.verify(1)

    def test_invisible_criterion(self):
        self.doc["tasks"][0]["criterion"] = "\u200b\ufeff"
        self.verify(2)

    def test_duplicate_task_label(self):
        self.doc["tasks"].append(dict(self.doc["tasks"][0], id="ｔ１ "))
        self.verify(2)

    def test_review_cannot_repeat_task_artifact(self):
        self.doc = json.loads((self.root / "reviewed-demo.json").read_text(encoding="utf8"))
        evidence = self.doc["tasks"][0]["evidence"][0]
        self.doc["review"].update(file=evidence["file"], sha256=evidence["sha256"])
        self.verify(1)
        (self.root / "copy.txt").write_bytes((self.root / "result.txt").read_bytes())
        self.doc["review"]["file"] = "copy.txt"
        self.verify(1)

    def test_equivalent_reviewer_label(self):
        self.doc = json.loads((self.root / "reviewed-demo.json").read_text(encoding="utf8"))
        for alias in ["ｗｒｉｔｅｒ", "wri\u200bter"]:
            self.doc["review"]["reviewer"] = alias
            self.assertIn("same reviewer", self.verify(1)["errors"])

    def test_blank_review_with_correct_digest(self):
        self.doc = json.loads((self.root / "reviewed-demo.json").read_text(encoding="utf8"))
        raw = "\ufeff\u3000".encode("utf8")
        (self.root / "review-demo.md").write_bytes(raw)
        self.doc["review"]["sha256"] = hashlib.sha256(raw).hexdigest()
        self.verify(1)

    def test_manifest_command_is_inert(self):
        marker = self.root / "marker"
        self.doc["tasks"][0]["evidence"][0].update(command="echo demo > marker", exit=0)
        self.verify(0)
        self.assertFalse(marker.exists())
