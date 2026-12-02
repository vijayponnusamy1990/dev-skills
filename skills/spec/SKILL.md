---
name: spec
description: "Writes a feature spec: the feature's requirements (problem, goals, user journeys) plus the technical design and acceptance checks an agent builds from. Interviews the user on open choices first. The spec is the ticket. Use only when the user explicitly asks for /sdlc:spec."
---

# Spec

Fill in the [spec template](references/spec.md) for one feature or major change. The top half defines what to build and for whom. The bottom half defines how to build and prove it. The spec is the ticket.

## Steps

1. Read the request and the code it touches. Read `ARCHITECTURE.md` and `REQUIREMENTS.md` if they exist, but do not require them.
2. Answer what you can from the codebase. Never ask the user a question the code already answers.
3. Interview the user on unresolved decisions that change behavior, data, interfaces, or security. Ask one or two related questions at a time, each with your recommended answer. Resolve one branch before moving to the next.
4. Copy the template into the supplied ticket, or into `docs/<feature-slug>/spec.md` if there is none. Fill every section, replace every bracketed placeholder, and delete the guidance comments. Write "None" where a section has nothing.
5. If `ARCHITECTURE.md` or `REQUIREMENTS.md` exists, check the spec against it and ask the user to settle any disagreement.
6. If the feature crosses a trust boundary (auth, payments, personal data, file upload, public API), recommend [threat-model](../threat-model/SKILL.md) in your return.
7. Stop when another agent could build the feature without guessing a decision. Do not plan or write code.

## Rules

- Keep existing `AC-n`, `J-n`, `REQ-n`, and `INV-n` IDs. Never reuse or renumber them.
- Link to `ARCHITECTURE.md` or `REQUIREMENTS.md` only when they exist. Do not copy them or invent IDs.
- Every journey has at least one acceptance row that proves it. Include journeys for denied, invalid, and failed paths.
- Every spec has a diagram that agrees with the text.
- Describe interfaces, schemas, rules, and testing seams (the highest useful boundary to test at, and what not to mock). Leave the file list to the agent that builds it.
- For code that does not exist yet, describe each check as a scenario and its expected result.
- Take the author from the request, or else from `git config user.name`. Set the date each time the spec changes.
- Set the status to Approved only when a human approves. After delivery, set it to Delivered and link the PR.

## Return

The spec location, the main decision and its tradeoff, and any blocking question.
