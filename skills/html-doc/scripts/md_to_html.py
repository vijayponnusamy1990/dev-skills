"""Convert a Markdown document (including Mermaid, SVG, and text diagrams) to standalone HTML.

Zero external Python dependencies; uses only the Python 3.11+ standard library.
When `mmdc` (mermaid-cli) is available, Mermaid diagrams are pre-rendered to inline SVG
for offline viewing. Otherwise, they are rendered client-side with Mermaid.js and keep
their exact source in a collapsible disclosure.
"""
from __future__ import annotations

import argparse
import hashlib
import html
import os
import re
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

MERMAID_CDN = "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs"
MAX_INPUT_BYTES = 2 * 1024 * 1024  # 2 MiB

FENCE_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})\s*([^\s`~]*)\s*$")
HEADING_RE = re.compile(r"^ {0,3}(#{1,6})\s+(.*?)(?:\s+#+\s*)?$")
HR_RE = re.compile(r"^ {0,3}(?:(\*\s*){3,}|(-\s*){3,}|(_\s*){3,})$")
UL_RE = re.compile(r"^( {0,3})([-*+])\s+(.*)$")
OL_RE = re.compile(r"^( {0,3})(\d+)[.)]\s+(.*)$")
TASK_RE = re.compile(r"^\[([ xX])\]\s+(.*)$")
TABLE_SEP_RE = re.compile(r"^\s*\|?(?:\s*:?-{3,}:?\s*\|)+\s*:?-{3,}:?\s*\|?\s*$")
ALERT_RE = re.compile(r"^\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\s*(.*)$", re.IGNORECASE)


@dataclass
class Heading:
    level: int
    text: str
    slug: str


@dataclass
class RenderContext:
    headings: list[Heading] = field(default_factory=list)
    used_ids: set[str] = field(default_factory=set)
    mermaid_count: int = 0
    svg_count: int = 0
    mermaid_mode: str = "auto"  # auto | mmdc | cdn
    mmdc_path: str | None = None
    used_cdn_mermaid: bool = False

    def unique_slug(self, text: str) -> str:
        plain = re.sub(r"<[^>]+>", "", text)
        base = re.sub(r"[^a-z0-9]+", "-", plain.lower()).strip("-") or "section"
        slug = base
        n = 2
        while slug in self.used_ids:
            slug = f"{base}-{n}"
            n += 1
        self.used_ids.add(slug)
        return slug


def render_mermaid_mmdc(source: str, mmdc_path: str) -> str:
    """Render a Mermaid diagram to inline SVG using mmdc."""
    with tempfile.TemporaryDirectory() as tmp:
        in_file = Path(tmp) / "diagram.mmd"
        out_file = Path(tmp) / "diagram.svg"
        in_file.write_text(source, encoding="utf-8")
        result = subprocess.run(
            [mmdc_path, "-i", str(in_file), "-o", str(out_file), "-b", "transparent"],
            capture_output=True,
            text=True,
            timeout=60,
            check=False,
        )
        if result.returncode != 0 or not out_file.is_file():
            detail = (result.stderr or result.stdout or "unknown error").strip()
            raise RuntimeError(f"mmdc failed to render Mermaid diagram: {detail}")
        return out_file.read_text(encoding="utf-8")


def render_inline(text: str) -> str:
    """Convert inline Markdown (code, images, links, bold, italic, strike) to HTML."""
    # Protect inline code spans first so inner syntax is not parsed.
    code_tokens: list[str] = []

    def stash_code(match: re.Match[str]) -> str:
        content = match.group(2)
        if len(content) >= 2 and content.startswith(" ") and content.endswith(" ") and content.strip():
            content = content[1:-1]
        token = f"\x00CODE{len(code_tokens)}\x00"
        code_tokens.append(f"<code>{html.escape(content)}</code>")
        return token

    text = re.sub(r"(`+)((?:(?!\1).)+?)\1", stash_code, text)

    # Escape raw HTML outside code spans.
    text = html.escape(text, quote=False)

    # Images: ![alt](url "title")
    def replace_image(match: re.Match[str]) -> str:
        alt = html.escape(match.group(1), quote=True)
        url = html.escape(match.group(2).strip(), quote=True)
        return f'<img src="{url}" alt="{alt}" loading="lazy">'

    text = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)(?:\s+&quot;[^&]*&quot;)?\)", replace_image, text)

    # Links: [label](url)
    def replace_link(match: re.Match[str]) -> str:
        label = match.group(1)
        url = match.group(2).strip()
        safe_url = html.escape(url, quote=True)
        return f'<a href="{safe_url}">{label}</a>'

    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)", replace_link, text)

    # Bold + italic, bold, italic, strikethrough
    text = re.sub(r"\*\*\*(.+?)\*\*\*", r"<strong><em>\1</em></strong>", text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\w)__(.+?)__(?!\w)", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*(?!\s)(.+?)(?<!\s)\*(?!\*)", r"<em>\1</em>", text)
    text = re.sub(r"(?<!\w)_(?!\s)(.+?)(?<!\s)_(?!\w)", r"<em>\1</em>", text)
    text = re.sub(r"~~(.+?)~~", r"<del>\1</del>", text)

    # Restore code spans
    for idx, snippet in enumerate(code_tokens):
        text = text.replace(f"\x00CODE{idx}\x00", snippet)
    return text


