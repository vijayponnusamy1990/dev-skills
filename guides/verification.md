# Set up verification

An agent's work is done when it is verified, not when the agent says so. Verification has two parts, in order:

| | Question | Who | What runs |
|---|---|---|---|
| **Test** | Does it work? | Machines | Format, lint, typecheck, tests, browser checks |
| **Review** | Is it right? | Someone else reads it | Another model, then you |

Review starts only once tests pass.

```mermaid
flowchart LR
    B[Build] --> T["Test<br/>agent runs every check"]
    T -->|fails| B
    T --> R1["Review<br/>another model"]
    R1 -->|findings| B
    R1 --> CI["CI<br/>same checks"]
    CI -->|fails| B
    CI --> H["Human review<br/>and merge"]
```

## 1. Tell the agent what "tested" means

Add this to your repository's `GEMINI.md` (Gemini CLI reads it) or `AGENTS.md`. Fill in your commands.

```markdown
## Done means tested

Before you say a task is done, run every check:

- Format: <command>
- Lint: <command>
- Typecheck: <command>
- Tests: <command>

If a check fails, fix the cause and run all of them again. After three rounds on
the same failure, stop and report it with the output.

Never skip, delete, or weaken a test or lint rule to get green. Never say a check
passed unless you ran it. List each command you ran and its result.
```

## 2. Run the same checks in CI

```yaml
# .github/workflows/ci.yml
name: CI
on: pull_request
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: <install command>
      - run: <format check>
      - run: <lint>
      - run: <typecheck>
      - run: <tests>
```

Make the job required in branch protection.

## 3. Get a second model to review

The agent that wrote the code is the worst one to review it. Once tests pass, run `/sdlc:review` with a fresh reviewer: a subagent, or another CLI in read-only mode. For example, if Gemini wrote the change, ask Claude (`claude -p`) or Codex (`codex exec`) to review it, and the other way round. Add `/sdlc:security-review` for changes touching auth, input, secrets, or personal data.

## 4. You decide

By now the PR passes every check and has an independent review. Your job is the part agents are worst at: is this the right change, and is the risk acceptable? The `pr` template puts Verification and Risk up front so you can decide quickly.
