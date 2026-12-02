# [Feature name]

* Author: [Author name or handle]
* Status: [Draft | Proposed | In Review | Approved | Delivered (PR link)]
* Date: [YYYY-MM-DD]

## Problem

<!-- Who is affected, what goes wrong for them today, and why it matters. Two to four sentences. -->

## Goals

<!-- What this feature achieves. Each goal is an outcome someone can check. -->

* Goal 1

## Non-goals

<!-- What this change does not do. This sets the limit for the agent that builds it. -->

* Non-goal 1

## User journeys

<!-- One journey for each thing a user does with this feature, and one for each way it
goes wrong: denied, invalid input, and failure. Cite REQ-n only if REQUIREMENTS.md exists. -->

### J-1: [Short name]

* Given: [who the user is and the state they start from]
* When: [what the user does]
* Then: [what the user sees and what is saved]

## Technical design

<!-- A Mermaid diagram of the main flow: the parts this change touches, what moves between
them, and the order. Keep it to one screen and label every arrow. -->

```mermaid
sequenceDiagram
    actor User
    participant App
    User->>App: [request]
    App-->>User: [result]
```

<!-- What the agent needs to build it: modules and interfaces it changes, data and schema
changes, API contracts, migrations, and testing seams (the highest useful boundary to
test at, and what not to mock). Name any change to ARCHITECTURE.md if one exists. -->

## Decisions

| Decision | Chosen | Instead of | Why | Cost |
|---|---|---|---|---|
| [Decision] | [Choice] | [Strongest alternative] | [Reason] | [What it costs] |

## Risks and rollout

<!-- Only real risks for this change: security and privacy, data migration, compatibility,
and how to release and roll back. Link rollout.md if one is needed. -->

## Observability

<!-- How an operator knows this feature works in production: the log events, metrics, or
traces it emits, and any alert. Write "None" for internal-only changes. -->

## Acceptance

| ID | Done when | Proves | How to check |
|---|---|---|---|
| AC-1 | [Observable result] | [J-n, and REQ-n or INV-n if used] | [Test, command, or browser flow] |

## Open decisions

<!-- Each unanswered question, your recommended answer, and whether it blocks delivery. -->

* [Question]: [recommended answer]. [Blocks delivery, or does not.]
