import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import check_repo  # noqa: E402

SKILL = """---
name: demo
description: "Does a demo. Use only when the user explicitly asks for /sdlc:demo."
---

# Demo

## Return

Done.
"""

COMMAND = '''description = "Demo"
prompt = """
Activate the `demo` skill.
Target: {{args}}
"""
'''


def make_repo(root: Path, skill: str = SKILL, command: str | None = COMMAND) -> None:
    (root / "skills" / "demo").mkdir(parents=True)
    (root / "skills" / "demo" / "SKILL.md").write_text(skill)
    (root / "commands" / "sdlc").mkdir(parents=True)
    if command is not None:
        (root / "commands" / "sdlc" / "demo.toml").write_text(command)
    (root / "GEMINI.md").write_text("# Policy\n")
    (root / "gemini-extension.json").write_text(
        '{"name": "x", "version": "0.1.0", "description": "d", "contextFileName": "GEMINI.md"}'
    )


class CheckRepoTest(unittest.TestCase):
    def run_check(self, **kwargs) -> int:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_repo(root, **kwargs)
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                return check_repo.main(root)

    def test_valid_repo_passes(self):
        self.assertEqual(self.run_check(), 0)

    def test_name_mismatch_fails(self):
        self.assertEqual(self.run_check(skill=SKILL.replace("name: demo", "name: other")), 1)

    def test_missing_command_fails(self):
        self.assertEqual(self.run_check(command=None), 1)

    def test_command_without_args_fails(self):
        self.assertEqual(self.run_check(command=COMMAND.replace("{{args}}", "")), 1)

    def test_broken_link_fails(self):
        self.assertEqual(self.run_check(skill=SKILL + "\n[x](missing.md)\n"), 1)

    def test_unbalanced_fence_fails(self):
        self.assertEqual(self.run_check(skill=SKILL + "\n```text\nopen\n"), 1)

    def test_description_without_command_fails(self):
        self.assertEqual(self.run_check(skill=SKILL.replace(" /sdlc:demo", " the demo")), 1)


if __name__ == "__main__":
    unittest.main()
