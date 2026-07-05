---
name: release-notes
description: Draft release notes from merged PRs since the last git tag. Use when the
  user asks to write, draft, or prepare release notes or a changelog entry for an
  upcoming release. Not for summarizing a single PR, and not for fixing formatting in
  an existing CHANGELOG.
argument-hint: "[version, e.g. v2.3.0]"
---

# release-notes

A successful run produces: `docs/releases/<version>.md` containing categorized release
notes for every PR merged since the last tag, verified against the actual merge list.

## Procedure

1. Ground: run `git tag --sort=-creatordate | head -5` and
   `git log <last-tag>..HEAD --merges --oneline`. If the user gave a version, use it;
   if not, propose the next patch version from the latest tag and state the
   assumption in your report. If there are no merges since the last tag, stop and
   report that — do not fabricate an empty release.
2. For each merge commit, read the PR title and body (GitHub tools if available,
   otherwise the commit message). Classify each PR as one of: **Breaking**,
   **Feature**, **Fix**, **Internal**. If a PR is ambiguous between Breaking and
   anything else, classify it Breaking — the costly mistake is under-warning.
3. Draft `docs/releases/<version>.md`: one section per non-empty category in the
   order above, one line per PR — imperative summary, then `(#PR)`. Omit the
   Internal section unless the user asked for it. Write for users of the software,
   not authors of the diff: name the visible behavior change, not the implementation.
4. Verify: count the PRs in the draft against the merge list from step 1 — every
   non-Internal merge appears exactly once. Confirm the file renders: no broken
   links, PR numbers match the log.
5. If `docs/releases/` doesn't exist, create it. If `<version>.md` already exists,
   stop and ask before overwriting — it may be a hand-edited draft.

## Report

Reply with the file path and the counts per category first. Then list only the
judgment calls: PRs you classified as Breaking, the version if you inferred it, and
any merge you could not classify (with your best guess and why). Do not restate the
notes themselves — the file is the deliverable.

## Before reporting done

- [ ] Every non-Internal merge since the last tag appears exactly once in the file
- [ ] Breaking changes have their own section at the top, or there are provably none
- [ ] File written to `docs/releases/<version>.md`, links and PR numbers verified
- [ ] Final message leads with the path and counts, not the process
