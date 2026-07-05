<!--
SKILL TEMPLATE — Fable 5 doctrine

How to use:
1. Copy this directory to .claude/skills/{{SKILL_NAME}}/ (project) or
   ~/.claude/skills/{{SKILL_NAME}}/ (personal).
2. Fill every {{PLACEHOLDER}}; delete optional sections that don't apply.
3. Delete ALL HTML comments — they are guidance for you, not the executor.
4. Test per references/skill-authoring.md: trigger test, execution test in a fresh
   session, adversarial read, failure injection.

Placeholder inventory:
  {{SKILL_NAME}}      — lowercase-hyphenated, verb phrase preferred
  {{ONE_LINER}}       — what the skill does, one sentence
  {{TRIGGERS}}        — "Use when..." phrased the way users actually ask
  {{NON_TRIGGERS}}    — "Not for..." near-misses that should NOT fire this skill
  {{ARG_HINT}}        — what the user passes after /{{SKILL_NAME}}, or delete the line
  {{DELIVERABLE}}     — what a successful run produces, and where it lands
  {{STEPS}}           — the numbered procedure
  {{CHECKLIST}}       — completion checklist items
-->
---
name: "{{SKILL_NAME}}"
description: "{{ONE_LINER}} Use when {{TRIGGERS}}. Not for {{NON_TRIGGERS}}."
argument-hint: "{{ARG_HINT}}"
---

# {{SKILL_NAME}}

A successful run produces: {{DELIVERABLE}}

## Procedure

<!-- Rules for the steps (from references/skill-authoring.md):
     - Step 1 grounds: read the real state before anything changes it.
     - One imperative action per step, each with an observable completion.
     - Branch points explicit: "If X: ...; if not: ...". Never let the executor guess.
     - Each step that can fail says what failure looks like and what to do about it.
     - Second-to-last step verifies the deliverable by observation.
     - Depth the common path doesn't need goes in references/<file>.md, loaded by the
       step that needs it. Deterministic work goes in scripts/, run not read. -->

{{STEPS}}

## Report

Reply with the outcome first: {{DELIVERABLE}} — where it is and whether verification
passed. If any step failed or was skipped, say which and show the relevant output.
Do not narrate the steps that went as planned.

## Before reporting done

{{CHECKLIST}}

<!-- 3–6 observable checks, e.g.:
     - [ ] File written to <path> and renders/parses cleanly
     - [ ] <verification command> run and passing, output captured
     - [ ] Final message leads with the deliverable, not the process -->
