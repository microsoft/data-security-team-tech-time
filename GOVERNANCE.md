# Governance

This document states intended policy, **not proof of live GitHub enforcement**.
The scaffold does not configure access, protection, teams, or publication.

## Contribution and review

Contribution is repository-wide. Every PR needs approval from one qualified,
authorized teammate **other than its author**. Changes after approval require
re-review. Any authorized contributor, including the author, may merge after
required controls pass. Operational owners are not mandatory individual
reviewers. No routine bypass is intended.

A dedicated contributor team should have **Write**, not blanket Admin.
Administrative permissions should be limited to people who need to manage the
repository. Do not assign stewards without their consent. Two willing stewards
per module is a target, not a prerequisite imposed on an unstaffed module.
Quarterly access/freshness reviews and a three-working-day initial response are
proposals for team agreement, not service commitments.

## Admin activation checklist

An authorized administrator should complete and verify these items later:

- [ ] Complete the original repository onboarding process.
- [ ] Confirm publication approval separately from licence selection; proposed MIT terms remain pending.
- [ ] Create or identify the real contributor team and grant appropriate Write access.
- [ ] Verify member eligibility, least privilege, and consenting steward records.
- [ ] Require PRs on `main` with at least one different authorized peer approval.
- [ ] Dismiss stale approvals when new changes are pushed; verify re-review behavior.
- [ ] Require the successful **Content checks** job from the content-checks workflow.
- [ ] Require resolution of review conversations.
- [ ] Block force pushes and branch deletion; prevent routine bypass, including administrative bypass where supported.
- [ ] Review fork-PR approval and Actions settings; use read-only default workflow permissions.
- [ ] If team-based CODEOWNERS is desired, first verify the actual team slug, visibility and Write access; then add a valid team entry and verify review requests on a test PR.
- [ ] Verify the controls with an authorized disposable test PR before recording them as active.

There is no placeholder CODEOWNERS file: an invented team would create false
confidence. If enabling required code-owner review, ensure its team membership
supports repository-wide peer review without unintentionally creating silos.
Branch controls do not assess reviewer qualifications; the team must do that.

## Live control record

Update this table only after verification. Record dates, results and portable
evidence summaries, not private admin/review URLs, personal contact lists,
tenant identifiers, screenshots or credentials.

| Control | Intended value | Verified live value | Verified on | Evidence summary |
| --- | --- | --- | --- | --- |
| Onboarding | Complete | Unverified | Not recorded | None |
| Contributor team | Dedicated team with Write | Unverified | Not recorded | None |
| Main PR review | One different qualified peer | Unverified | Not recorded | None |
| Stale approval handling | Dismiss and re-review | Unverified | Not recorded | None |
| Required checks | Content checks | Unverified | Not recorded | None |
| Conversations | Resolved before merge | Unverified | Not recorded | None |
| Force push / deletion | Blocked | Unverified | Not recorded | None |
| Bypass | No routine bypass | Unverified | Not recorded | None |
| CODEOWNERS | Real authorized team, if activated | Not configured by scaffold | Not recorded | No file supplied |
| Publication / licence | Separate explicit approvals | Pending | Not recorded | None |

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

## Rights, conduct and reporting

No source adaptation is authorized merely by adding this scaffold. Before reuse,
record exact source, applicable rights, disclosure authorization, retained
notices, and modifications in the lab. Keep the record portable and synthetic.
Do not copy internal legal files or remove notices. Licence choice does not
authorize disclosure of restricted material.

Use respectful, inclusive collaboration. Microsoft's public
[Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/)
provides conduct guidance. Report suspected Microsoft security vulnerabilities
through the [Microsoft Security Response Center](https://msrc.microsoft.com/),
not in a repository issue containing exploit details or secrets. These public
entry points are references, not a claim that new legal terms were approved.
