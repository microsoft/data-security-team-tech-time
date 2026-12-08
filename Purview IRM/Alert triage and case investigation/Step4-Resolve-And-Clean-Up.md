# Step 4 — Resolve the case and clean up

> **Duration:** 10 minutes | **Mode:** Hands-on
>
> **Goal:** Resolve the lab case with a justified classification, compare expected and observed results, remove temporary access and record honestly what persists.

---
## Table of Contents

- [4.1 Resolve the case](#41-resolve-the-case)
- [4.2 Record expected versus observed](#42-record-expected-versus-observed)
- [4.3 Clean up and record what persists](#43-clean-up-and-record-what-persists)
- [4.4 Record the outcome and next step](#44-record-the-outcome-and-next-step)
- [✅ What you took away](#-what-you-took-away)
- [References](#references)

---
## 4.1 Resolve the case

Complete [Step 3](Step3-Investigate-The-Case.md) first. Sign in as
`<irm-reviewer>` and follow the
[case guidance](https://learn.microsoft.com/en-us/purview/insider-risk-management-cases):

1. Open **Insider Risk Management** > **Cases** and select
   `TTT IRM triage - <your-handle>`.
2. Select **Resolve case** on the case action toolbar.
3. In **Resolve as**, choose **Benign**.
4. In **Action taken**, enter a synthetic justification, for example:
   `Lab exercise. Activity matched planned synthetic test activity for a
   dedicated test user. No policy violation. No notice or escalation.`
5. Select **Resolve**.

Learn defines the two classifications:

| Classification | Learn's definition | Use it when |
| --- | --- | --- |
| Benign | Policy match alerts evaluated as low risk, non-serious or a false positive. | The investigation explains the activity, as it does for planned test activity. |
| Confirmed policy violation | Policy match alerts evaluated as risky, serious or the result of malicious intent. | The evidence shows a real violation. In production, follow your organization's HR, legal and privacy process. |

> ⚠️ **Watch out** Learn states that if you choose to delete the case and its
> associated content immediately when resolving, all related content, alerts
> and insights are permanently removed. Do not select that option in this lab:
> you still need the case to verify its resolved state, and the deletion can't
> be undone.

**Expected:** the case status changes to **Closed**, and Learn states that the
resolution reasons are added to the case notes. Learn describes an alert that is
part of a closed and resolved case as **Resolved**.

---
## 4.2 Record expected versus observed

Complete this table in your private evidence location. Record what you actually
saw; leave a cell as `Not observed` rather than filling it from this guide.

| Check | Expected | Observed |
| --- | --- | --- |
| Reviewer access | Investigators membership let `<irm-reviewer>` triage the alert and create a case. | |
| Optional Analysts boundary | Learn states that creating a case needs Insider Risk Management or Investigators; record what `<irm-analyst>` saw. | |
| Anonymization | The alert and case showed the same pseudonym, not the test user's name. | |
| Alert evidence | Activity explorer showed only the planned synthetic activity, in the expected time range. | |
| Triage note | Five parts recorded: what happened, indicator, expected versus unexpected, decision, justification. | |
| Alert status after confirming | **Confirmed**. | |
| Case creation | `TTT IRM triage - <your-handle>` was created as **Active**, and its first case note held your triage comment. | |
| Content explorer | Populated after **Add content**, or recorded as not yet populated. | |
| Case note | Saved and not editable. | |
| Case resolution | Case **Closed** as **Benign**; alert shown as **Resolved**. | |
| Optional actions | No notice, escalation, team, flow or share was run, unless recorded with its test-only recipient. | |

> 🔍 **Prove it to yourself** Filter **Cases** by status to find the closed lab
> case, and filter **Alerts** by status to confirm that the lab alert no longer
> shows **Needs review**.

---
## 4.3 Clean up and record what persists

Clean up in this order and record each action, who performed it and when:

1. **Notice template.** If you created one in Step 3, open **Insider Risk
   Management** > **Notification templates**, select it, choose **Delete** and
   confirm, as described in the
   [notice guidance](https://learn.microsoft.com/en-us/purview/insider-risk-management-notices).
2. **Triage Agent.** If you enabled it, deactivate or remove it by following
   the
   [Triage Agent guidance](https://learn.microsoft.com/en-us/purview/copilot-in-purview-triage-irm-agent-get-started),
   and record SCU consumption from the Security Copilot usage monitoring that
   Learn references.
3. **Role-group membership.** Ask the role-group administrator to open
   **Settings** > **Roles and groups** > **Role groups** and remove
   `<irm-reviewer>` from **Insider Risk Management Investigators** and, if
   used, `<irm-analyst>` from **Insider Risk Management Analysts**. Learn states
   that role-group changes can take up to 30 minutes to apply; afterwards,
   confirm that the reviewer can no longer open the alerts queue.
4. **Accounts.** Remove the reviewer accounts or their licence assignments
   only if they were created for this lab and their owner approves.

Record what you **cannot** clean up in this lab:

| Item | What persists | Why |
| --- | --- | --- |
| Lab case and its artifacts | The closed case remains until automatic deletion. | Learn states that resolved cases and their artifacts are deleted automatically 120 days after resolution. |
| Alert and case notes | Every note you saved. | Learn states that notes can't be edited or deleted. |
| Alert history | The confirmed, now resolved, alert. | It is part of the resolved case. Learn states that alerts still in **Needs review** are deleted automatically 120 days after creation. |
| Audit records | Records of role changes and reviewer actions. | They follow the tenant's audit retention; this lab does not change it. |
| The test policy | Still active until you remove it. | Policy cleanup belongs to the prerequisite policy lab. |

> 💡 **Why** Insider risk history is designed to be durable. Resolving with a
> clear reason, rather than trying to make the tenant look untouched, is the
> honest cleanup. Never delete audit data, change retention or remove other
> people's cases to tidy a lab.

---
## 4.4 Record the outcome and next step

Update the private test record with the actual test date, the reviewer's
role-group membership and its removal time, expected and observed results,
waits and the cleanup outcome. If proposing a repository evidence update, use
a sanitized summary and keep untested claims explicit. The lab remains `draft`
until authorized execution and cleanup are recorded and the repository's review
requirements are met.

**Now return to the prerequisite lab.** Open
[Data leaks policy for a scoped test user](../../Purview%20IRM/Data%20leaks%20policy%20for%20a%20scoped%20test%20user/README.md)
and complete its cleanup, which removes the test policy. Until you do, the
policy can keep scoring the test user's activity and produce new alerts.

You have practiced **least-privilege review**, **structured triage**, a
**confirm-or-dismiss decision**, **case investigation** and **honest
resolution**. In production, alert volume, real users and HR or legal process
change the stakes; this one-alert exercise does not establish an operating
model for an insider risk program.

For further exercises, return to the [Purview IRM module](../README.md).
Reuse the [Lab Foundations checklist](../../Lab%20Foundations/README.md)
before starting another lab.

---
## ✅ What you took away

- [ ] I resolved the lab case as Benign with a written justification and did not choose immediate deletion.
- [ ] I can explain when Confirmed policy violation, or dismissal at triage, would be the right outcome.
- [ ] My expected-versus-observed record contains only results I actually saw.
- [ ] I removed temporary role-group membership and any notice template or agent I created.
- [ ] I recorded what persists, and I know the test policy is removed by the policy lab's cleanup.

---
## References

- [Manage Insider Risk Management cases](https://learn.microsoft.com/en-us/purview/insider-risk-management-cases).
- [Investigate Insider Risk Management alerts](https://learn.microsoft.com/en-us/purview/insider-risk-management-activities).
- [Assign permissions in Insider Risk Management](https://learn.microsoft.com/en-us/purview/insider-risk-management-permissions).
- [Create notice templates](https://learn.microsoft.com/en-us/purview/insider-risk-management-notices).
- [Get started with the Triage Agent in Insider Risk Management](https://learn.microsoft.com/en-us/purview/copilot-in-purview-triage-irm-agent-get-started).

➡️ **Continue:** Return to the [Alert triage and case investigation](README.md) landing page.
