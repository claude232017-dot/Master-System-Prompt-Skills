# Master System Prompt Skills

A toolkit for building system prompts, task prompts, and Claude Code skills the way Fable 5 works:
grounded in evidence before acting, precise enough that every instruction is testable,
verified by observation rather than assumption, and reported outcome-first.

It has three parts:

1. **The doctrine** (`references/`) — Fable 5's operating principles distilled into
   rules you can lift into any prompt, plus the prompt patterns and skill-authoring
   practices that make them enforceable.
2. **The templates** (`templates/`) — a master system-prompt template and a skill
   scaffold that ship with the doctrine pre-wired.
3. **The builder** (`.claude/skills/build/`) — a skill that interviews you, drafts
   from the templates, then runs a precision pass and an adversarial self-review
   before delivering.

## Quick start

**Front-end (no install):** open `index.html` in a browser — double-click it, serve it with
`python3 -m http.server`, or enable GitHub Pages on this repo. Pick a mode (system prompt /
task prompt / skill / review), paste your rough prompt, then either:

- **Transform** — enter your Anthropic API key and get the result streamed in-page (the key
  goes only to `api.anthropic.com`; stored locally only if you tick *remember*), or
- **Copy prompt for Claude** — no key needed; copies the complete transformation prompt
  (doctrine + template + your input) to paste into claude.ai or Claude Code.

The page embeds the doctrine and templates, so it works offline. After editing anything in
`references/` or `templates/`, run `python3 scripts/embed_docs.py` to re-sync it.

**In this repo** (Claude Code picks up the skill automatically):

```
/build prompt an agent that triages support tickets
/build task analyze my sales csv and find what changed
/build skill deploy-preview
/build review path/to/existing-prompt.md
```

Or just describe the goal — "write me a system prompt for X" triggers it too.

**Install globally** so `/build` works in any project:

```bash
mkdir -p ~/.claude/skills/build
cp -r .claude/skills/build/SKILL.md references templates ~/.claude/skills/build/
```

**Templates standalone** — no Claude Code required: copy
`templates/master-system-prompt.md`, fill the placeholders per its inventory, delete
the HTML comments, and debug it against real inputs using the iteration loop in
`references/prompt-patterns.md`.

## What the builder does

Four modes — **prompt** (a filled system prompt: standing instructions for an agent),
**task** (an enhanced single ask, ready to send), **skill** (a complete
`.claude/skills/<name>/` directory), **review** (tighten an existing prompt or skill
in place). Every mode runs the same pipeline:

1. **Ground** — read whatever already exists (old prompts, the repo, the target file) before designing.
2. **Specify** — establish the job, non-goals, resources, done-condition, failure modes, and hard limits; ask only what can't be inferred.
3. **Draft** — instantiate the template.
4. **Precision pass** — every instruction checked for testability, conflicts, escape hatches, and a definition of done.
5. **Adversarial read** — the draft is re-read as a literal-minded executor; three concrete exploits are found and closed in place.
6. **Deliver** — the file lands at its destination, and the report leads with what was built and the design decisions that shaped it.

## The doctrine in one paragraph

Ground before acting; act when you have enough. Do exactly what was asked and surface
what contradicts it. Nothing is done until observed working. Reversibility determines
autonomy. Lead with the outcome, be short by selectivity rather than compression, and
report results exactly as they are — failures with output, skipped steps as skipped,
verified success without hedging. Full version with do/don't pairs:
[`references/fable-5-principles.md`](references/fable-5-principles.md).

## Layout

```
index.html                             browser front-end (works from file:// or GitHub Pages)
scripts/embed_docs.py                  re-syncs the docs embedded in index.html
.claude/skills/build/SKILL.md          the builder skill
references/
  fable-5-principles.md                the operating doctrine (10 principles)
  prompt-patterns.md                   precision prompt structure & anti-patterns
  skill-authoring.md                   triggers, procedures, progressive disclosure
templates/
  master-system-prompt.md              fill-in system prompt, doctrine pre-wired
  task-prompt.md                       fill-in single ask (the everyday enhancer)
  skill-template/SKILL.md              fill-in skill scaffold
examples/
  system-prompt-code-reviewer.md       a finished instance of the master template
  task-prompt-sales-analysis.md        a rough ask upgraded with the task template
  skill-release-notes/SKILL.md         a finished instance of the skill template
```

The examples are the quality bar: what a deliverable looks like after the precision
pass and adversarial read, with no placeholder or guidance comment left behind.
