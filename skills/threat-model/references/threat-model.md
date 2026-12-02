# [Feature or system] threat model

* Author: [Author name or handle]
* Status: [Draft | In Review | Approved]
* Date: [YYYY-MM-DD]
* Source: [Link to the spec, ADR, or ARCHITECTURE.md]

## Assets

| Asset | Why it matters | Who may read | Who may change |
|---|---|---|---|
| [Asset] | [Impact if lost or leaked] | [Roles] | [Roles] |

## Data flow and trust boundaries

```mermaid
flowchart LR
    user([User]) -->|HTTPS request| api[API]
    api -->|SQL| db[(Database)]
    subgraph trusted [Trusted zone]
        api
        db
    end
```

<!-- One line on each boundary: what crosses it and how it is authenticated. -->

## Threats

| ID | STRIDE | Where | Threat | Likelihood | Impact | Mitigation | Check |
|---|---|---|---|---|---|---|---|
| THR-1 | [S/T/R/I/D/E] | [Entry point] | [What the attacker does and gets] | [L/M/H] | [L/M/H] | [Control] | [Test or AC-n] |

## Accepted risks

<!-- Each threat left unmitigated, why, and the human who accepted it. Otherwise "None". -->

## Open decisions

* [Question]: [recommended answer]. [What it blocks.]
