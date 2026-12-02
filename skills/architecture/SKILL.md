---
name: architecture
description: "Writes an optional project-level ARCHITECTURE.md from a fixed template: the intended system, a data flow diagram, the data model, and system invariants. Use only when the user explicitly asks for /sdlc:architecture for a new system or a change to its boundaries, data, or deployment."
---

# Architecture

Fill in the [architecture template](references/architecture.md) in root `ARCHITECTURE.md`. This document is optional. Use it when a repository benefits from a living map of its intended system and invariants. Feature design goes in a [spec](../spec/SKILL.md). A single costly decision goes in an [ADR](../adr/SKILL.md).

## Steps

1. Read the request, repository instructions, and existing code, schemas, and infrastructure. Read `REQUIREMENTS.md` if it exists, but do not require it. Check every claim about the current system against the code.
2. Ask the user about each decision that shapes the system: boundaries, who owns which data, dependencies, and hard limits. Ask one or two related questions at a time, each with your recommended answer.
3. Choose the simplest design that meets the need. For each big decision, name the strongest alternative and why you did not pick it.
4. Fill in the template. Replace every bracketed placeholder and delete the guidance comments. Check that the diagram agrees with the text.
5. Stop when the document is ready for review. Do not plan tasks or write code.

## Rules

- Keep existing `INV-n` IDs. Never reuse or renumber them.
- Say which parts are built today and which are intended. Approved is not the same as built.
- Never invent workload or latency numbers. Mark unknown targets as open decisions.
- Take the author from the request, or else from `git config user.name`. Set the date each time the document changes.
- Set the status to Approved only when a human approves.
- Update this document when a change moves ownership, data, interfaces, trust boundaries, or deployment.

## Return

The path, the main decisions and their tradeoffs, and any blocking question.
