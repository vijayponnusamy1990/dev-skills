---
name: security-review
description: "Runs an independent, read-only security review of a diff, branch, or service: auth and access control, untrusted input, secrets, dependencies, and data exposure. Use only when the user explicitly asks for /sdlc:security-review."
---

# Security review

Find the holes an attacker would use before the code ships. Report only what you can show.

## Reviewer

Someone who did not write the change: a fresh subagent, or another agent CLI run read-only. If no independent reviewer is available, report that review is blocked. The reviewer changes nothing and never runs an attack against a shared or production system.

## Target

The user's target, or else every change on this branch against the default branch. Read the threat model if one exists and check each `THR-n` mitigation.

## Steps

1. Map every entry point the target adds or changes: HTTP routes, message handlers, CLI arguments, file uploads, webhooks, and scheduled jobs. For each, note who can call it.
2. **Access control.** Confirm each entry point checks authentication and authorization on the server. Try another user's or tenant's IDs. Check that admin-only actions stay admin-only.
3. **Untrusted input.** Trace each input to where it is used. Check for injection in SQL, shell, templates, file paths, URLs (server-side request forgery), deserialization, and regular expressions with catastrophic backtracking.
4. **Secrets.** Search the diff and history for keys, tokens, and passwords. Check that secrets do not reach logs, error messages, client bundles, or URLs.
5. **Data exposure.** Check that responses, logs, and analytics events do not leak personal or internal data beyond what the caller may see.
6. **Web specifics,** when relevant: cross-site scripting, cross-site request forgery, cookie flags, CORS, and security headers.
7. **Dependencies.** Run the ecosystem's audit tool if present (`npm audit`, `pip-audit`, `govulncheck`, `cargo audit`, `osv-scanner`). Report only vulnerabilities reachable from the changed code as Must fix.
8. **Abuse.** Check rate limits, size limits, and pagination where a caller could exhaust resources.

## Findings

```text
Critical / High / Medium / Low
Where: path/file:line
Weakness: CWE name or plain description
Attack: who can do what, with which input
Proof: Ran it locally / Traced it / Read it
Fix: a short direction
```

Keep proof-of-concept inputs minimal. Never paste a real secret into a finding; name its location and type.

## Verdict

```text
VERDICT: Approve | Request changes | Blocked
THREATS_CHECKED: <THR-n results, or "no threat model">
CHECKS_RUN: <tools and commands, with results>
UNVERIFIED: <what you could not check, or None>
REVIEWED_AT: <commit SHA>
```

Any Critical or High finding means `Request changes`. If you find a live secret, tell the user to rotate it; do not rotate it yourself.
