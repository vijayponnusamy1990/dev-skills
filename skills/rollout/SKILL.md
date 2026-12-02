---
name: rollout
description: "Writes a rollout plan for a risky change: deployment order, feature flags, migration steps, health gates with stop conditions, and a tested rollback. Use only when the user explicitly asks for /sdlc:rollout before shipping a change with production risk."
---

# Rollout

Plan how a change reaches production safely and how to undo it. Fill in the [rollout template](references/rollout.md).

## Steps

1. Read the spec, the pull requests, the deployment configuration, and the CI/CD pipeline. Find how this repository deploys today; do not invent a pipeline.
2. Name what can go wrong in production: data migration, contract change, load increase, third-party dependency, or user-visible behavior change.
3. Order the steps so each one is safe on its own. Use expand and contract for schema and API changes: add the new shape, migrate readers and writers, then remove the old shape in a later release.
4. Put risky behavior behind a feature flag when the codebase has a flag system. Plan the exposure steps (internal users, a small percentage, everyone).
5. For each step, write the health gate: the metric, log query, or check to watch, the threshold that means stop, and how long to watch. Use real signal names from the codebase or monitoring config. If a needed signal does not exist, list it as work to add first.
6. Write the rollback for each step and say whether it loses data. Mark any one-way step and require human sign-off before it.
7. If the code has a way to test rollback (a staging environment, a down migration test), ask for it to be run and record the result.
8. Write `docs/<feature-slug>/rollout.md`, or a section in the spec. Stop with the plan ready for review.

## Rules

- Never run a deployment, migration, or flag change yourself unless the user explicitly asks for that exact step.
- Never invent thresholds. When a baseline is unknown, say how to measure it before the rollout.
- Each one-way step names the human who approves it.

## Return

The plan path, the one-way steps, missing signals that block a safe rollout, and any open decision.
