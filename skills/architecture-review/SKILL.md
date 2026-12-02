---
name: architecture-review
description: "Reviews a technical proposal before any code is written: an architecture, spec, ADR, RFC, threat model, or design issue. Finds choices that would make it wrong, unsafe, or impossible to prove, and the open questions that block building it. Use only when the user explicitly asks for /sdlc:architecture-review."
---

# Architecture review

Find the choices that would make a design wrong, unsafe, or impossible to prove while they are still cheap to change. Judge the decisions, not the document's length or format.

## Reviewer

Someone who did not write the proposal: a fresh subagent, or another agent CLI run read-only, such as `gemini -p "<prompt>"`, `claude -p "<prompt>"`, or `codex exec "<prompt>"`. Prefer a different model from the author. If no independent reviewer is available, report that review is blocked. The reviewer changes nothing.

## Steps

1. Read the proposal and the code, schemas, and configuration it touches. Read `ARCHITECTURE.md`, `REQUIREMENTS.md`, and related ADRs if present. Check every claim about the current system against the code.
2. Write down the problem, who it affects, the intended outcome, and the main tradeoff. Flag any the proposal leaves unclear.
3. Walk one real request from input to what the user sees, including what happens when a step fails, is retried, or runs twice at once.
4. Check data ownership, interfaces, migrations, rollback, security (auth, untrusted input, secrets), operability (how it is monitored and recovered), and the scale the proposal claims.
5. Look for a simpler design that gets the same result with less state or fewer moving parts.
6. Check that each important rule and failure has an acceptance check.

## Findings

Report only what could change the design:

- **Blocker:** unsafe, contradicts the goal or the current system, or cannot recover from a likely failure.
- **Important:** two capable engineers could build it in ways that differ for users, data, or security.

For each finding give where it is, what goes wrong and when, the evidence, and the smallest fix or your recommended answer. Say whether you ran it, traced it through the code, or only read the proposal. No findings is a valid result.

## Verdict

End with this block:

```text
VERDICT: Approve | Request changes | Blocked
UNVERIFIED: <what you could not check, or None>
REVIEWED_AT: <commit SHA, or the proposal's date>
```

Any Blocker or Important finding means `Request changes`. Use `Blocked` when context or a reviewer is missing. On a later round, confirm the old findings are settled and review only what changed since `REVIEWED_AT`.
