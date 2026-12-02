import contextlib
import io
import os
import stat
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import md_to_html  # noqa: E402


SAMPLE_MD = """# Sample Spec

Intro with **bold**, *italic*, `<code>` and [a link](https://example.com).

## Overview

> [!NOTE]
> Important context.

```mermaid
flowchart LR
    A[User] --> B[API]
```

## Overview

| ID | Result |
|---:|---|
| AC-1 | Pass |

- [x] Done item
- [ ] Pending item

```svg
<svg viewBox="0 0 10 10" xmlns="http://www.w3.org/2000/svg"><circle cx="5" cy="5" r="4"/></svg>
```
"""


class MdToHtmlTest(unittest.TestCase):
    def test_converts_markdown_tables_alerts_and_diagrams(self):
        html_out, stats = md_to_html.convert_markdown(SAMPLE_MD, source_name="sample.md", mmdc_path="")
        self.assertEqual(stats["mermaid_diagrams"], 1)
        self.assertEqual(stats["svg_diagrams"], 1)
        self.assertEqual(stats["mermaid_renderer"], "cdn")
        self.assertIn("<title>Sample Spec</title>", html_out)
        self.assertIn("<code>&lt;code&gt;</code>", html_out)
        self.assertIn('<h2 id="overview">Overview</h2>', html_out)
        self.assertIn('<h2 id="overview-2">Overview</h2>', html_out)
        self.assertIn('<nav class="toc"', html_out)
        self.assertIn('class="alert alert-note"', html_out)
        self.assertIn('<pre class="mermaid"', html_out)
        self.assertIn("Mermaid source", html_out)
        self.assertIn("mermaid.initialize", html_out)
        self.assertIn('style="text-align:right"', html_out)
        self.assertIn('type="checkbox" disabled checked', html_out)
        self.assertIn("<circle cx=\"5\" cy=\"5\" r=\"4\"/>", html_out)

    def test_no_mermaid_script_when_no_mermaid_blocks(self):
        html_out, stats = md_to_html.convert_markdown("# Plain\n\nJust text.\n", source_name="plain.md")
        self.assertEqual(stats["mermaid_diagrams"], 0)
        self.assertEqual(stats["mermaid_renderer"], "none")
        self.assertNotIn("mermaid.initialize", html_out)

    def test_mmdc_mode_fails_without_binary(self):
        with self.assertRaises(RuntimeError):
            md_to_html.convert_markdown(
                "```mermaid\ngraph LR\nA-->B\n```\n",
                mermaid_mode="mmdc",
                mmdc_path="",
            )

    def test_mmdc_mode_embeds_svg_offline(self):
        with tempfile.TemporaryDirectory() as tmp:
            fake_mmdc = Path(tmp) / "mmdc"
            fake_mmdc.write_text(
                "#!/bin/sh\n"
                "while [ $# -gt 0 ]; do\n"
                "  if [ \"$1\" = \"-o\" ]; then out=\"$2\"; shift 2; else shift; fi\n"
                "done\n"
                "printf '<svg><text>ok</text></svg>' > \"$out\"\n"
            )
            fake_mmdc.chmod(fake_mmdc.stat().st_mode | stat.S_IEXEC)

            html_out, stats = md_to_html.convert_markdown(
                "```mermaid\ngraph LR\nA-->B\n```\n",
                mermaid_mode="mmdc",
                mmdc_path=str(fake_mmdc),
            )
            self.assertEqual(stats["mermaid_renderer"], "mmdc")
            self.assertIn("<svg><text>ok</text></svg>", html_out)
            self.assertNotIn("mermaid.initialize", html_out)

    def test_cli_converts_example_spec(self):
        spec = Path(__file__).resolve().parents[3] / "examples" / "team-invites" / "spec.md"
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "spec.html"
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                code = md_to_html.main([str(spec), "--out", str(out), "--mermaid", "cdn"])
            self.assertEqual(code, 0)
            self.assertTrue(out.is_file())
            content = out.read_text(encoding="utf-8")
            self.assertIn("<title>Team invitations</title>", content)
            self.assertIn('<pre class="mermaid"', content)

    def test_cli_missing_file_returns_nonzero(self):
        buf = io.StringIO()
        with contextlib.redirect_stderr(buf):
            code = md_to_html.main(["/nonexistent/file.md"])
        self.assertEqual(code, 1)


if __name__ == "__main__":
    unittest.main()
