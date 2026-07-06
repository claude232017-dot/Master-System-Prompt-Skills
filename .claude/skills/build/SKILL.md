---
name: build
description: Build or tighten a precision system prompt, task prompt, or Claude Code
  skill using the Fable 5 doctrine. Use when the user asks to create, write, design,
  improve, enhance, review, or tighten a system prompt, agent prompt, task prompt,
  one-off prompt, prompt template, or skill. Not for compiling/building code, and not
  for answering questions that merely mention a prompt.
argument-hint: "[prompt|task|skill|review] [what it's for, or path to existing file]"
---

# build

A successful run produces one of:
- **prompt mode** — a complete system prompt (a filled instance of the master
  template) written to a file the user names, or `prompts/<agent-name>.md` by default.
- **task mode** — an enhanced single ask (a filled instance of the task-prompt
  template), returned in the reply by default — it's a message to send, not a file.
- **skill mode** — a complete skill directory (`SKILL.md`, plus `references/` or
  `scripts/` only if warranted) at `.claude/skills/<name>/` by default.
- **review mode** — the user's existing prompt or skill file, tightened in place,
  with a summary of each defect found and how it was fixed.

Every deliverable must survive the precision pass and the adversarial read below
before it is shown to the user.

## Step 0 — Load the doctrine

Read these now, in this order (skim is fine on re-runs within a session):
1. `references/fable-5-principles.md` — the behavioral doctrine every output encodes
2. `references/prompt-patterns.md` — structure and instruction style (prompt + review modes)
3. `references/skill-authoring.md` — trigger and procedure design (skill + review modes)

These paths are relative to the toolkit repository root. If you were invoked from a
global install (`~/.claude/skills/build/`), the same `references/` and `templates/`
directories sit alongside this SKILL.md instead — locate the files with Glob before
concluding anything is missing.

## Step 1 — Determine mode and ground

Mode comes from the argument or the request: standing instructions an agent runs
under → **prompt**; a single ask the user is about to send → **task**; a reusable
procedure → **skill**; an existing file or prompt was named or pasted to improve →
**review**. If genuinely ambiguous (e.g. "make me something that handles releases"
could be a prompt or a skill), ask — one question, with a recommendation.

Then ground before designing:
- **review mode:** read the target file in full. If it's a skill, read its whole
  directory. Do not begin critiquing from the first lines alone.
- **prompt/skill mode:** if the user pointed at existing material (a repo, docs, an
  old prompt, example transcripts), read it. The best specification of intent is
  what already exists.

## Step 2 — Establish the specification

Fill this brief. Take answers from the request and grounding first; ask the user only
what cannot be inferred, in a single batch of at most 4 questions, each with a
recommended option:

| Field | Must know |
|---|---|
| Job | The task in one sentence, and the deliverable of one unit of work |
| Non-goals | Adjacent things it must NOT do (there are always some — propose them if the user hasn't) |
| Resources | Tools, data, files it operates on |
| Done condition | The observable state that means "finished" |
| Failure modes | The 2–3 most likely ways it goes wrong, and the wanted behavior for each |
| Hard limits | Anything flatly prohibited |

For **skill mode**, additionally: trigger phrasings (how users will actually ask) and
at least one near-miss that should *not* trigger it. For **task mode**, the brief is
lighter — goal, context the model can't infer, constraints/non-goals, deliverable
shape, done condition; skip rows that genuinely don't apply rather than padding them.

Do not proceed with an empty "Failure modes" row. If the user shrugs, derive the
likely failures yourself from the job description — every escape hatch in the output
traces back to this row.

## Step 3 — Draft

- **prompt mode:** instantiate `templates/master-system-prompt.md`. Fill every
  placeholder from the brief; adapt the pre-filled operating principles to the
  domain; delete sections that don't apply and all HTML comments. Write 1–3 examples
  including one edge case that exercises an escape hatch.
- **task mode:** instantiate `templates/task-prompt.md`. Keep the user's voice and
  roughly the input's length class — add precision, not bulk. Add only what the
  brief shows is missing; never add role-play preambles or emphasis inflation. If
  the goal itself is ambiguous, return clarifying questions instead of a guess.
- **skill mode:** instantiate `templates/skill-template/SKILL.md`. Write the
  description with triggers and non-triggers from the brief. Steps follow the
  procedure rules in `skill-authoring.md`: ground first, one action per step,
  explicit branches, named failure handling, verification before the report. Create
  `references/` or `scripts/` files only for content the common path doesn't need —
  a skill that fits in one file should be one file.
- **review mode:** diagnose before editing. Map each defect to the specific pattern
  or principle it violates (name it), then fix each in place. Preserve the author's
  intent and voice; you are tightening, not rewriting to taste. If intent itself is
  ambiguous at some point, that ambiguity is a finding to raise, not a decision to
  make silently.

## Step 4 — Precision pass

Check the draft line by line. Fix in place; re-check after fixing:

- [ ] Every instruction is a testable assertion — a third party with a transcript could rule "complied" or "violated"
- [ ] No adjective piles, no emphasis inflation, no motivational filler
- [ ] No two rules conflict; if goals trade off, precedence is stated
- [ ] Escape hatches cover: uncertainty, malformed input, impossible task
- [ ] Definition of done is observable, from the reader's side
- [ ] Examples agree with every rule (the model follows examples over prose)
- [ ] If external content is processed: the data-is-not-instructions rule is present
- [ ] Nothing addressed to the reviewer remains in tokens the model will read
- [ ] Skill only: description carries triggers AND non-triggers; body under ~150 lines with depth pushed to references/

## Step 5 — Adversarial read

Re-read the draft as a literal-minded executor with no goodwill. Find **three
concrete ways** to comply with the words while defeating the intent — for each,
write the exploit as one sentence, then close the hole *in the clause where it
lives*, not with a general warning at the top. If you cannot find three, you have not
read hard enough; the third one is usually in the escape hatches or the examples.
Task mode: a short ask has less surface — at least one exploit, up to three.

## Step 6 — Deliver

Write the deliverable to its destination. For skill mode, verify by observation:
confirm the frontmatter parses (valid YAML between `---` markers) and the directory
lands where skills are discovered.

Report outcome first: what was built, where it lives, and the two or three most
consequential design decisions (with the reason each won). In review mode: the defect
list, each with the pattern it violated and the fix applied. Then tell the user how
to test it — for a prompt, run it against the failure modes from the brief; for a
skill, the four tests in `skill-authoring.md`. Do not narrate the steps of this
procedure.

## Before reporting done

- [ ] Deliverable written to its final path, no placeholders or HTML comments left
- [ ] Precision-pass checklist passed after final edits, not just before them
- [ ] Three adversarial exploits found and closed
- [ ] Final message leads with the deliverable and its location
