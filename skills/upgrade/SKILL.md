---
name: upgrade
description: "Upgrades a dependency, framework, language runtime, or base image with proof it is safe: reads the changelog for breaking changes, makes the smallest migration, and runs every check. Use only when the user explicitly asks for /sdlc:upgrade."
---

# Upgrade

Move a dependency forward without surprising anyone. One upgrade per pull request.

## Steps

1. Identify the current and target versions from the lock file and the request. If no target is given, propose the latest stable version and the latest version within the current major, and ask.
2. Read the release notes, changelog, and migration guide for every version between current and target. List each breaking change, deprecation, and security fix that applies to this codebase.
3. Search the codebase for every use of each changed API. Note which ones need edits.
4. If the jump is large, propose stepping through intermediate majors, one pull request each.
5. Update the manifest and lock file with the project's package manager. Never hand-edit a lock file.
6. Make the smallest code changes the breaking changes require. Replace deprecated calls that the new version warns about. Leave other cleanup for later.
7. Follow [test](../test/SKILL.md) until every check passes. Run the app's main flows when the dependency affects runtime behavior (a web framework, ORM, or HTTP client).
8. Open a pull request with [pr](../pr/SKILL.md). List breaking changes and how each was handled under "What changed", and transitive dependency changes under "Where to look closely".

## Rules

- Never pin to a pre-release or unmaintained fork unless the user asks.
- Never silence a new deprecation warning or type error to get green. Fix it or report it.
- Treat runtime, database driver, and auth library upgrades as High risk.
- If a check fails in a way the changelog does not explain, stop and report it with the output.

## Return

The version change, the breaking changes found and how each was handled, the checks run, the PR link, and anything unverified.
