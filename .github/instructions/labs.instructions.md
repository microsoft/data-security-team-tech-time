---
applyTo: "**/*.md"
---

# Lab pages

These rules govern lab landing pages and step files inside a module folder.
Root documents and templates follow `.github/copilot-instructions.md` only.

## Budgets

| Page | Budget |
| --- | --- |
| Lab landing page (README.md) | 700 words |
| Each step file | 600 words |
| Whole lab | 3,000 words |
| Callouts per step file | 3, each 40 words or fewer |
| Words per numbered action | 30, plus one table or code block if needed |

A lab that needs more is two labs. Split it and link them.

Content checks enforce the landing-page and step-file budgets. A page that
was already longer keeps its recorded size in `tools/word_budget_baseline.json`
and may not grow past it. The other budgets are yours to keep.

## Landing page

- The goal line names the one thing the learner will see working at the end.
- Put time, level, license and the hardest prerequisite in the first screen.
  A reader who cannot meet the prerequisite should find out before scrolling.
- The lab card records status. Use the shortest true value in each row
  ("Not tested", "Unassigned"). No explanatory clauses in the card.
- Prerequisites: one row per thing the learner must have. The "Why" cell is
  one sentence about this lab, not a general safety principle.
- Link Lab Foundations once for shared safety rules. Do not restate them.
- Provenance is one short paragraph: source, permission date, what changed.

## Step files

- Each numbered item is one action the learner performs in one place. Start
  with the verb. Put the portal path in bold exactly as it appears.
- Put values the learner types in a table or a `text` fence so they can copy
  them.
- After the actions, give one expected result the learner can see, and what
  to check if they do not see it.
- A `Why` callout earns its place only if it explains a choice specific to
  this lab that the learner would otherwise get wrong. Delete any that
  restate a general principle.
- A `Watch out` callout names one concrete mistake and its consequence.
- Say "record" only where the learner needs the value later in this lab or in
  cleanup. Name where it is used.
- Cleanup lists what to remove, in order, and how to confirm it is gone.
  It does not re-argue why cleanup matters.

## What to cut first when over budget

1. Sentences that repeat the landing page, Lab Foundations or an earlier step.
2. Attribution narration and hedges about untested status.
3. Optional paths. Move them to a short "Going further" list of links.
4. Background the linked Microsoft Learn page already covers.

Never cut: a license or role requirement, a preview or GA qualifier, a wait
time, a scope limit ("test user only"), or a cleanup action.
