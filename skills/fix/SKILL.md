---
name: fix
description: "Fixes a reported bug with proof: reproduces it with a failing test first, finds the root cause, makes the smallest fix, and keeps the test as a regression guard. Use only when the user explicitly asks for /sdlc:fix on a bug report, issue, error, or failing test."
---

# Fix

Turn a bug report into a proven fix. A fix without a reproduction is a guess.

## Steps

1. Read the report, logs, stack trace, and the code on the failing path. Write down the expected behavior, the actual behavior, and the exact trigger.
2. Reproduce the bug. Prefer an automated test at the highest useful boundary that fails for the reported reason. If you cannot reproduce it, stop and report what you tried, what you observed, and what information would help.
3. Find the root cause, not the first line that looks wrong. Trace the bad value back to where it was created. State the cause in one sentence.
4. Check whether the same cause breaks other paths: search for sibling callers and copies of the faulty logic.
5. Make the smallest change that removes the cause. Do not mix in unrelated cleanup.
6. Run the reproduction test and confirm it now passes. Revert the fix once to confirm the test fails without it, then restore it.
7. Follow [test](../test/SKILL.md) until every repository check passes.
8. If the bug reached production, recommend [postmortem](../postmortem/SKILL.md) in your return when users were harmed or data was affected.

## Rules

- Fix the code, not the test. Never weaken an assertion to make a reproduction pass.
- Never swallow an error to hide a symptom. If a guard is the right fix, explain why the bad input is valid.
- If the "bug" is actually the specified behavior, stop and ask whether the spec should change.
- To open a pull request, follow [pr](../pr/SKILL.md). Use [task-to-pr](../task-to-pr/SKILL.md) when the user wants the full delivery loop.

## Return

```text
Trigger: <input or condition>
Root cause: <one sentence, with file:line>
Fix: <what changed>
Proof: <reproduction test name, fails before / passes after, and checks run>
Related risk: <other paths with the same cause, or None>
```
