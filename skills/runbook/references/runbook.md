# [Service] runbook

* Owner: [Team or person]
* Last reviewed: [YYYY-MM-DD]
* Escalation: [Who to page next, and how]

## What it does

<!-- Two sentences: what the service does and who depends on it. -->

## Dependencies

| Dependency | Used for | What users see when it fails |
|---|---|---|
| [Database] | [Purpose] | [Symptom] |

## Healthy looks like

<!-- The signals and normal ranges that show the service is working, with dashboard links. -->

## Alerts

### [Alert name exactly as configured]

* Means: [What is wrong, in one line]
* Confirm: [Read-only command or query]
* Likely causes: [In order of likelihood]
* Act: [Safe steps in order. Mark each state-changing step.]
* Escalate when: [Condition]

## Recovery

### Bad deploy

<!-- How to roll back, and how to confirm the rollback worked. -->

### Dependency outage

### Overload

## Common commands

```bash
# [read-only] <what it shows>
<command>
```

## Gaps

<!-- Failure modes with no alert, alerts with no action, missing dashboards. -->
