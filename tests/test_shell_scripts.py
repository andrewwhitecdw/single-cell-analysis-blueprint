import unittest
from pathlib import Path


class TestShellScripts(unittest.TestCase):
    def test_setup_launchable_shebang(self):
        script = Path("setup_launchable.sh")
        lines = script.read_text().splitlines()
        self.assertTrue(lines)
        self.assertEqual(lines[0], "#!/bin/bash")