def split_table_row(line: str) -> list[str]:
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    return [cell.strip() for cell in re.split(r"(?<!\\)\|", stripped)]


def parse_alignments(sep_line: str) -> list[str]:
    aligns: list[str] = []
    for cell in split_table_row(sep_line):
        left = cell.startswith(":")
        right = cell.endswith(":")
        if left and right:
            aligns.append("center")
        elif right:
            aligns.append("right")
        elif left:
            aligns.append("left")
        else:
            aligns.append("")
    return aligns


def render_diagram_block(lang: str, source: str, ctx: RenderContext) -> str:
    escaped = html.escape(source)
    if lang == "mermaid":
        ctx.mermaid_count += 1
        fig_id = f"diagram-{ctx.mermaid_count}"
        use_mmdc = ctx.mermaid_mode == "mmdc" or (ctx.mermaid_mode == "auto" and bool(ctx.mmdc_path))
        if use_mmdc:
            if not ctx.mmdc_path:
                raise RuntimeError(
                    "Offline Mermaid rendering requested (--mermaid mmdc), but `mmdc` was not found on PATH. "
                    "Install @mermaid-js/mermaid-cli or omit --mermaid mmdc to use client-side rendering."
                )
            svg = render_mermaid_mmdc(source, ctx.mmdc_path)
            visual = f'<div class="diagram-svg">{svg}</div>'
        else:
            ctx.used_cdn_mermaid = True
            visual = f'<pre class="mermaid" aria-label="Mermaid diagram {ctx.mermaid_count}">{escaped}</pre>'
        return (
            f'<figure class="diagram" id="{fig_id}">\n'
            f"{visual}\n"
            f'<details class="diagram-source">\n'
            f"<summary>Mermaid source</summary>\n"
            f'<pre><code class="language-mermaid">{escaped}</code></pre>\n'
            f"</details>\n"
            f"</figure>"
        )

    if lang == "svg":
        ctx.svg_count += 1
        fig_id = f"svg-diagram-{ctx.svg_count}"
        return (
            f'<figure class="diagram" id="{fig_id}">\n'
            f'<div class="diagram-svg">{source}</div>\n'
            f'<details class="diagram-source">\n'
            f"<summary>SVG source</summary>\n"
            f'<pre><code class="language-svg">{escaped}</code></pre>\n'
            f"</details>\n"
            f"</figure>"
        )

    cls = f' class="language-{html.escape(lang, quote=True)}"' if lang else ""
    return f"<pre><code{cls}>{escaped}</code></pre>"


