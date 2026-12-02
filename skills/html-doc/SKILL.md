---
name: html-doc
description: "Converts an existing Markdown document (spec, architecture, PRD, ADR, runbook, or postmortem) into a standalone HTML page with rendered Mermaid and SVG diagrams. Use only when the user explicitly asks for /sdlc:html-doc."
---

# HTML document

Turn one complete Markdown document into a standalone, readable HTML page with rendered diagrams. Keep Markdown as the source of truth. Change presentation, not meaning.

## Steps

1. Read the complete Markdown source. Confirm it exists and is no larger than 2 MiB. If a Mermaid diagram has a syntax error or the document has unfinished placeholders, report the source problem instead of silently rewriting the document's meaning.
2. Run [scripts/md_to_html.py](scripts/md_to_html.py) from this skill directory:

```bash
python3 <skill-directory>/scripts/md_to_html.py <source.md> --out <output.html>
```

Omit `--out` to write a sibling `<source>.html` file. Use `--mermaid mmdc` when the user requires a fully offline file with pre-rendered SVGs (requires `mmdc` on `PATH`), or `--mermaid auto` (default) to use `mmdc` when installed and client-side Mermaid.js otherwise.
3. Verify the generated HTML in a real browser when a browser tool is available:
   - Check desktop and mobile widths for horizontal overflow or clipped text.
   - Check that every Mermaid and SVG diagram renders cleanly and its source disclosure opens.
   - Check table-of-contents links, keyboard focus, and console errors.
   If no browser tool is available, say so under unverified checks instead of claiming browser proof.
4. If the presentation is broken, fix [scripts/md_to_html.py](scripts/md_to_html.py) and re-run it. Never hand-edit the generated HTML.

## Rules

- Do not edit, summarize, or invent content from the source Markdown.
- Do not hand-edit generated HTML; regenerate from the script.
- Keep the exact Mermaid or SVG source in a collapsible disclosure for every diagram.
- Do not publish or host the HTML file unless the user explicitly asks.

## Return

The output HTML path, the source SHA-256 hash, diagram count and renderer used (`mmdc`, `cdn`, or `none`), and the browser checks performed (or marked unverified).
