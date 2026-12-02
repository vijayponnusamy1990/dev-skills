---
name: release
description: "Prepares a release from merged work: picks the semantic version, updates the changelog, writes release notes, and checks release readiness. Stops before tagging or publishing unless the user explicitly authorizes it. Use only when the user explicitly asks for /sdlc:release."
---

# Release

Prepare a release a user can trust and an operator can roll back. Preparing is not publishing.

## Steps

1. Find the last release tag (`git describe --tags --abbrev=0`) and list the merged pull requests and commits since it. Read the repository's release instructions and scripts, and follow them where they exist.
2. Classify each change as breaking, feature, fix, security, or internal. Use Conventional Commit types and PR labels as evidence, but read the diff when they disagree.
3. Pick the next version with Semantic Versioning: major for a breaking change, minor for a feature, patch for fixes only. Before 1.0.0, say how the project treats breaking changes. Ask the user if the choice is unclear.
4. Check readiness:
   - CI passes on the release commit.
   - No open `Must fix` review finding or Critical or High security finding on included work.
   - Every database migration is backward compatible with the previous version, or the [rollout](../rollout/SKILL.md) plan covers it.
   - Every breaking change has an upgrade note.
5. Update `CHANGELOG.md` using the [template](references/changelog.md), keeping the existing format if one exists. Bump the version in the project's manifest files.
6. Write release notes for users, using the [template](references/release-notes.md): what they can now do, what changed, and what they must do to upgrade.
7. Open a release pull request with these changes using [pr](../pr/SKILL.md).
8. Stop. Tag, publish packages, create the hosted release, or deploy only when the user explicitly asks for that action, and only after the release PR merges.

## Rules

- Write for the user of the software, not the team. "Exports now include archived projects", not "refactor export query".
- Leave internal-only changes out of the release notes. Keep them in the changelog only if the project already does.
- Never move or delete an existing tag.
- Never publish from a branch other than the one the project releases from.

## Return

The proposed version and why, readiness results, the release PR link, and the exact commands left for the human to tag and publish.
