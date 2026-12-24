# Contributing

Build understandable, reproducible learning for a smart learner new to the topic.
Explain why an action matters and what evidence shows it worked. Contributions
are welcome across modules. See [how we work in good faith](GOVERNANCE.md#contribution-and-review).

## The contribution process

A **pull request (PR)** shows what you propose changing in `main`, the shared
version of the repository, and gives others a place to offer feedback. Opening a pull
request does **not** merge it or publish the repository.

1. **Create a branch from the latest `main`.** If you don't have write access,
   select **Fork** on GitHub and create the branch in your fork. A branch keeps
   your edits separate from the shared version. For an existing pull request,
   keep using its branch.
2. **Edit, commit and push.** A commit is a saved snapshot of your changes; pushing
   uploads it to GitHub. If editing on the GitHub website, save to your working
   branch rather than directly to `main`.
3. **Check the changes.** Run the [local content checks](#local-content-checks)
   and complete the [author checklist](#before-merging). A real lab
   also needs authorized hands-on testing before it can be called validated.
   That run can come from the author or from a
   [lab test report](https://github.com/microsoft/data-security-team-tech-time/issues/new?template=lab-test-report.md); see
   [who can validate a lab](GOVERNANCE.md#who-can-validate-a-lab).
4. **Open the pull request.** On GitHub, choose **Compare & pull request**, with
   base set to this repository's `main` and compare set to your working branch
   (choose **compare across forks** if needed). Fill in the description
   template. Use a draft while work is incomplete, then mark it **Ready for review**.
5. **Invite feedback where it helps.** GitHub uses [CODEOWNERS](.github/CODEOWNERS)
   to notify the contributor team. If you want another perspective, name the
   step or decision you'd like someone to look at. A response is optional.
6. **Address feedback on the same branch.** Push corrections to the PR and
   resolve review conversations after addressing them.
7. **Merge when ready.** Once **Content checks** passes and review conversations
   are resolved, anyone with merge permission can merge, including the author.
   No independent approval is required. If you contributed from a fork and
   can't merge, leave the ready PR for a maintainer.
   Merging brings the changes into `main`; it does not change repository visibility.

**For reviewers:** Open **Files changed**, read the changes and use the `+` beside
a line to leave a specific comment. Choose **Review changes**, then **Approve**
when ready or **Request changes** when corrections are needed, and **Submit review**.
Choose **Comment** if you just want to share a suggestion.

See [what is automated](GOVERNANCE.md#what-is-automated) for what GitHub handles
and what still needs human judgment. Branch protections must be configured and
verified separately; these instructions do not turn them on.

---
## Add a lab

Use the [authoring example](templates/Lab%20Authoring/README.md) as a structural
starting point, not a finished product lab. Copy its landing page and three step
files to `Module/Lab Name/` and replace the example text, timings and links.
Add or remove sequential steps as needed. The example is deliberately synthetic
and does not establish product behavior.

```text
Module/
`-- Lab Name/
    |-- README.md
    |-- Step1-Topic.md
    |-- Step2-Topic.md
    |-- screenshots/       (only when referenced images exist)
    `-- sample-data/       (or template-repo, only when assets exist)
```

Use Windows-safe names without trailing spaces or dots. Keep private source
working material out of the repository. `Sources/` is git-ignored at every
depth, must never be linked from published pages, and **ignoring is not a
security boundary**: tracked files, forced adds and history can still expose it.
Do not put sensitive material there in the first place.

Update the root catalogue's status, root lab table of contents and actual lab
child node in the directory tree, module lab table and suggested order, and
[START-HERE](START-HERE.md) phase row and Mermaid edge in the same PR.
Use reciprocal prerequisite/next-step links. Solid edges represent tested,
required prerequisites; dotted edges represent recommendations. Labs without
incoming lab dependencies need the standalone class and an entry edge.
End-to-end use cases link to module labs rather than duplicating them.

In the START-HERE map, use a simple node ID, a quoted label, and
`click node_id "Module/Lab%20Name/README.md"` to bind the node to its encoded
landing path. Use one `source --> target` or `source -.-> target` edge per line.
For a standalone lab, use `entry -.-> node_id` and
`class node_id standalone`. These simple forms let the checker verify navigation;
reviewers still verify dependency meaning.

---
## Landing page contract

Keep this order:

1. `# Product — Lab Name`, then `> **Goal of this lab:**` with a one-sentence goal.
2. `## By the end you will have…` with concrete outcomes.
3. `## The big picture` with an aligned ASCII diagram in a `text` fence, not Mermaid.
4. `## Lab steps` with `# | File | What you do | Hands-on? | Duration` and a total.
5. `## Prerequisites` with `You need… | Why`.
6. `## How to use this guide`, explaining the callouts.
7. `## Key references`, using current canonical Microsoft Learn sources.

Place lifecycle and level metadata near the goal; evidence and limitations near
outcomes; timing near the steps; tested prerequisites near the prerequisite table;
provenance near references. Do not insert extra level-two sections that disrupt
the order. Levels are Beginner, Intermediate, or Advanced.

The template's **Lab detail / This lab** table is an information card for readers,
not a setup task. The author fills it in before opening a PR and updates it
after testing or changes. Keep `draft`, `Not tested` and `Unassigned` where
appropriate rather than implying evidence or a maintainer's consent.

The last two nonblank lines must be a separator and the ready link:

```text
---
> **Ready?** Start with [Step 1 — title](Step1-Topic.md) →
```

Put a separator before every level-two landing section except the first.

---
## Step contract

Each `StepN-Topic.md` starts with `# Step N — verb phrase`, a duration, Hands-on
or Concepts mode and a goal blockquote. Put `---` before `## Table of Contents`,
then link every other level-two heading, including the checklist and References.
Put `---` before every following level-two heading. Use numbered content sections
such as `## 1.1 Prepare the fixture`.

End with a `## ✅ What you built` checklist for hands-on steps,
`## ✅ What you learned` for concepts, or `## ✅ What you took away` for closeout.
Use unchecked `- [ ]` entries followed by `## References`. The final line is
`➡️ **Continue:** [Step N — title](StepN-Topic.md)` or, on the last step,
`➡️ **Continue:** Return to the [Lab Name](README.md) landing page.`

Use sentence-case headings (the required Table of Contents and References labels
are fixed exceptions). Use exact callout labels `💡 **Why**`,
`⚠️ **Watch out**`, and `🔍 **Prove it to yourself**`. Tag fences with their
language, such as `text`, `powershell`, `kusto` or `json`. Avoid redundant diagrams.

Encode spaces and parentheses in every relative link destination as `%20`,
`%28` and `%29`. Use `/` in Markdown URLs, not Windows separators.
GitHub heading anchors lowercase letters, retain letters/numbers/underscores/
hyphens, remove punctuation/emoji and replace each space with a hyphen.
Thus `✅ What you built` becomes `#-what-you-built`, and `Step 1 — Plan`
becomes `#step-1--plan`. Repeated headings receive `-1`, `-2` suffixes.

---
## Safety and evidence

Require current licensing, least-privilege roles, an authorized isolated
nonproduction environment, and explicit costs. Separate preparation time, active
step minutes, and propagation/processing waits. Landing totals must equal steps.
Use simulation or audit-first modes where supported and verified; do not invent
a safe mode. Include actual expected results, verification evidence, rollback,
cleanup and charge avoidance. Record limitations and what was not tested.

Use only synthetic identities and documentation fixtures: `corp.contoso.com`,
`<tenant>.onmicrosoft.com`, `<your-handle>`, `<workspaceId>`, `<DC_PRIVATE_IP>`.
If needed, use RFC5737 documentation IPs and RFC6996 private ASNs. Never include
real tenant IDs, customer names, hostnames, secrets or internal screenshots.
Future analytic-rule samples must be disabled by default. Future Sentinel
Repositories deployment assets should use Bicep/ARM, not raw YAML; none are
needed for this scaffold.

Record lifecycle, last-tested date, consenting stewards, tested prerequisites,
portable synthetic evidence, limitations, cleanup results and provenance in each
lab. Blank/unassigned is better than invented consent. Rights records must name
the exact source, retained notices, changes and authorization before reuse.
See the [repository licensing notice](README.md#licensing) for the terms
applying to code and content. Licensing does not replace rights and disclosure
review or the pre-publication checks.

Open references in a signed-out browser and confirm the page and section are
available outside your organization. Use public product documentation for
feature claims. If there is no public source, describe what the reader can do
instead of linking to an intranet, private file or tenant-specific portal.
Link to the public product sign-in page only when the exercise needs it, and
state which test account, licence and role the reader needs.
External URL reachability is a separate manual review, not mandatory CI.

---
## Local content checks

From the repository root with Python 3.11 or newer, run:

```powershell
python tools/validate_content.py
```

This runs standard-library regression tests and validates the current tree.
No packages are needed. CI runs the same command using `python3`; the job to
require is **Content checks**. CI has read-only permissions, no deployment
secrets and no persistent checkout credentials. An administrator must
enable/verify Actions and the required check separately.

Checks cover local inline and reference-style Markdown links/images, heading
anchors, link encoding, Windows-safe paths, forbidden Sources links, tagged
fences, sequential step files, landing/step headings and navigation, duration
agreement, and actual lab presence in navigation surfaces. It is a deliberately
small Markdown subset checker, not a full CommonMark renderer. Raw HTML links
are rejected; use Markdown links instead. Fenced code and inline code examples
are not link-checked. Symlinks are rejected. Navigation checks verify inclusion,
not instructional quality or dependency truth.

Checks also hold lab pages to a word budget: 700 words for a landing page and
600 for a step file. Pages that were longer when the budget was introduced
keep their recorded size in `tools/word_budget_baseline.json` and may not
grow past it. If a check reports a page over its limit, cut before you add.
After shortening a page, run `python tools/validate_content.py --tighten-budgets`
to lower its recorded size. That command never raises a limit or adds a page;
do not edit the baseline by hand to make room.

Use ATX headings (`#`, `##`, and so on), single-line link/reference destinations,
plain link labels (no nested linked images), and pipe tables as in the example.
Reference links can use full, collapsed or defined shortcut forms. The root tree
lists all checked files and directories, excluding `.git`, Python caches and
`Sources/`; update it when adding supporting files as well as labs.

Checks do **not** establish licensing correctness, supported behavior, reviewer
qualification, safe cloud operation, absence of secrets, source rights, complete
accessibility, or external link reachability. Review these manually; never mark
a lab validated solely because checks pass.

---
## Before merging

Check the entire diff, including images and assets, for sensitive data and
unapproved reuse. Run the checks on the final changes. For an untested lab,
keep `draft` and state what still needs testing. Claim `validated` only with
a recorded authorized run and successful cleanup. Address any safety concern
before merging; optional review does not waive rights or disclosure requirements.