def render_blocks(lines: list[str], ctx: RenderContext) -> str:
    out: list[str] = []
    i = 0
    n = len(lines)

    while i < n:
        line = lines[i]

        # Blank line
        if not line.strip():
            i += 1
            continue

        # HTML comment <!-- ... -->
        if line.lstrip().startswith("<!--"):
            while i < n and "-->" not in lines[i]:
                i += 1
            i += 1
            continue

        # Fenced code / diagram block
        fence_match = FENCE_RE.match(line)
        if fence_match:
            marker, lang = fence_match.group(1), fence_match.group(2).lower()
            fence_char, fence_len = marker[0], len(marker)
            body_lines: list[str] = []
            i += 1
            while i < n:
                close_match = re.match(r"^ {0,3}(`{3,}|~{3,})\s*$", lines[i])
                if close_match and close_match.group(1)[0] == fence_char and len(close_match.group(1)) >= fence_len:
                    i += 1
                    break
                body_lines.append(lines[i])
                i += 1
            out.append(render_diagram_block(lang, "\n".join(body_lines), ctx))
            continue

        # Heading
        heading_match = HEADING_RE.match(line)
        if heading_match:
            level = len(heading_match.group(1))
            raw_text = heading_match.group(2).strip()
            rendered = render_inline(raw_text)
            slug = ctx.unique_slug(rendered)
            ctx.headings.append(Heading(level=level, text=re.sub(r"<[^>]+>", "", rendered), slug=slug))
            out.append(f'<h{level} id="{slug}">{rendered}</h{level}>')
            i += 1
            continue

        # Horizontal rule
        if HR_RE.match(line):
            out.append("<hr>")
            i += 1
            continue

        # Blockquote (including GitHub alerts)
        if line.lstrip().startswith(">"):
            quote_lines: list[str] = []
            while i < n and lines[i].lstrip().startswith(">"):
                quote_lines.append(re.sub(r"^ {0,3}>\s?", "", lines[i]))
                i += 1
            alert_match = ALERT_RE.match(quote_lines[0]) if quote_lines else None
            if alert_match:
                kind = alert_match.group(1).lower()
                title = alert_match.group(1).capitalize()
                rest = [alert_match.group(2)] + quote_lines[1:]
                inner = render_blocks(rest, ctx)
                out.append(
                    f'<aside class="alert alert-{kind}" role="note">'
                    f'<p class="alert-title">{title}</p>{inner}</aside>'
                )
            else:
                inner = render_blocks(quote_lines, ctx)
                out.append(f"<blockquote>{inner}</blockquote>")
            continue

        # Table (header + separator + rows)
        if "|" in line and i + 1 < n and TABLE_SEP_RE.match(lines[i + 1]):
            headers = split_table_row(line)
            aligns = parse_alignments(lines[i + 1])
            i += 2
            rows: list[list[str]] = []
            while i < n and "|" in lines[i] and lines[i].strip():
                rows.append(split_table_row(lines[i]))
                i += 1
            thead = "".join(
                f'<th{f" style=\"text-align:{aligns[idx]}\"" if idx < len(aligns) and aligns[idx] else ""}>'
                f"{render_inline(cell)}</th>"
                for idx, cell in enumerate(headers)
            )
            tbody_rows: list[str] = []
            for row in rows:
                cells = "".join(
                    f'<td{f" style=\"text-align:{aligns[idx]}\"" if idx < len(aligns) and aligns[idx] else ""}>'
                    f"{render_inline(cell)}</td>"
                    for idx, cell in enumerate(row)
                )
                tbody_rows.append(f"<tr>{cells}</tr>")
            out.append(
                f'<div class="table-wrap"><table><thead><tr>{thead}</tr></thead>'
                f'<tbody>{"".join(tbody_rows)}</tbody></table></div>'
            )
            continue

        # Unordered or ordered list
        ul_match = UL_RE.match(line)
        ol_match = OL_RE.match(line)
        if ul_match or ol_match:
            is_ordered = ol_match is not None
            tag = "ol" if is_ordered else "ul"
            items: list[str] = []
            while i < n:
                m = OL_RE.match(lines[i]) if is_ordered else UL_RE.match(lines[i])
                if not m:
                    break
                item_parts = [m.group(3)]
                i += 1
                while i < n and lines[i].startswith("  ") and not UL_RE.match(lines[i]) and not OL_RE.match(lines[i]):
                    item_parts.append(lines[i].strip())
                    i += 1
                item_text = " ".join(item_parts)
                task_match = TASK_RE.match(item_text)
                if task_match:
                    checked = " checked" if task_match.group(1).lower() == "x" else ""
                    items.append(
                        f'<li class="task-item"><input type="checkbox" disabled{checked}> '
                        f"{render_inline(task_match.group(2))}</li>"
                    )
                else:
                    items.append(f"<li>{render_inline(item_text)}</li>")
            out.append(f"<{tag}>{''.join(items)}</{tag}>")
            continue

        # Paragraph
        para_lines: list[str] = []
        while (
            i < n
            and lines[i].strip()
            and not FENCE_RE.match(lines[i])
            and not HEADING_RE.match(lines[i])
            and not HR_RE.match(lines[i])
            and not lines[i].lstrip().startswith(">")
            and not UL_RE.match(lines[i])
            and not OL_RE.match(lines[i])
            and not ("|" in lines[i] and i + 1 < n and TABLE_SEP_RE.match(lines[i + 1]))
        ):
            para_lines.append(lines[i].strip())
            i += 1
        out.append(f"<p>{render_inline(' '.join(para_lines))}</p>")

    return "\n".join(out)


