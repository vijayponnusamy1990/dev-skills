---
name: runbook
description: "Writes or updates an operational runbook for a service: what it does, how to tell it is healthy, each alert mapped to diagnosis and safe actions, and how to recover. Use only when the user explicitly asks for /sdlc:runbook."
---

# Runbook

Give an on-call engineer who has never seen the service enough to diagnose and recover it at 3 a.m. Fill in the [runbook template](references/runbook.md).

## Steps

1. Read the service code, deployment configuration, monitoring and alert definitions, dashboards as code, and any existing runbook or `ARCHITECTURE.md`.
2. List the service's dependencies (databases, queues, third-party APIs) and what users see when each fails.
3. For each alert that exists in configuration, write: what it means, how to confirm it, likely causes in order, and safe actions. Use the real alert names.
4. Write every command exactly, with placeholders in angle brackets. Mark each command as read-only or as changing state.
5. Describe recovery for the failures that matter: bad deploy, dependency outage, overload, and data corruption. Link the [rollout](../rollout/SKILL.md) rollback when one exists.
6. List gaps: failure modes with no alert, alerts with no clear action, and missing dashboards.
7. Write `docs/runbooks/<service>.md`, updating the existing runbook if there is one. Stop with the runbook ready for review.

## Rules

- Never invent alerts, dashboards, URLs, or commands. If they do not exist, list them under gaps.
- Put read-only diagnosis before any action that changes state.
- Never include secrets. Name where to find them.

## Return

The runbook path, the alerts covered, and the gaps found.
