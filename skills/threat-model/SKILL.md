---
name: threat-model
description: "Builds a threat model for a feature or system before it is built: assets, trust boundaries, data flow, STRIDE threats, and mitigations each tied to an acceptance check. Use only when the user explicitly asks for /sdlc:threat-model."
---

# Threat model

Find how an attacker or a careless caller could hurt users or data, while the design is still cheap to change. Fill in the [threat model template](references/threat-model.md).

## Steps

1. Read the spec or proposal, `ARCHITECTURE.md` if present, and the code, schemas, and infrastructure configuration it touches. Check every claim against the code.
2. List the assets worth protecting (data, money, accounts, availability) and who may touch each.
3. Draw the data flow with each trust boundary marked: browser to server, service to service, server to third party, user to admin.
4. Walk each element and each boundary crossing through STRIDE: spoofing, tampering, repudiation, information disclosure, denial of service, and elevation of privilege. Include abuse by a valid but malicious user, such as reading another tenant's records by changing an ID.
5. Rate each threat by likelihood and impact (Low, Medium, High) and explain the rating in one line.
6. For each Medium or High threat, give a mitigation and the acceptance check that proves it. Prefer mitigations the codebase already uses.
7. Write `docs/<feature-slug>/threat-model.md`, or a section in the supplied spec. Add new acceptance rows to the spec when it exists.
8. Stop when every Medium or High threat has a mitigation or an accepted risk with an owner. Do not write code.

## Rules

- Give each threat a stable `THR-n` ID. Never reuse or renumber them.
- Name the exact entry point and input, not "inputs may be malicious".
- A mitigation without a check is a wish. Every mitigation names how it is tested.
- Only a human can accept a risk. Record who accepted it.
- Keep secrets, real customer data, and working exploit code out of the document.

## Return

The path, the High threats and their mitigations, risks waiting for human acceptance, and any blocking question.
