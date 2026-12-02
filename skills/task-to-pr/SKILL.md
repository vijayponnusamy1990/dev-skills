---
name: task-to-pr
description: "Delivers a spec, issue, or decided task as a pull request that passes its checks, CI, and an independent review. Leaves the PR open unless merging was explicitly authorized. Use only when the user explicitly asks for /sdlc:task-to-pr."
---

# Task to PR

Deliver each task as one focused pull request that passes CI and an independent review. The spec, issue, or task is the ticket; do not write another one.

When a step names [spec](../spec/SKILL.md), [plan](../plan/SKILL.md), [test](../test/SKILL.md), [pr](../pr/SKILL.md), [review](../review/SKILL.md), or [security-review](../security-review/SKILL.md), read that `SKILL.md` and follow it.

## Steps

1. Read the ticket, the repository instructions (`GEMINI.md`, `AGENTS.md`, README), and the code it touches, plus `ARCHITECTURE.md` or `REQUIREMENTS.md` if present. If a decision that changes behavior is missing, ask the user or return to spec. Split large work with plan.
2. Branch from the latest default branch, or continue the existing branch and PR.
3. Build one behavior at a time with tests against the public interface. Write or run a failing test for each behavior before or alongside the code. Update `ARCHITECTURE.md`, `REQUIREMENTS.md`, or the spec only if present and made wrong by the change.
4. Follow test until every check passes.
5. Commit with a Conventional Commit message, then follow pr to push, open or update the pull request, and mark it ready for review.
6. Follow review. If the change touches auth, input parsing, SQL, shell, file paths, secrets, or payments, also follow security-review. Wait for CI and any review bot on the latest commit.
7. Fix each real finding and failure. Reply on each review thread with the fix or the reason for no change. Go back to step 4. After three rounds on the same problem, stop and report it.
8. Link the PR and its proof in the ticket.

## Dependent tasks

Start a task that depends on another once that task has an open PR with an `Approve` review. Branch from it, and update your branch when it changes or merges.

## Merge

Leave the PR open. Merge only when the user asks (for example "/sdlc:task-to-pr and merge it"), and only when:

- The PR is ready for review, not draft.
- CI passes on the latest commit.
- The latest review verdict is `Approve` and no `Must fix` finding is open.
- Every approval the repository requires is given.
- The PR is up to date with its base.

Never bypass branch protection. After merging, update the ticket and delete any worktree you created. Merging never includes deploying or releasing.

## Return

Each PR link with its check results, review verdict, CI state, and anything blocked.
