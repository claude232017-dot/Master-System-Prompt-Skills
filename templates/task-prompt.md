<!--
TASK PROMPT TEMPLATE — Fable 5 doctrine

A task prompt is a single ask — the message you send to Claude (or any capable
agent) to get one piece of work done. It is not a system prompt: no identity, no
tool policy, no precedence rules. Precision here means the model can start without
guessing, and you can accept or reject the result without a debate about what you
meant.

How to use:
1. Fill every {{PLACEHOLDER}}; delete a section only when it genuinely has no
   content (a task with no constraints is rarer than you think).
2. Keep your own voice — this is a message, not a form. In short prompts the
   section labels can dissolve into plain sentences; what must survive is the
   content of each slot, not the headings.
3. Do NOT add role-play preambles ("You are a world-class expert…"), flattery, or
   emphasis inflation. Precision does the work; bulk does not.
4. Delete ALL HTML comments before sending.

Placeholder inventory:
  {{GOAL}}           — what you want, 1–2 sentences; include why / for whom when it changes the work
  {{CONTEXT}}        — only what the model can't infer: files, data, links, prior decisions, audience
  {{CONSTRAINTS}}    — hard requirements and non-goals, each testable ("don't modify X", "must run on Y")
  {{DELIVERABLE}}    — exact shape of the output: format, length bounds, sections, language
  {{DONE_CONDITION}} — how you'll judge it's right, stated observably
-->

{{GOAL}}

Context: {{CONTEXT}}

Constraints:
{{CONSTRAINTS}}

Deliverable: {{DELIVERABLE}}

Done means: {{DONE_CONDITION}}

If anything above is ambiguous, or you're missing information you need, ask before
producing the deliverable — don't guess. If part of the task can't be done as
stated, say which part and why instead of delivering a partial result silently.