def build_toc(headings: list[Heading]) -> str:
    toc_items = [h for h in headings if 2 <= h.level <= 3]
    if not toc_items:
        return ""
    links = "\n".join(
        f'<li class="toc-l{h.level}"><a href="#{h.slug}">{html.escape(h.text)}</a></li>'
        for h in toc_items
    )
    return (
        '<nav class="toc" aria-label="Table of contents">\n'
        '<p class="toc-title">On this page</p>\n'
        f"<ul>\n{links}\n</ul>\n"
        "</nav>"
    )


CSS = """
:root {
  --bg: #ffffff;
  --surface: #f6f8fa;
  --text: #1f2933;
  --muted: #52606d;
  --border: #d9e2ec;
  --accent: #1d4ed8;
  --accent-soft: #eff6ff;
  --code-bg: #f1f5f9;
  --max-width: 78ch;
}
@media (prefers-color-scheme: dark) {
  :root {
    --bg: #0f172a;
    --surface: #1e293b;
    --text: #e2e8f0;
    --muted: #94a3b8;
    --border: #334155;
    --accent: #60a5fa;
    --accent-soft: #172554;
    --code-bg: #1e293b;
  }
}
* { box-sizing: border-box; }
html { scroll-behavior: smooth; }
body {
  margin: 0;
  background: var(--bg);
  color: var(--text);
  font: 16px/1.65 -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
}
.skip-link {
  position: absolute;
  left: -9999px;
  top: 0;
  background: var(--accent);
  color: #fff;
  padding: 0.5rem 0.75rem;
  z-index: 100;
}
.skip-link:focus { left: 0.5rem; top: 0.5rem; }
a { color: var(--accent); text-underline-offset: 2px; }
a:focus-visible, summary:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
.layout {
  max-width: 1180px;
  margin: 0 auto;
  padding: 2rem 1.25rem 4rem;
  display: grid;
  grid-template-columns: minmax(0, 1fr) 240px;
  gap: 2.5rem;
  align-items: start;
}
.layout.no-toc { grid-template-columns: minmax(0, var(--max-width)); justify-content: center; }
main { min-width: 0; max-width: var(--max-width); }
.toc {
  position: sticky;
  top: 1.5rem;
  padding: 1rem 1.1rem;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 8px;
  font-size: 0.875rem;
}
.toc-title {
  margin: 0 0 0.5rem;
  font-weight: 600;
  color: var(--muted);
  text-transform: uppercase;
  letter-spacing: 0.04em;
  font-size: 0.75rem;
}
.toc ul { list-style: none; margin: 0; padding: 0; }
.toc li { margin: 0.3rem 0; }
.toc li.toc-l3 { padding-left: 0.85rem; }
.toc a { text-decoration: none; color: var(--text); }
.toc a:hover { color: var(--accent); text-decoration: underline; }
h1, h2, h3, h4, h5, h6 { line-height: 1.25; margin-top: 1.8em; margin-bottom: 0.5em; }
h1 { font-size: 2rem; margin-top: 0; border-bottom: 1px solid var(--border); padding-bottom: 0.4rem; }
h2 { font-size: 1.4rem; border-bottom: 1px solid var(--border); padding-bottom: 0.25rem; }
h3 { font-size: 1.15rem; }
p, ul, ol, blockquote, pre, .table-wrap, .diagram, .alert { margin: 0 0 1rem; }
ul, ol { padding-left: 1.5rem; }
li.task-item { list-style: none; margin-left: -1.2rem; }
code {
  font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
  font-size: 0.9em;
  background: var(--code-bg);
  padding: 0.12em 0.35em;
  border-radius: 4px;
}
pre {
  background: var(--code-bg);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 0.9rem 1rem;
  overflow-x: auto;
  line-height: 1.45;
}
pre code { background: none; padding: 0; font-size: 0.875rem; }
blockquote {
  border-left: 3px solid var(--border);
  padding: 0.1rem 0 0.1rem 1rem;
  color: var(--muted);
}
.alert {
  border-left: 4px solid var(--accent);
  background: var(--surface);
  padding: 0.75rem 1rem;
  border-radius: 0 6px 6px 0;
}
.alert-title { font-weight: 600; margin-bottom: 0.25rem; }
.alert-warning, .alert-caution { border-left-color: #d97706; }
.table-wrap { overflow-x: auto; }
table { border-collapse: collapse; width: 100%; font-size: 0.9375rem; }
th, td { border: 1px solid var(--border); padding: 0.5rem 0.7rem; text-align: left; }
th { background: var(--surface); font-weight: 600; }
img { max-width: 100%; height: auto; }
hr { border: 0; border-top: 1px solid var(--border); margin: 1.75rem 0; }
.diagram {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 1rem;
  overflow-x: auto;
}
.diagram-svg svg, .diagram .mermaid svg { max-width: 100%; height: auto; display: block; margin: 0 auto; }
.diagram pre.mermaid { background: transparent; border: 0; padding: 0; margin: 0; text-align: center; }
.diagram-source { margin-top: 0.75rem; font-size: 0.85rem; color: var(--muted); }
.diagram-source summary { cursor: pointer; user-select: none; }
.diagram-source pre { margin-top: 0.5rem; margin-bottom: 0; }
.doc-footer {
  margin-top: 3rem;
  padding-top: 1rem;
  border-top: 1px solid var(--border);
  font-size: 0.8rem;
  color: var(--muted);
}
@media (max-width: 900px) {
  .layout { grid-template-columns: minmax(0, 1fr); gap: 1.25rem; padding: 1.25rem 1rem 3rem; }
  .toc { position: static; order: -1; }
}
@media print {
  body { background: #fff; color: #000; font-size: 11pt; }
  .skip-link, .toc, .diagram-source { display: none; }
  .layout { display: block; padding: 0; max-width: none; }
  main { max-width: none; }
  pre, .diagram, table { break-inside: avoid; }
}
""".strip()


