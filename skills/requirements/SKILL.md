---
name: requirements
description: "Writes an optional product requirements document (PRD) in root REQUIREMENTS.md as user stories with checkable outcomes. Use only when the user explicitly asks for /sdlc:requirements or a product-wide PRD kept separate from feature specs."
---

# Requirements

Fill in the [requirements template](references/requirements.md) in root `REQUIREMENTS.md`. This document is optional. Use it when a product or larger team keeps a shared PRD separate from technical documents. Feature-level requirements can live inside a [spec](../spec/SKILL.md). System design belongs in [architecture](../architecture/SKILL.md).

## Steps

1. Read the request, any existing `REQUIREMENTS.md`, and any research the user gave you.
2. Look up facts in the repository instead of asking. Then ask the user about each missing product decision, one or two related questions at a time, each with your recommended answer.
3. Write one user story for each thing a user needs to do, with a `REQ-n` ID and at least one "Done when" a person could check. Include what the user sees when something fails or is denied.
4. Replace every bracketed placeholder and delete the guidance comments.
5. Stop when the document is ready for review. Do not design or plan.

## Rules

- Keep existing `REQ-n` IDs. Never reuse or renumber them.
- Write from the user's side. Leave out how it will be built unless a technology is required.
- Label assumptions. Never invent research, targets, or rules.
- Take the author from the request, or else from `git config user.name`. Set the date each time the document changes.
- Set the status to Approved only when a human approves the document.

## Return

The path, the decisions made, and any blocking question.
