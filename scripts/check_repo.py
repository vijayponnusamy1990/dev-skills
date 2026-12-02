"""Validate the Dev Skills repository: skills, commands, manifest, and Markdown."""
from __future__ import annotations

import json
import re
import sys
import tomllib
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
IGNORED_PARTS = {".git", "node_modules", ".venv"}
NAME_PATTERN = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LINK_PATTERN = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
FENCE_PATTERN = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
INLINE_CODE_PATTERN = re.compile(r"(`+).*?\1", re.DOTALL)
REQUIRED_SECTIONS = ("## Return", "## Verdict")


def parse_frontmatter(text: str) -> dict[str, str] | None:
    """Parse simple `key: value` frontmatter. Values may be quoted."""
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        return None
    data: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        key, sep, value = line.partition(":")
        if not sep:
            return None
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        data[key.strip()] = value
    return data


def check_skills(errors: list[str], root: Path = ROOT) -> list[str]:
    names: list[str] = []
    for skill_dir in sorted(p for p in (root / "skills").iterdir() if p.is_dir()):
        rel = skill_dir.relative_to(root)
        skill = skill_dir / "SKILL.md"
        if not skill.is_file():
            errors.append(f"Missing skill file: {rel}/SKILL.md")
            continue
        text = skill.read_text()
        meta = parse_frontmatter(text)
        if meta is None:
            errors.append(f"Missing or invalid frontmatter: {rel}/SKILL.md")
            continue
        name = meta.get("name", "")
        if name != skill_dir.name:
            errors.append(f"Skill name does not match directory: {rel}/SKILL.md")
        if not NAME_PATTERN.match(name):
            errors.append(f"Skill name must be lowercase and hyphenated: {rel}/SKILL.md")
        description = meta.get("description", "")
        if not description:
            errors.append(f"Missing skill description: {rel}/SKILL.md")
        elif len(description) > 1024:
            errors.append(f"Skill description over 1024 characters: {rel}/SKILL.md")
        elif f"/sdlc:{name}" not in description:
            errors.append(f"Description must name its explicit command /sdlc:{name}: {rel}/SKILL.md")
        if not any(section in text for section in REQUIRED_SECTIONS):
            errors.append(f"Skill needs a Return or Verdict section: {rel}/SKILL.md")
        names.append(name)
    return names


def check_commands(errors: list[str], skills: list[str], root: Path = ROOT) -> None:
    command_dir = root / "commands" / "sdlc"
    commands: set[str] = set()
    for path in sorted(command_dir.glob("*.toml")):
        rel = path.relative_to(root)
        try:
            data = tomllib.loads(path.read_text())
        except tomllib.TOMLDecodeError as error:
            errors.append(f"Invalid TOML in {rel}: {error}")
            continue
        name = path.stem
        commands.add(name)
        if not isinstance(data.get("description"), str) or not data["description"].strip():
            errors.append(f"Missing command description: {rel}")
        prompt = data.get("prompt")
        if not isinstance(prompt, str) or not prompt.strip():
            errors.append(f"Missing command prompt: {rel}")
            continue
        if "{{args}}" not in prompt:
            errors.append(f"Command prompt must include {{{{args}}}}: {rel}")
        if f"`{name}` skill" not in prompt:
            errors.append(f"Command prompt must activate the `{name}` skill: {rel}")
        if name not in skills:
            errors.append(f"Command has no matching skill: {rel}")
    for name in skills:
        if name not in commands:
            errors.append(f"Skill has no command: commands/sdlc/{name}.toml")


def check_manifest(errors: list[str], root: Path = ROOT) -> None:
    path = root / "gemini-extension.json"
    try:
        manifest = json.loads(path.read_text())
    except (OSError, json.JSONDecodeError) as error:
        errors.append(f"Invalid gemini-extension.json: {error}")
        return
    for key in ("name", "version", "description"):
        if not isinstance(manifest.get(key), str) or not manifest[key].strip():
            errors.append(f"gemini-extension.json missing {key}")
    context = manifest.get("contextFileName")
    if context and not (root / context).is_file():
        errors.append(f"gemini-extension.json contextFileName not found: {context}")


def markdown_without_code(text: str) -> str:
    visible: list[str] = []
    fence: tuple[str, int] | None = None
    for line in text.splitlines():
        match = FENCE_PATTERN.match(line)
        if fence is not None:
            if match and match.group(1)[0] == fence[0] and len(match.group(1)) >= fence[1] and not match.group(2).strip():
                fence = None
            visible.append("")
            continue
        if match:
            fence = (match.group(1)[0], len(match.group(1)))
            visible.append("")
            continue
        visible.append(line)
    return INLINE_CODE_PATTERN.sub("", "\n".join(visible))


def has_unbalanced_fence(text: str) -> bool:
    fence: tuple[str, int] | None = None
    for line in text.splitlines():
        match = FENCE_PATTERN.match(line)
        if not match:
            continue
        marker = match.group(1)
        if fence is None:
            fence = (marker[0], len(marker))
        elif marker[0] == fence[0] and len(marker) >= fence[1] and not match.group(2).strip():
            fence = None
    return fence is not None


def check_markdown(errors: list[str], root: Path = ROOT) -> None:
    for path in sorted(root.rglob("*.md")):
        if IGNORED_PARTS.intersection(path.relative_to(root).parts):
            continue
        rel = path.relative_to(root)
        text = path.read_text()
        if has_unbalanced_fence(text):
            errors.append(f"Unbalanced fenced code block: {rel}")
        for target in LINK_PATTERN.findall(markdown_without_code(text)):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            file_part = unquote(target.split("#", 1)[0])
            if file_part and not (path.parent / file_part).exists():
                errors.append(f"Broken link in {rel}: {target}")


def main(root: Path = ROOT) -> int:
    errors: list[str] = []
    skills = check_skills(errors, root)
    check_commands(errors, skills, root)
    check_manifest(errors, root)
    check_markdown(errors, root)
    for error in errors:
        print(f"error: {error}", file=sys.stderr)
    if errors:
        return 1
    print(f"ok: {len(skills)} skills, {len(skills)} commands, manifest, and Markdown links")
    return 0


if __name__ == "__main__":
    sys.exit(main())
