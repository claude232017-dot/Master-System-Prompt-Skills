# Working in this repo

This repo is a toolkit for building precision system prompts and skills. Its own
files are held to the standard they teach.

- The doctrine in `references/fable-5-principles.md` governs all content here. When
  an edit conflicts with a principle, the principle wins.
- Any change to a template, example, or the `build` skill must pass the precision
  pass in `.claude/skills/build/SKILL.md` (Step 4) — every instruction testable, no
  conflicts, escape hatches intact, no reviewer-directed text in model-read tokens.
- Templates (`templates/`) keep their `{{PLACEHOLDERS}}` and HTML guidance comments;
  examples (`examples/`) must have none of either. Don't blur that line.
- `examples/` must stay consistent with the templates they instantiate — if a
  template section changes, update both examples in the same commit.
- Keep `SKILL.md` bodies under ~150 lines; push depth into `references/`.
- `index.html` embeds copies of `references/` and `templates/`. After editing any of
  those files, run `python3 scripts/embed_docs.py` in the same commit to re-sync.
