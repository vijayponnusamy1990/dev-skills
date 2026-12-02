# Contributing

Dev Skills stays useful by keeping each skill small, clear, and easy to verify. A change should improve one SDLC phase or delivery outcome without adding a second way to do the same job.

## Make a focused change

- Keep one pull request to one outcome.
- Put shared policy in `GEMINI.md` and phase-specific behavior in the relevant skill.
- Put bulky templates in `skills/<name>/references/` and link them from `SKILL.md`.
- Every skill has a matching `commands/sdlc/<name>.toml`.
- Follow the writing rules in `GEMINI.md`. Lead with the point, use plain words, and cut filler.

## Add a skill

1. Create `skills/<name>/SKILL.md` with `name` (matching the folder) and `description` in its frontmatter.
2. Give it Steps, Rules, and a Return section. State when it stops and what it never does.
3. Add `commands/sdlc/<name>.toml`.
4. Add it to the tables in `README.md`, `GEMINI.md`, and `guides/choosing-a-skill.md`.

## Review standard

- Can a new teammate tell when the skill applies, what it produces, and when it stops?
- Does it own one phase without duplicating another skill?
- Are commands, paths, and effects concrete?
- Are authority, failure handling, and required proof clear?

## Run the checks

```bash
./scripts/check
```

It validates skill frontmatter, commands, Markdown links, and code fences, and runs the checker's own tests.