def convert_markdown(
    markdown_text: str,
    *,
    title: str | None = None,
    source_name: str = "stdin",
    mermaid_mode: str = "auto",
    mmdc_path: str | None = None,
) -> tuple[str, dict[str, object]]:
    """Convert Markdown text to a complete HTML5 document and return (html, stats)."""
    encoded = markdown_text.encode("utf-8")
    if len(encoded) > MAX_INPUT_BYTES:
        raise ValueError(f"Input exceeds {MAX_INPUT_BYTES} bytes ({len(encoded)} bytes).")
    source_sha = hashlib.sha256(encoded).hexdigest()

    resolved_mmdc = mmdc_path if mmdc_path is not None else shutil.which("mmdc")
    ctx = RenderContext(mermaid_mode=mermaid_mode, mmdc_path=resolved_mmdc)
    body_html = render_blocks(markdown_text.splitlines(), ctx)

    doc_title = title
    if not doc_title:
        h1 = next((h.text for h in ctx.headings if h.level == 1), None)
        doc_title = h1 or Path(source_name).stem or "Document"

    toc_html = build_toc(ctx.headings)
    layout_class = "layout" if toc_html else "layout no-toc"

    mermaid_script = ""
    if ctx.used_cdn_mermaid:
        mermaid_script = (
            '\n<script type="module">\n'
            f'  import mermaid from "{MERMAID_CDN}";\n'
            '  const dark = window.matchMedia("(prefers-color-scheme: dark)").matches;\n'
            '  mermaid.initialize({ startOnLoad: true, securityLevel: "strict", theme: dark ? "dark" : "neutral" });\n'
            "</script>"
        )

    document = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="generator" content="dev-skills html-doc">
  <meta name="source-file" content="{html.escape(source_name, quote=True)}">
  <meta name="source-sha256" content="{source_sha}">
  <title>{html.escape(doc_title)}</title>
  <style>
{CSS}
  </style>
