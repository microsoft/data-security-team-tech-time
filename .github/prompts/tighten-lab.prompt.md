---
description: Report where a lab is over budget and what to cut, then apply only approved cuts
---

Tighten the lab in the folder I name. Work in two passes and stop between them.

Pass 1 - report only, change nothing:

1. Count words for the landing page, each step file and the whole lab. Show
   them against the budgets in `.github/instructions/labs.instructions.md`.
2. List every sentence that repeats the landing page, Lab Foundations or an
   earlier step. Quote the first eight words and give the file and section.
3. List every callout over 40 words or that states a general principle.
4. List every "Learn says / states / explains / notes" and every restatement
   that the lab is draft or untested outside the lab card.
5. List every numbered item that holds more than one action.
6. Propose the cuts that bring each page under budget. For each cut, state
   what fact, if any, the learner would lose. Never propose cutting a license
   or role requirement, a preview or GA qualifier, a wait time, a scope limit
   or a cleanup action.

Wait for my reply. I will answer with the numbers of the cuts to apply.

Pass 2 - apply only what I approved:

1. Make the approved cuts and nothing else. Do not reword sentences I did not
   approve. Do not add new sentences.
2. Run `python tools/validate_content.py --tighten-budgets` so the shorter
   pages cannot grow back, then `python tools/validate_content.py`. Fix only
   structural failures.
3. Report the new word counts and a one-line before and after for each cut.
