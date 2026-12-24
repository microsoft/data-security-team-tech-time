# Repository authoring guidance

## Who reads this

A data security practitioner who knows what DLP, labeling and retention are for
but has little to practise on: perhaps one trial or test tenant, limited time,
and no colleague to ask. They decide in the first screen whether a lab is worth
an hour. Every page is written for that reader, not for a reviewer or an auditor.

## What good looks like

- The learner can finish a lab by reading only the numbered steps and the
  tables. Everything else is optional depth.
- Each page says something once. Shared safety rules live in Lab Foundations
  and are linked, not restated.
- Adding a sentence means removing one. If a page is over its budget in
  `.github/instructions/labs.instructions.md`, cut before you add.

## Writing rules for every Markdown file

- Lead with the action or the answer. Background follows, or is cut.
- One idea per sentence, about twenty words. No semicolon chains.
- State a documented fact plainly and link the source inline. Do not narrate
  the attribution ("Learn says", "Learn states", "Learn explains").
- Write "you" and imperative verbs. No first-person field anecdotes: only a
  human author adds those. Never invent one.
- US spelling throughout, to match the product UI and Microsoft Learn
  (license, labeling, authorized, catalog).
- No em or en dashes in prose. The dash in lab and step titles is fixed by the
  contract and is the only exception.
- Banned filler: "it is important to note", "keep in mind", "as mentioned",
  "in order to", "this matters", "robust", "seamless", "leverage".
- Reference text states what is true today. Change history belongs in the
  pull request, not on the page ("now", "no longer", "has been updated").

## Facts and honesty

- Do not invent product acronym expansions, URLs, tested results, stewards or
  consent. If you cannot verify a portal path against current public Microsoft
  Learn documentation, say so in the pull request description, not on the page.
- Every lab stays `draft` until an authorized live run and its cleanup are
  recorded. State that once per lab, in the lab card. Do not repeat it in
  steps, callouts or module indexes.
- Synthetic data only. Do not copy restricted source content. Do not link
  `Sources/` folders or create empty asset folders.

## Repository mechanics

- Preserve the thirteen module names and the Lab Foundations area. Modules
  without labs remain Planned / None. Templates are authoring examples, not labs.
- Follow the landing and step contracts in CONTRIBUTING.md and the example
  under `templates/Lab Authoring`.
- For every lab addition update the root catalogue, lab table and tree, the
  module table and suggested order, and the START-HERE phase row and map.
  Encode spaces and parentheses in relative links.
- Run `python tools/validate_content.py`. Passing checks is not product
  validation.
- Content checks fail when a lab page exceeds its word limit. Cut to get under
  it. Never raise a number in `tools/word_budget_baseline.json`. After
  shortening a page, run `python tools/validate_content.py --tighten-budgets`.
- Use a pull request for every change to `main`. No deployment workflows,
  credentials, elevated PR execution, placeholder CODEOWNERS or blanket Admin.

## Before you open a pull request

Report in the description: the word count of each changed lab page against
its budget, what you cut to make room for what you added, and anything you
could not verify.
