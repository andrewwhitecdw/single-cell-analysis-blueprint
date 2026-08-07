import unittest
from pathlib import Path


class TestDocs(unittest.TestCase):
    def test_bring_your_compute_docker_continuations(self):
        text = Path("docs/bring_your_compute.md").read_text()
        start = text.find("```\ndocker run")
        self.assertGreaterEqual(start, 0, "docker run code block not found")
        end = text.find("```", start + 4)
        cmd = text[start + 4:end].strip()
        lines = cmd.splitlines()
        for i, line in enumerate(lines[:-1]):
            stripped = line.rstrip()
            if stripped and not stripped.endswith("\\"):
                self.fail(
                    f"docker run line {i + 1} missing continuation: {line!r}"
                )

