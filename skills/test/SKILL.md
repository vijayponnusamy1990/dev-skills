---
name: test
description: "Proves a code change works: runs every repository check until green, proves each acceptance criterion with a test, and runs the real app for anything a user can see or call. Use only when the user explicitly asks for /sdlc:test on a diff, branch, PR, URL, or user flow."
---

# Test

Show that each acceptance criterion passes. Reading the code is not proof.

## Steps

1. Run every check the repository has: format, lint, typecheck, and tests. Find the commands in `GEMINI.md`, `AGENTS.md`, the README, or the project's scripts and CI files. Fix what the change broke and run them all again. After three rounds on the same failure, stop and report it.
2. List each acceptance criterion from the ticket, spec, or request, word for word, keeping any `AC-n`, `J-n`, `REQ-n`, `INV-n`, or `THR-n` IDs.
3. Point each criterion to a test that proves it. Where none exists, write one that calls the public interface. Revert the code once to confirm the main new test fails, then restore it.
4. If a user can see or call the change, run the real app the way they would. Use the repository's own end-to-end tests if it has them. Otherwise use a real browser for a web page, a terminal for a command-line tool, and HTTP requests for an API.
5. For a web page, check desktop and mobile widths, keyboard use, visible focus, and console errors.
6. Save the evidence for the PR: screenshots, terminal output, or responses.

## Rules

- Fix the code, not the test.
- Never skip, delete, or weaken a test or lint rule to get green.
- Report failures the change did not cause; leave them alone.

## Return

Failures and unverified criteria first:

```text
Criterion: <ID or exact wording>
Result: Pass / Fail / Unverified
Evidence: <command, user flow, screenshot, or captured output>
```

Then each check command you ran and its result.
