---
name: pr
description: "Writes and opens or updates a high-quality pull request from the branch diff: plain summary, visual change shape, verification proof, and merge risk. Use only when the user explicitly asks for /sdlc:pr to open, rewrite, or tighten a PR."
---

# Pull request

Write a pull request a reviewer can understand in under a minute.

## Steps

1. Inspect `git diff <base>...HEAD`, the branch commits, and the linked spec or ticket. Never write a PR description from memory.
2. Check the diff for stray debug logs, secrets, unintended files, or out-of-scope edits. Flag or clean them before opening.
3. Write the title and body using the repository's PR template, or the [template](references/pull-request.md) if it has none.
4. Link any completed issue (`Closes #...`, a Linear ID, or a Jira key).
5. If the change includes UI, capture screenshots and attach them to the PR. Do not commit temporary image files.
6. Push the branch and open or update the PR with `gh pr create` or `gh pr edit`, unless the user only asked for the text. Open as a draft if local checks have not passed yet; otherwise open or mark it ready for review. Never merge.

## Rules

- Lead with the user-visible outcome, not a file-by-file tour.
- State only checks you actually ran. List anything skipped under "Not verified".
- Keep the title under 72 characters and outcome-focused.
- Rate risk honestly. Database schema, API or event contracts, auth, payments, and data deletion are High.
- Delete placeholder comments before posting.

## Return

The PR URL (or drafted title and body), linked issues, risk level, and anything unverified.
