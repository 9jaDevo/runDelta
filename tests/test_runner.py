import sys
import unittest

from rundelta.capture import PREVIEW
from rundelta.runner import execute


class RunnerTest(unittest.TestCase):
    def test_streams_and_exit(self):
        script = ("import sys; sys.stdout.buffer.write(b'a'*200000); "
                  "sys.stderr.buffer.write(b'b'*200000); sys.exit(7)")
        run = execute([sys.executable, "-c", script], live=False)
        self.assertEqual(run["status"], 7)
        self.assertFalse(run["errors"])
        for key, char in [("stdout", "a"), ("stderr", "b")]:
            payload = run["streams"][key]
            self.assertEqual(payload["size"], 200000)
            self.assertEqual(payload["text"], char * PREVIEW)
            self.assertTrue(payload["truncated"])

    def test_sampling(self):
        run = execute([sys.executable, "-c", "import time; time.sleep(.25)"], live=False)
        self.assertEqual(run["status"], 0)
        self.assertGreater(run["elapsed"], .2)
        self.assertGreater(run["peak"], 0)
        self.assertIsNotNone(run["cpu"])
