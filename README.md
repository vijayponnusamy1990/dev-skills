# Dev Skills

**Senior engineering habits for Gemini, across the whole software development life cycle.**

Small, opt-in skills for [Gemini CLI](https://github.com/google-gemini/gemini-cli) and Antigravity that take work from an idea to a running, observable, maintainable system: requirements, design, planning, build, verification, release, and operations.

Inspired by [Blueprint](https://github.com/owainlewis/blueprint), extended from design-to-PR to the full SDLC.

---

## Our take

**As models get smarter, skills get simpler.**

Agents already know how to write code. What they lack is the judgment experienced engineers bring: write down what you are building before you build it, prove it works, get someone else to check it, ship it so you can undo it, and learn from what breaks.

So each skill is short. It gives the agent three things and trusts it with the rest:

| | |
|---|---|
| **A template** | The shape of a good spec, ADR, rollout plan, runbook, or postmortem. |
| **A standard of proof** | Every check passes, every acceptance criterion has a test, and the test fails when the change is reverted. |
| **A second pair of eyes** | A fresh reviewer, ideally a different model, checks the work before a human sees it. |

## Quick start

**1. Install as a Gemini CLI extension**

```bash
# From a local clone
gemini extensions install /path/to/dev-skills

# Or link it while you edit the skills
gemini extensions link /path/to/dev-skills

# Or from GitHub
gemini extensions install https://github.com/vijayponnusamy1990/dev-skills
```

Restart Gemini CLI, then run `/skills list` to see the skills and `/help` to see the `/sdlc:*` commands. Other install options are in [Install](#install).

**2. Spec one feature.**

```text
/sdlc:spec team invitations by email
```

The agent reads the codebase, interviews you on open choices, and writes `docs/team-invites/spec.md`.

**3. Ship it.**

```text
/sdlc:task-to-pr docs/team-invites/spec.md
```

The agent builds it, runs every check until green, opens a pull request, gets an independent review, waits for CI, fixes what comes back, and leaves the PR open for you.

**4. Release and run it.**

```text
/sdlc:rollout docs/team-invites/spec.md
/sdlc:release
/sdlc:runbook invites-service
```

See a filled-in spec in the [example](examples/team-invites/spec.md).

## The life cycle

```mermaid
flowchart LR
    D["Discover<br/>requirements, spec"] --> A["Design<br/>architecture, adr,<br/>threat-model"]
    A --> AR{"architecture-review"}
    AR -->|changes| A
    AR --> P["Plan<br/>plan"]
    P --> B["Build<br/>task-to-pr, pr,<br/>fix, improve"]
    B --> V["Verify<br/>test, review,<br/>security-review"]
    V -->|findings| B
    V --> R["Release<br/>release, rollout"]
    R --> O["Operate<br/>runbook, incident,<br/>postmortem"]
    O -->|action items| D
    O --> M["Maintain<br/>upgrade, fix, improve"]
    M --> V
```

Skip any stage the work does not need. A small, clear fix can go straight to Build.

### Discover

| Skill | Use it when | You get |
|---|---|---|
| [`/sdlc:spec`](skills/spec/SKILL.md) | A feature has decisions to settle first | Requirements, journeys, diagram, design, and acceptance checks |
| [`/sdlc:requirements`](skills/requirements/SKILL.md) | You keep a product PRD separate from specs *(optional)* | Root `REQUIREMENTS.md` of user stories |

### Design

| Skill | Use it when | You get |
|---|---|---|
| [`/sdlc:architecture`](skills/architecture/SKILL.md) | Designing a system's shape *(optional)* | Root `ARCHITECTURE.md` with data flow and invariants |
| [`/sdlc:adr`](skills/adr/SKILL.md) | One decision is costly to reverse | A numbered ADR with options and consequences |
| [`/sdlc:threat-model`](skills/threat-model/SKILL.md) | A feature crosses a trust boundary | STRIDE threats with mitigations tied to checks |
| [`/sdlc:architecture-review`](skills/architecture-review/SKILL.md) | A design choice is costly to get wrong | Findings and a verdict before any code |
| [`/sdlc:html-doc`](skills/html-doc/SKILL.md) | You want to share a Markdown doc as a web page | Standalone HTML with rendered Mermaid and SVG diagrams |

### Plan

| Skill | Use it when | You get |
|---|---|---|
| [`/sdlc:plan`](skills/plan/SKILL.md) | A spec is too big for one PR | Ordered vertical slices, or tracker tickets |

### Build

| Skill | Use it when | You get |
|---|---|---|
| [`/sdlc:task-to-pr`](skills/task-to-pr/SKILL.md) | A spec or task is ready to build | A tested, reviewed, open pull request |
| [`/sdlc:pr`](skills/pr/SKILL.md) | Opening or tightening a PR | A concise PR with proof and risk |
| [`/sdlc:fix`](skills/fix/SKILL.md) | A bug is reported | A reproduction test, a root-cause fix, and proof |
| [`/sdlc:improve`](skills/improve/SKILL.md) | Code works but is hard to follow | Simpler code with the same behavior |

### Verify

| Skill | Use it when | You get |
|---|---|---|
| [`/sdlc:test`](skills/test/SKILL.md) | You need to know it works | Every check green, and pass or fail for each criterion |
| [`/sdlc:review`](skills/review/SKILL.md) | You need to know it is right | Spec fit, correctness, design findings, and a verdict |
| [`/sdlc:security-review`](skills/security-review/SKILL.md) | The change touches auth, input, secrets, or data | Security findings and a verdict |

### Release

| Skill | Use it when | You get |
|---|---|---|
| [`/sdlc:release`](skills/release/SKILL.md) | Merged work is ready to ship | Version, changelog, release notes, and a release PR |
| [`/sdlc:rollout`](skills/rollout/SKILL.md) | A change carries production risk | Ordered steps, health gates, and rollback |

### Operate

| Skill | Use it when | You get |
|---|---|---|
| [`/sdlc:runbook`](skills/runbook/SKILL.md) | A service needs on-call docs | Alerts mapped to diagnosis and safe actions |
| [`/sdlc:incident`](skills/incident/SKILL.md) | Production is broken now | Read-only diagnosis, a proposed mitigation, and a timeline |
| [`/sdlc:postmortem`](skills/postmortem/SKILL.md) | An incident is resolved | A blameless postmortem with owned actions |

### Maintain

| Skill | Use it when | You get |
|---|---|---|
| [`/sdlc:upgrade`](skills/upgrade/SKILL.md) | A dependency or runtime is behind | A safe, proven upgrade PR |

`fix` and `improve` also belong here: most maintenance is fixing bugs and simplifying code.

## Opt-in by design

Dev Skills runs only when you ask. "Fix this bug" gets Gemini's normal behavior; `/sdlc:fix this bug` gets the full workflow. Each `/sdlc:*` command activates its skill, and each skill description says it is for explicit use, so Gemini does not pull a heavy workflow into a quick question.

Agents never merge, release, deploy, or change production unless you ask for that exact action. See [GEMINI.md](GEMINI.md).

## Install

| Target | How |
|---|---|
| Gemini CLI, all projects | `gemini extensions install <path-or-git-url>` (skills, `/sdlc:*` commands, and `GEMINI.md` policy) |
| Gemini CLI, user symlinks | `./scripts/install --user` links skills into `~/.gemini/skills/` and commands into `~/.gemini/commands/sdlc/` |
| One project | `./scripts/install --project <repo>` links skills into `<repo>/.gemini/skills/` and commands into `<repo>/.gemini/commands/sdlc/` |
| Antigravity, all projects | `./scripts/install --user --agents` links each skill into `~/.gemini/config/skills/` |
| Antigravity, one project | `./scripts/install --project <repo> --agents` links each skill into `<repo>/.agents/skills/` |

Skills follow the open Agent Skills format (`SKILL.md` with `name` and `description`), so the same folders also work in other agents that read it.

## Repository layout

```text
gemini-extension.json   Extension manifest
GEMINI.md               Policy loaded with the extension
commands/sdlc/*.toml    /sdlc:* slash commands, one per skill
skills/<name>/SKILL.md  One skill per SDLC phase or outcome
skills/<name>/references/  Templates the skill fills in
guides/                 How to choose and combine skills
examples/               A filled-in spec
scripts/check           Validates skills, commands, and links
```

## Guides

- [Choosing a skill](guides/choosing-a-skill.md): where each skill starts and stops.
- [Workflows](guides/workflows.md): paths through the life cycle for common kinds of work.
- [Verification](guides/verification.md): set up testing and review in any repository.

## Contributing

Run `./scripts/check` before opening a pull request. Read [CONTRIBUTING.md](CONTRIBUTING.md).
