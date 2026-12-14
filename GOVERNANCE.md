# Governance

This document states intended policy, **not proof of live GitHub enforcement**.
Adding these files does not grant access, enable branch protection or authorize
publication. Verified settings are recorded separately below.

## Contribution and review

We share practical security guidance early so defenders can try it and tell
us what works. People contribute in good faith alongside their day jobs.
For an author, that means saying what you tested, what you expect to happen,
and what you still don't know. An untested lab can be shared as `draft`.

Every change to `main` goes through a **pull request (PR)**. Peer review is
welcome, not required. Once **Content checks** passes and review conversations
are resolved, anyone with merge permission, including the author, may merge
without waiting for a second person. If a change could affect data or access
and you're unsure it's safe, leave it out or ask for help before merging.

Readers can contribute after publication too: report a step that didn't work,
share a test result, or open a PR with a correction. The
[contribution walkthrough](CONTRIBUTING.md#the-contribution-process) explains how.

The dedicated contributor team has **Write**, not blanket Admin.
Administrative permissions should be limited to people who need to manage the
repository. Do not assign stewards without their consent. Two willing stewards
per module is a target, not a prerequisite imposed on an unstaffed module.
Quarterly access/freshness reviews and a three-working-day initial response are
proposals for team agreement, not service commitments.

---
## What is automated

| Part of the process | Automatic help | Human responsibility |
| --- | --- | --- |
| Content checks | The existing workflow checks structure and links when a pull request opens or receives new commits. | Fix failures and check accuracy, safe execution, evidence and reuse rights. |
| Reviewer requests | [CODEOWNERS](.github/CODEOWNERS) invites the contributor team to review a ready PR. | Anyone with relevant experience can offer feedback. A team member does not have to respond before merge. |
| Merge | GitHub requires the content check and resolution of review conversations. It does not merge automatically. | A contributor with merge permission checks the final changes, addresses feedback and merges. |

The CODEOWNERS rule covers the whole repository, including the CODEOWNERS file
itself, with `@microsoft/data-security-team-tech-time-contributors`. The team
can review changes across modules; CODEOWNERS does not grant access or make
the team's approval mandatory.

GitHub reads CODEOWNERS from the pull request's **base** branch, not from its
proposed changes. When the draft-labs PR was marked ready, GitHub requested
the contributor team named on `main`. A request is not an approval. See
[GitHub's CODEOWNERS documentation](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners).

---
## Admin activation checklist

Checked items are confirmed settings. A separate test PR verifies how the rules
behave; it does not validate any Purview lab.
These are maintainer tasks, not prerequisites for reading, running or reporting
a lab. Contributors do not need access to the publisher's internal records.

- [ ] Complete the original repository onboarding process.
- [ ] Before changing visibility, the publishing administrator checks the conditions attached to the approved legal review, completes any outstanding actions and records the outcome without posting private records.
- [ ] Determine whether additional review or approvals apply to privacy, machine learning, AI, or model content; complete any applicable requirements before publication.
- [x] Create or identify the real contributor team and verify its direct Write access.
- [ ] Verify member eligibility, least privilege, and consenting steward records.
- [x] Require PRs on `main` with zero required approvals. Keep review optional.
- [x] Dismiss any voluntary approval when new reviewable commits are pushed.
- [x] Require the successful **Content checks** job from GitHub Actions.
- [x] Require resolution of review conversations.
- [x] Block force pushes and branch deletion; leave the ruleset bypass list empty.
- [ ] Check whether GitHub Actions needs a maintainer to authorize a workflow run from a fork. Keep default workflow permissions read-only. This is separate from approving a PR.
- [x] Verify that the team named in CODEOWNERS on `main` is requested on a ready-for-review pull request.
- [ ] Exercise the configured controls with a disposable test PR and record whether a failing check or an unresolved conversation blocks merge.

---
## Live control record

Update this table only after verification. Record dates, results and portable
evidence summaries, not private admin/review URLs, personal contact lists,
tenant identifiers, screenshots or credentials.

| Control | Intended value | Verified live value | Verified on | Evidence summary |
| --- | --- | --- | --- | --- |
| Onboarding | Complete | Unverified | Not recorded | None |
| Contributor team | Dedicated team with Write | Verified: visible team with direct Write, not Admin | 2026-11-09 | GitHub API confirmed the team slug, closed visibility and repository Write grant |
| Main PR review | PR required; peer approval optional | `Protect main` active; zero required approvals | 2026-12-14 | The effective PR rule specifies `required_approving_review_count: 0` and does not require code-owner approval |
| Stale approval handling | Dismiss voluntary approvals on new changes | Configured | 2026-12-14 | Effective PR rule dismisses stale approvals on push; behavior not separately exercised |
| Required checks | Content checks | Configured | 2026-12-14 | `Content checks` from GitHub Actions is required on `main` |
| Conversations | Resolved before merge | Configured | 2026-12-14 | Effective PR rule requires review thread resolution |
| Force push / deletion | Blocked | Configured | 2026-12-14 | Effective rules on `main` block non-fast-forward updates and deletion |
| Bypass | No routine bypass | No bypass actors | 2026-12-14 | Active ruleset targets the default branch and has an empty bypass list |
| CODEOWNERS | Request the contributor team for repository-wide review | Verified on a ready-for-review PR | 2026-12-14 | No reviewer was requested on the draft; GitHub requested the contributor team when the PR was marked ready |
| Initial release review | Business and legal review | Business approved; legal review passed | 2026-12-14 | Release and repository records confirmed the outcomes for the initial Data Security release |
| Publication readiness | Verify Legal client guidance and any applicable additional reviews | Unverified | Not recorded | Checklist and applicability of additional reviews have not been verified here |

---
## Lifecycle and freshness

Lab lifecycle values are `draft`, `validated`, `needs-review`, and `retired`.
Draft means not established as working. Validated requires recorded authorized
execution, expected and observed results, and successful cleanup. Needs-review
flags changed behavior, stale prerequisites or uncertain evidence. Retired
content stays clearly labelled and points to a replacement when available.

Every lab keeps its own last-tested date, consenting stewards, tested environment,
licensing and least-privilege roles, evidence, limitations, cleanup results, and
reuse provenance. Unassigned and not tested are honest values. Markdown checks
never confer validated status. Revisit validation after product or prerequisite
changes; do not promise a freshness service level before the team agrees one.

---
## Who can validate a lab

The first live run of a lab does not have to come from the authoring team.
Microsoft employees, Microsoft MVPs and customers can each run a draft lab in
an authorized nonproduction environment and submit a
[lab test report](https://github.com/microsoft/data-security-team-tech-time/issues/new?template=lab-test-report.md).

A maintainer reviews each report. When it records expected and observed results
for every step and successful cleanup, the maintainer may change the lab to
`validated` in a pull request and record who ran it in **Last tested**, for
example `2027-01-15, Microsoft MVP run`, with a portable summary in
**Evidence**. Never record tenant identifiers, and name a tester or their
organization only with their consent. A report that shows a failure leads to a
fix or to `needs-review`.

A merge is not a test result. Neither optional peer review nor a passing
content check is evidence that a draft lab works in a live tenant.

---
## Rights, conduct and reporting

No source adaptation is authorized merely by adding this scaffold. Before reuse,
record exact source, applicable rights, disclosure authorization, retained
notices, and modifications in the lab. Keep the record portable and synthetic.
Do not copy internal legal files or remove notices. Licence choice does not
authorize disclosure of restricted material. See the [licensing notice](README.md#licensing)
for the code and content terms.

Use respectful, inclusive collaboration. Microsoft's public
[Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/)
provides conduct guidance. Report suspected Microsoft security vulnerabilities
through the [Microsoft Security Response Center](https://msrc.microsoft.com/),
not in a repository issue containing exploit details or secrets. These public
entry points are references, not a claim that new legal terms were approved.
