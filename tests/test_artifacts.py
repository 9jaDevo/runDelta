import os
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from rundelta.artifacts import snapshot, validate
from rundelta.compare import changes


class ArtifactTest(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.addCleanup(os.chdir, os.getcwd())
        os.chdir(temp.name)
        Path("out").mkdir()

    def take(self, metrics=None):
        run = dict(errors=[], status=0, streams={})
        snapshot(run, ["out"], metrics)
        return run

    def test_artifacts(self):
        Path("out/x.json").write_text('{"score": 1}')
        Path("out/b.bin").write_bytes(b"\0")
        Path("out/y.csv").write_text("col\n1")
        Path("out/z.txt").write_text("a"*40000)
        before = self.take("out/x.json")
        self.assertEqual(before["metrics"], {"score": 1})
        Path("out/x.json").write_text('{"score": 2}')
        Path("out/b.bin").unlink()
        Path("out/y.csv").write_text("col\n2")
        Path("out/a.txt").touch()
        Path("out/z.txt").write_text("a"*40000 + "b")
        diff = changes(before, self.take())
        self.assertEqual([c.state for c in diff], ["added", "removed"] + ["changed"]*3)
        self.assertIn("binary", diff[1].detail)
        self.assertIn('"score": 2', diff[2].detail)
        self.assertIn('+["2"]', diff[3].detail)
        self.assertIn("32 KiB", diff[4].detail)

    def test_project_root_alias(self):
        # Model a cwd spelling that differs from the resolved project root.
        alias = Path.cwd() / "out" / ".."
        with patch.object(Path, "cwd", return_value=alias):
            self.assertEqual(validate("out/results.csv"), "out/results.csv")
            with self.assertRaises(ValueError):
                validate("../outside.csv")

    def test_validation(self):
        for path in ("../private", ".git/config", ".rundelta", ".", str(Path.cwd())):
            with self.assertRaises(ValueError):
                validate(path)
        Path("metrics.json").write_text('{"score": true}')
        self.assertTrue(self.take("metrics.json")["errors"])
        self.assertTrue(self.take("missing.json")["errors"])