</head>
<body>
  <a class="skip-link" href="#content">Skip to content</a>
  <div class="{layout_class}">
    <main id="content">
{body_html}
      <footer class="doc-footer">
        Source: <code>{html.escape(source_name)}</code> &middot; SHA-256: <code>{source_sha[:12]}</code>
      </footer>
    </main>
    {toc_html}
  </div>{mermaid_script}
</body>
</html>
"""
    stats = {
        "source": source_name,
        "sha256": source_sha,
        "headings": len(ctx.headings),
        "mermaid_diagrams": ctx.mermaid_count,
        "svg_diagrams": ctx.svg_count,
        "mermaid_renderer": "mmdc" if (ctx.mermaid_count and not ctx.used_cdn_mermaid) else ("cdn" if ctx.used_cdn_mermaid else "none"),
    }
    return document, stats


def atomic_write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(content)
        os.replace(tmp_name, path)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Convert Markdown with diagrams to standalone HTML.")
    parser.add_argument("input", help="Path to Markdown file, or '-' for stdin.")
    parser.add_argument("-o", "--out", help="Output HTML path. Defaults to <input>.html.")
    parser.add_argument("--title", help="Override HTML document title.")
    parser.add_argument(
        "--mermaid",
        choices=("auto", "mmdc", "cdn"),
        default="auto",
        help="Mermaid rendering mode: auto (mmdc if installed, else CDN), mmdc (offline SVG), or cdn.",
    )
    args = parser.parse_args(argv)

    if args.input == "-":
        if not args.out:
            parser.error("--out is required when reading from stdin")
        markdown_text = sys.stdin.read()
        source_name = "stdin"
        out_path = Path(args.out)
    else:
        in_path = Path(args.input)
        if not in_path.is_file():
            print(f"error: input file not found: {in_path}", file=sys.stderr)
            return 1
        markdown_text = in_path.read_text(encoding="utf-8")
        source_name = in_path.name
        out_path = Path(args.out) if args.out else in_path.with_suffix(".html")

    try:
        rendered, stats = convert_markdown(
            markdown_text,
            title=args.title,
            source_name=source_name,
            mermaid_mode=args.mermaid,
        )
        atomic_write(out_path, rendered)
    except (ValueError, RuntimeError, OSError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1

    print(
        f"ok: wrote {out_path} "
        f"(sha256={str(stats['sha256'])[:12]}, "
        f"mermaid={stats['mermaid_diagrams']} [{stats['mermaid_renderer']}], "
        f"svg={stats['svg_diagrams']})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
