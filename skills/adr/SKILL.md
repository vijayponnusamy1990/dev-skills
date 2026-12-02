---
name: adr
description: "Records one architecture decision as a numbered ADR in docs/adr: the context, the options considered, the choice, and its consequences. Use only when the user explicitly asks for /sdlc:adr to record or supersede a costly technical decision."
---

# Architecture decision record

Record one decision that is costly to reverse, so a future teammate knows what was chosen, what was rejected, and why. Fill in the [ADR template](references/adr.md).

## Steps

1. Read the request, the code and configuration the decision touches, and existing ADRs in `docs/adr/`. Check every claim about the current system against the code.
2. If an existing ADR already covers the decision, update or supersede it instead of writing a duplicate.
3. List at least two real options, including "do nothing" when it is viable. For each, state what it costs and what it makes harder later.
4. Ask the user for any missing constraint or preference that would change the choice, with your recommended answer. Do not choose for the user when the tradeoff is a business call; present it.
5. Write `docs/adr/NNNN-<slug>.md`, using the next unused four-digit number. Replace every placeholder and delete the guidance comments.
6. When this ADR supersedes another, set the old ADR's status to `Superseded by NNNN` and link both ways.
7. If `ARCHITECTURE.md` exists and the decision changes it, list the needed change in your return. Do not edit it unless asked.

## Rules

- One decision per ADR. Split a record that decides two things.
- Never rewrite the decision of an Accepted ADR. Supersede it.
- Set the status to Accepted only when a human approves.
- Never invent benchmarks, costs, or load figures. Mark them as unknown.

## Return

The ADR path, the decision and its main cost, and any blocking question.
