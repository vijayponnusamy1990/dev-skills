# Team invitations

* Author: Example
* Status: Approved
* Date: 2026-12-01

## Problem

Workspace owners cannot add teammates themselves. They email support, who create accounts by hand, which takes about a day and sometimes adds the wrong address. Owners need to invite people directly and see who has joined.

## Goals

* An owner invites a teammate by email and the teammate joins the workspace from the email link.
* An owner sees pending invitations and can revoke one.

## Non-goals

* Bulk invites from a CSV file.
* Roles other than "member".
* Single sign-on provisioning.

## User journeys

### J-1: Owner invites a teammate

* Given: a signed-in workspace owner
* When: they enter `sam@example.com` on the Members page and press Invite
* Then: they see Sam listed as Pending, and Sam receives an email with a join link

### J-2: Teammate accepts

* Given: Sam has a valid invitation link and no account
* When: Sam opens the link and sets a password
* Then: Sam lands in the workspace as a member, and the owner sees Sam as Active

### J-3: Link is expired or revoked

* Given: an invitation older than 7 days, or one the owner revoked
* When: Sam opens the link
* Then: Sam sees "This invitation is no longer valid. Ask the workspace owner for a new one." and no account is created

### J-4: Non-owner tries to invite

* Given: a signed-in member who is not an owner
* When: they call `POST /workspaces/{id}/invitations`
* Then: the API returns 403 and no invitation is saved

## Technical design

```mermaid
sequenceDiagram
    actor Owner
    participant API
    participant DB as Database
    participant Mail as Email service
    actor Sam
    Owner->>API: POST /workspaces/{id}/invitations {email}
    API->>DB: insert invitation (token hash, expires_at)
    API->>Mail: send join link with token
    API-->>Owner: 201 Pending
    Sam->>API: POST /invitations/accept {token, password}
    API->>DB: check token hash, not expired or revoked
    API->>DB: create user and membership, mark invitation accepted
    API-->>Sam: 200 session
```

New table `invitations`: `id`, `workspace_id`, `email`, `token_hash`, `invited_by`, `expires_at`, `accepted_at`, `revoked_at`. The raw token is 32 random bytes, sent only in the email; the database stores its SHA-256 hash.

Endpoints: `POST /workspaces/{id}/invitations` (owner only), `DELETE /invitations/{id}` (owner only), `POST /invitations/accept` (public). Accept runs in one transaction so a token works once.

Testing seam: HTTP-level tests against a real test database. Fake only the email service, and assert on the message it would send.

## Decisions

| Decision | Chosen | Instead of | Why | Cost |
|---|---|---|---|---|
| Token storage | SHA-256 hash | Raw token | A database leak does not expose live links | Cannot resend the same link; resend creates a new one |
| Expiry | 7 days | No expiry | Limits the life of a forwarded link | Slow invitees need a new invite |

## Risks and rollout

Additive migration, safe to roll back by redeploying the previous version. Ship behind the `team_invites` flag, owners of internal workspaces first.

## Observability

Log `invitation.created`, `invitation.accepted`, and `invitation.rejected` with the reason. Count accept failures by reason.

## Acceptance

| ID | Done when | Proves | How to check |
|---|---|---|---|
| AC-1 | Owner invites an email and sees it as Pending; one email is sent | J-1 | API test plus browser check of Members page |
| AC-2 | Accepting a valid token creates a member and marks the invitation accepted | J-2 | API test |
| AC-3 | Accepting the same token twice creates one account | J-2 | API test with two concurrent accepts |
| AC-4 | Expired or revoked tokens show the invalid message and create nothing | J-3 | API test and browser check |
| AC-5 | Non-owners get 403 and nothing is saved | J-4 | API test |

## Open decisions

* Should inviting an email that is already a member return an error? Recommended: return 409 with "Already a member". Does not block delivery.
