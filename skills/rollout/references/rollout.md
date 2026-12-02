# [Change] rollout plan

* Author: [Author name or handle]
* Status: [Draft | In Review | Approved | Done]
* Date: [YYYY-MM-DD]
* Source: [Spec, PRs, and release]

## What is changing

<!-- One or two sentences, and the production risk in one line. -->

## Before you start

<!-- Preconditions: backups taken, signals in place, flag created, people on hand. -->

* [ ] [Precondition]

## Steps

| # | Step | Who runs it | Health gate (signal, stop threshold, watch time) | Rollback | One-way? |
|---|---|---|---|---|---|
| 1 | [Deploy code with flag off] | [Role] | [Signal and threshold] | [Redeploy previous version] | No |

## Rollback plan

<!-- How to return to the last good state from any step, in order. Say what data, if any, is lost. -->

## Communication

<!-- Who to tell before, during, and after, and where. Write "None" for invisible changes. -->

## Clean-up

<!-- Follow-up work after the rollout is stable: remove the flag, drop the old column. -->
