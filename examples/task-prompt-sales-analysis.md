# Example: enhanced task prompt

*A rough ask upgraded with `templates/task-prompt.md`. Note what the enhancement adds —
context the model can't infer, testable constraints, a deliverable spec, an observable
done condition, an escape hatch — and what it doesn't: no role-play preamble, no
padding, and the author's voice intact.*

**The rough ask:**

> look at this sales csv and tell me what's interesting

**The enhanced task prompt:**

---

Analyze the attached Q2 sales CSV (columns: date, region, sku, units, revenue) and
identify what changed relative to Q1 — I'm preparing talking points for Monday's
revenue review with the sales VPs.

Context: Q1 figures are in the second attached file, same columns. EMEA switched to a
new pricing tier on May 1, so treat EMEA pre-May and post-May as separate periods
rather than one trend.

Constraints:
- Base every claim on the data in the files — no industry benchmarks, no assumptions
  about seasonality.
- Ignore SKUs with under 50 units in a quarter; they're noise.

Deliverable: at most 5 findings, one short paragraph each, ordered by revenue impact.
For each: the finding, the specific numbers behind it (with the Q1 comparison), and one
sentence on how to phrase it for the review. Plain prose, no charts.

Done means: every finding cites figures I can verify against the CSVs, and none rely on
information that isn't in the files.

If the files are missing, malformed, or the columns don't match what I described, tell
me exactly what's wrong instead of analyzing whatever you can.
