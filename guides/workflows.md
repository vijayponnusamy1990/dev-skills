# Common workflows

Use the shortest path that gives the work enough decisions and proof.

## A small, decided change

```text
task and checks → /sdlc:task-to-pr → passing open PR
```

Do not write a spec or plan just to add process.

## A new feature

```text
/sdlc:spec → (/sdlc:threat-model) → (/sdlc:architecture-review) → (/sdlc:plan) → /sdlc:task-to-pr
```

The spec is the ticket. Add a threat model when the feature crosses a trust boundary, a review when a design choice is costly, and a plan when the spec needs several PRs.

## A new project

```text
/sdlc:requirements (optional) → /sdlc:architecture → /sdlc:adr per big decision → /sdlc:architecture-review
```

Then spec features one at a time.

## A bug

```text
/sdlc:fix → /sdlc:pr (or /sdlc:task-to-pr for the full loop)
```

The reproduction test stays as a regression guard.

## Shipping

```text
merged PRs → /sdlc:rollout (for risky changes) → /sdlc:release → human tags, publishes, and deploys
```

The agent prepares; a human publishes unless they explicitly ask the agent to.

## When production breaks

```text
/sdlc:incident → mitigation approved by a human → /sdlc:fix → /sdlc:postmortem → action items → /sdlc:spec or /sdlc:fix
```

## Keeping a service healthy

```text
/sdlc:runbook → /sdlc:upgrade (regularly) → /sdlc:improve (when code gets hard to change)
```

## Stop conditions

Document skills stop with a document ready for review. `plan` stops with tasks. `test` reports evidence. Reviews report findings and a verdict. Delivery stops with an open PR, or a verified merge when asked. `release` stops with a release PR. `incident` stops when impact ends or when it must escalate. Return to the source document when work reveals a wrong requirement or design.
