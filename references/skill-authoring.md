# Skill Authoring Guide

How to write Claude Code skills that trigger at the right moment and execute with
precision. A skill is a procedure the model loads on demand: the frontmatter
`description` is always in context and decides *when* it fires; the body is loaded
*after* it fires and decides *how* the work goes. Write the two for those different
jobs.

---

## Anatomy

```
my-skill/
├── SKILL.md          # required: frontmatter + procedure
├── references/       # optional: depth loaded only when needed
│   └── details.md
└── scripts/          # optional: deterministic steps as code
    └── check.sh
```

Project skills live in `.claude/skills/<name>/` in the repo; personal skills in
`~/.claude/skills/<name>/`. Users invoke a skill as `/<name>`, and the model may also
invoke it autonomously when the description matches the task.

## Frontmatter

```yaml
---
name: release-notes
description: Draft release notes from merged PRs since the last tag. Use when the
  user asks to write, draft, or update release notes or a changelog for a release.
  Not for CHANGELOG-format lint fixes or for summarizing a single PR.
argument-hint: "[version, e.g. v2.3.0]"
---
```

- **`name`** — lowercase, hyphenated, a verb or verb phrase when possible. This is what users type after `/`.
- **`description`** — the trigger. It competes against every other skill description in context, so it must carry three things: what the skill does (one sentence), the phrases and situations that should trigger it ("Use when..."), and what should *not* trigger it ("Not for..."). Write the trigger phrases the way users actually talk, not the way the skill thinks of itself.
- **`argument-hint`** — optional; shown at the prompt to tell users what to pass.
- **`disable-model-invocation: true`** — optional; makes the skill user-invocable only. Use for skills with side effects the model shouldn't decide to run on its own (deploys, publishing, anything outward-facing).
- **`allowed-tools`** — optional; restricts what the skill may use. Prefer setting it for skills that should be read-only.

The description is the most-read, least-edited line of most skills. If a skill
misfires or fails to fire, fix the description before touching the body.

## Progressive disclosure

Context is a budget. Spend it where it changes behavior:

- **Description** (always loaded): trigger conditions only.
- **SKILL.md body** (loaded on trigger): the procedure — everything needed on the common path, and nothing else. Target under ~150 lines; hard ceiling ~500.
- **`references/`** (loaded when a step says to): background, edge-case detail, format specs. A step reads "For X, read `references/x.md`" — the model loads it only on that branch.
- **`scripts/`** (executed, not read): anything deterministic. If a step is "run these six commands and parse the output," make it one script invocation. Code is cheaper than prose, and it can't be paraphrased wrong.

The test for what goes in the body: "does the model need this on the *common* path?"
If only sometimes, it's a reference. If it's mechanical, it's a script.

## Writing the procedure

The body is instructions to a capable executor who has never seen this repo before.

1. **State the goal and the deliverable first.** One paragraph: what a successful run produces and where it ends up.
2. **Number the steps.** Imperative voice, one action per step, each with an observable completion ("the command prints the tag name" — not "understand the tagging scheme").
3. **Ground first.** The first step reads the real state (files, git log, running services) before any step changes anything. See principle 1 in `fable-5-principles.md`.
4. **Make decision points explicit.** Where the path branches, write the condition and both branches: "If the tag exists, continue. If not, ask the user which commit to tag — do not guess."
5. **Name the failure modes.** For each step that can fail, say what failure looks like and what to do — retry, fall back, or stop and report. An unnamed failure mode gets improvised.
6. **Verify by observation.** Before the reporting step, one step confirms the deliverable actually works — render the file, run the tests, hit the endpoint. "Should be fine" never appears in a skill.
7. **End with the report format.** What the final message to the user contains, outcome first.

Include a checklist at the end for multi-step skills — models track checklists more
reliably than prose across a long execution:

```
Before reporting done:
- [ ] Draft covers every merged PR since the last tag
- [ ] Breaking changes listed in their own section
- [ ] File written to docs/releases/ and renders without broken links
- [ ] Final message leads with the file path and PR count
```

## Style rules

- Second person, imperative: "Run the tests", not "The tests should be run."
- Concrete over abstract: name the actual commands, paths, and formats.
- No motivational filler. "Be thorough" is not a step.
- Don't restate what the model already does well (how to use Grep, how to write markdown). Instruct only where behavior must differ from default.
- Skill-specific terms defined at first use; no shorthand the executor must decode.

## Testing a skill

A skill is tested the way a prompt is: by running it.

1. **Trigger test.** In a fresh session, phrase the request the way a user would — don't name the skill. Does it fire? Then phrase a near-miss request that should *not* trigger it. Does it stay quiet?
2. **Execution test.** Run it on a real case in a fresh session (no accumulated context to lean on). Watch where the model hesitates, improvises, or re-reads — each such moment marks an imprecise step.
3. **Adversarial read.** Read each step as a literal-minded executor with no goodwill. Find three ways to comply with the words while defeating the intent. Close each hole in the step where it lives, not with a general warning at the top.
4. **Failure injection.** Make one step fail (missing file, failing test) and confirm the skill's failure handling does what it says — reports the failure faithfully rather than routing around it.

Keep the trigger phrasings and test cases in a comment or a `references/test-cases.md`;
they are the skill's regression suite when it's edited later.
