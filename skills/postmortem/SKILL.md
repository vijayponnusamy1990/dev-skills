---
name: postmortem
description: "Writes a blameless postmortem after an incident: impact, timeline, root and contributing causes, what went well and badly, and owned, checkable action items. Use only when the user explicitly asks for /sdlc:postmortem."
---

# Postmortem

Turn an incident into lasting fixes. Blame systems and processes, never people. Fill in the [postmortem template](references/postmortem.md).

## Steps

1. Gather the evidence: the incident timeline, alerts, logs and metrics, chat history the user supplies, the deploys and pull requests involved, and the fix.
2. Rebuild the timeline in UTC from first trigger to full recovery. Mark detection, escalation, mitigation, and resolution times. Note each gap between them.
3. Find the root cause by asking "why" until you reach something the team can change. List contributing factors separately: missing tests, missing alerts, unclear runbooks, risky deploy process.
4. Quantify impact from data: users affected, duration, failed requests, data lost or corrupted, and money when known. Mark estimates as estimates.
5. Write what went well, what went badly, and where the team got lucky.
6. Write action items that would prevent the cause or shorten detection and recovery. Each item has an owner role, a priority, and a check that proves it is done. Prefer fixes in code, tests, and alerts over "be more careful".
7. Write `docs/postmortems/YYYY-MM-DD-<slug>.md`. Stop with the document ready for review.
8. If the user asks for tracker tickets, preview the action items first, then create them and link them in the document.

## Rules

- Blameless: describe actions and the information people had, never fault. "The deploy ran without a migration check", not "Sam forgot the check".
- Never invent timestamps or numbers. Mark gaps as unknown.
- Leave out secrets and personal data of customers.
- Name a person as owner only when the user does; otherwise use a role.

## Return

The postmortem path, the root cause in one sentence, and the action items with owners.
