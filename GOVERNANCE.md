# Governance

This document states intended policy, **not proof of live GitHub enforcement**.
Adding these files does not grant access, enable branch protection or authorize
publication. Verified settings are recorded separately below.

## Contribution and review

Contribution is repository-wide. A **pull request (PR)** proposes changes for
review before they are merged into `main`, the shared version of the repository.
Every pull request needs approval from one qualified, authorized teammate
**other than its author**. Changes after approval require
re-review. Any authorized contributor, including the author, may merge after
required controls pass. Operational owners are not mandatory individual
reviewers. No routine bypass is intended.

The [contribution walkthrough](CONTRIBUTING.md#the-contribution-process) explains
branches, commits, review comments, approval and merging in practical terms.

The dedicated contributor team has **Write**, not blanket Admin.
Administrative permissions should be limited to people who need to manage the
repository. Do not assign stewards without their consent. Two willing stewards
per module is a target, not a prerequisite imposed on an unstaffed module.
Quarterly access/freshness reviews and a three-working-day initial response are
proposals for team agreement, not service commitments.

---
## What is automated

Automate the repetitive checks and review requests, not the peer's judgment.

| Part of the process | Automatic help | Human responsibility |
| --- | --- | --- |
| Content checks | The existing workflow checks structure and links when a pull request opens or receives new commits. | Fix failures and check accuracy, safe execution, evidence and reuse rights. |
| Reviewer requests | [CODEOWNERS](.github/CODEOWNERS) on `main` names the contributor team. GitHub normally requests that team when a pull request opens or a draft is marked ready for review. | Check that the request appears. One qualified authorized teammate other than the author reviews and approves. |
| Approval and merge | Neither is automated by this configuration. | Address feedback, obtain fresh approval after changes, and merge only after the required controls pass. |

The CODEOWNERS rule covers the whole repository, including the CODEOWNERS file
itself, with `@microsoft/data-security-team-tech-time-contributors`. It requests
the team, not approval from every member, and does not create module ownership
silos. The team's visibility and direct Write access were verified before adding
the rule.

GitHub reads CODEOWNERS from the pull request's **base** branch, not from its
proposed changes. When the draft-labs PR was marked ready, GitHub requested
the contributor team named on `main`. A request is not an approval. See
[GitHub's CODEOWNERS documentation](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners).

CODEOWNERS does not grant access or enforce an approval requirement by itself.
Required reviews, checks and stale-approval handling need separate administrator
configuration. Passing checks, bot reviews and a **Comment** review do not replace
a human's **Approve** review.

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
- [x] Require PRs on `main` with at least one different authorized peer approval.
- [x] Configure dismissal of stale approvals on new reviewable commits.
- [x] Require the successful **Content checks** job from GitHub Actions.
- [x] Require resolution of review conversations.
- [x] Block force pushes and branch deletion; leave the ruleset bypass list empty.
- [ ] Review fork-PR approval and Actions settings; use read-only default workflow permissions.
- [x] Verify that the team named in CODEOWNERS on `main` is requested on a ready-for-review pull request.
- [ ] Exercise the configured controls, including re-review after a new commit, with an authorized disposable test PR and record the results.

The CODEOWNERS file names the verified contributor team, not a placeholder.
If enabling required code-owner review, ensure its team membership
supports repository-wide peer review without unintentionally creating silos.
Branch controls do not assess reviewer qualifications; the team must do that.

---
## Live control record

Update this table only after verification. Record dates, results and portable
evidence summaries, not private admin/review URLs, personal contact lists,
tenant identifiers, screenshots or credentials.

| Control | Intended value | Verified live value | Verified on | Evidence summary |
| --- | --- | --- | --- | --- |
| Onboarding | Complete | Unverified | Not recorded | None |
| Contributor team | Dedicated team with Write | Verified: visible team with direct Write, not Admin | 2026-11-09 | GitHub API confirmed the team slug, closed visibility and repository Write grant |
| Main PR review | One different qualified peer | `Protect main` active; one approval required | 2026-12-14 | Effective rules on `main` require a PR; the lab PR reports review required |
| Stale approval handling | Dismiss and re-review | Configured | 2026-12-14 | Effective PR rule dismisses stale approvals on push; behavior not separately exercised |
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

Test reports validate lab behavior; they do not replace the peer approval that
every pull request needs.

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
