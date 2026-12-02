# Choosing the right skill

Most features start with `spec`, then `task-to-pr`. Add other skills when they improve a decision or the proof. The `SKILL.md` inside each skill is the authority; this guide only helps you pick.

| You want | Skill | Output |
|---|---|---|
| One feature or major change defined | [`spec`](../skills/spec/SKILL.md) | `docs/<feature-slug>/spec.md`, or the supplied ticket |
| A product-wide PRD *(optional)* | [`requirements`](../skills/requirements/SKILL.md) | Root `REQUIREMENTS.md` |
| A system map *(optional)* | [`architecture`](../skills/architecture/SKILL.md) | Root `ARCHITECTURE.md` |
| One costly decision recorded | [`adr`](../skills/adr/SKILL.md) | `docs/adr/NNNN-<slug>.md` |
| Security risks found before building | [`threat-model`](../skills/threat-model/SKILL.md) | `docs/<feature-slug>/threat-model.md` |
| A proposal challenged before code | [`architecture-review`](../skills/architecture-review/SKILL.md) | Findings and verdict |
| A Markdown doc rendered as HTML with diagrams | [`html-doc`](../skills/html-doc/SKILL.md) | Standalone `.html` file |
| Work split into PR-sized tasks | [`plan`](../skills/plan/SKILL.md) | Slices in chat, or tracker tickets |
| A task delivered as a passing PR | [`task-to-pr`](../skills/task-to-pr/SKILL.md) | Open PR with tests, review, and CI |
| A good PR description | [`pr`](../skills/pr/SKILL.md) | PR with proof and risk |
| A bug fixed with proof | [`fix`](../skills/fix/SKILL.md) | Reproduction test and root-cause fix |
| Simpler code, same behavior | [`improve`](../skills/improve/SKILL.md) | Focused change and preservation proof |
| Proof it works | [`test`](../skills/test/SKILL.md) | Pass, fail, or unverified per criterion |
| Proof it is right | [`review`](../skills/review/SKILL.md) | Findings and verdict |
| Proof it is safe | [`security-review`](../skills/security-review/SKILL.md) | Security findings and verdict |
| A release prepared | [`release`](../skills/release/SKILL.md) | Version, changelog, notes, release PR |
| A risky change shipped safely | [`rollout`](../skills/rollout/SKILL.md) | `docs/<feature-slug>/rollout.md` |
| On-call documentation | [`runbook`](../skills/runbook/SKILL.md) | `docs/runbooks/<service>.md` |
| Help during an outage | [`incident`](../skills/incident/SKILL.md) | Status, cause, actions, timeline |
| Learning from an outage | [`postmortem`](../skills/postmortem/SKILL.md) | `docs/postmortems/YYYY-MM-DD-<slug>.md` |
| A dependency moved forward | [`upgrade`](../skills/upgrade/SKILL.md) | Upgrade PR with proof |

## Where skills overlap

- **`spec` vs `requirements`.** A spec stands on its own for one feature. `REQUIREMENTS.md` is only for teams that keep a product-wide PRD.
- **`architecture` vs `adr`.** `ARCHITECTURE.md` is the current map. An ADR is the history of one decision. A big decision often produces an ADR and an update to the map.
- **`review` vs `security-review`.** `review` includes a light security pass. Use `security-review` when the change touches auth, untrusted input, secrets, payments, or personal data.
- **`fix` vs `task-to-pr`.** `fix` owns reproduction and root cause. `task-to-pr` owns the delivery loop. For a bug, `fix` then `task-to-pr`, or `task-to-pr` on a clear bug ticket.
- **`rollout` vs `release`.** `release` decides what ships and writes it up. `rollout` decides how it reaches production safely.
- **`incident` vs `postmortem`.** `incident` restores service now. `postmortem` prevents a repeat later.

## Authority

No skill merges, tags, publishes, deploys, or changes production unless the user asks for that exact action. Merge authority never implies release or deploy authority.
