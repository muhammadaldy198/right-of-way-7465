import os
import subprocess
import sys
import tempfile
import unittest

LINE = "Sorry I'm late: I lost a right-of-way dispute to a goose."
HERE = os.path.dirname(os.path.abspath(__file__))


class EntryTest(unittest.TestCase):
    def test_grader_style_run(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
            subprocess.run(
                [sys.executable, "-P", "-s", os.path.join(HERE, "main.py")],
                cwd="/", env=env, check=True, timeout=60)
            data = open(os.path.join(tmp, "entry.txt"), "rb").read()
        self.assertEqual(data, LINE.encode("utf-8"))
        self.assertEqual(len(data), 58)

    def test_gate_shape(self):
        self.assertTrue(1 <= len(LINE) <= 180)
        self.assertNotIn("\n", LINE)
        self.assertTrue(LINE.startswith("Sorry I'm late:"))
        self.assertTrue(LINE.endswith("goose."))


if __name__ == "__main__":
    unittest.main()
