# Step 4 — Keep or remove the lab policy

> **Duration:** 10 minutes | **Mode:** Hands-on
>
> **Goal:** Either keep the policy deliberately for the triage lab, or delete it, restore the recorded settings and remove temporary access, while recording what history remains.

---
## Table of Contents

- [4.1 Choose keep or remove](#41-choose-keep-or-remove)
- [4.2 Keep the policy for the triage lab](#42-keep-the-policy-for-the-triage-lab)
- [4.3 Delete the lab policy](#43-delete-the-lab-policy)
- [4.4 Restore the recorded settings](#44-restore-the-recorded-settings)
- [4.5 Remove access, files and test messages](#45-remove-access-files-and-test-messages)
- [4.6 Record residual data and the next step](#46-record-residual-data-and-the-next-step)
- [✅ What you took away](#-what-you-took-away)
- [References](#references)

---
## 4.1 Choose keep or remove

Use the evidence record and settings baseline from
[Step 3](Step3-Verify-and-Test-Signal.md) and Step 1. Decide with the IRM
owner, and record the decision and its reason.

| Choice | Choose it when | Follow |
| --- | --- | --- |
| **Keep** | You plan to continue to the triage lab soon, and Step 3 produced an alert or the observation window is still open | [4.2](#42-keep-the-policy-for-the-triage-lab), then 4.5 for anything you no longer need |
| **Remove** | You aren't continuing, the window ended without an alert you need, or the owner wants the tenant restored now | [4.3](#43-delete-the-lab-policy), [4.4](#44-restore-the-recorded-settings) and [4.5](#45-remove-access-files-and-test-messages) |

Perform the remove path even if the test failed. A failed test still changed
settings and created a policy.

---
## 4.2 Keep the policy for the triage lab

Keeping the policy is a deliberate state, not a skipped cleanup.

1. Leave `TTT IRM data leaks - <your-handle>` unchanged. Its scope stays
   limited to `<test-user-1>`, who remains monitored while it exists.
2. Keep the IRM Analysts assignment the triage lab needs. If its expiry is too
   short, ask the owner to approve a new end date rather than removing expiry.
3. Leave the settings baseline in place, and record who will restore it and
   when. The policy depends on the indicators you enabled.
4. Add a dated note to your private record: "Policy retained for triage; finish
   Step 4.3–4.5 after the triage lab."

> ⚠️ **Watch out** A retained policy keeps evaluating the test user's
> activity. Don't add more users, widen the scope or change thresholds to give
> the triage lab more material.

---
## 4.3 Delete the lab policy

As the IRM Admins account, open **Insider Risk Management** > **Policies**,
select `TTT IRM data leaks - <your-handle>` and choose **Delete**. Learn offers
two options:

| Option | Effect described by Learn | When to use it here |
| --- | --- | --- |
| **Delete only the policy** | Removes the policy without the alert and user cleanup of the second option | When the owner wants this run's alerts kept as evidence |
| **Delete the policy and all associated alerts and users** | Also deletes the policy's alerts unless they are associated with a case, and removes users from the **Users** page for this policy only | The usual choice for a test policy; Learn gives starting fresh after testing as an example |

Learn states that **cases are never deleted** by either option, that deletion
can't be undone, and that it can take up to 72 hours to complete. If you
escalated a test alert to a case in another lab, close that case through its
own process.

Delete only the policy you created. Confirm afterwards that it no longer
appears in **Policies**, and record the time you checked.

---
## 4.4 Restore the recorded settings

Open **Settings** > **Insider Risk Management** and compare each row with the
**Before** column from
[Step 1.4](Step1-Prepare-Roles-and-Settings.md#14-record-the-settings-baseline).

1. **Policy indicators:** if you turned on the email indicator, ask the IRM
   owner whether any other policy now uses it. Turn it off only if the owner
   confirms that no other policy depends on it.
2. **Admin notifications:** restore the first-alert option and recipients if
   you changed them.
3. **Privacy, policy timeframes, intelligent detections and analytics:**
   confirm they still match the baseline. This lab shouldn't have changed them.
4. Fill in the **After cleanup** column with what you actually observe.

> ⚠️ **Watch out** Indicators are shared by every IRM policy. Restoring the
> baseline blindly could break a policy that someone created during your
> observation window. Check with the owner first, and record any value you
> intentionally leave changed.

---
## 4.5 Remove access, files and test messages

| Item | Cleanup and verification |
| --- | --- |
| IRM Admins and IRM Analysts assignments | Have the role administrator remove the lab assignments, or confirm that their approved expiry removed them. Keep at least one existing IRM or IRM Admins member. Preserve other people's access. |
| Synthetic attachment | Delete the local `contoso-irm-lab-test.txt` copy. |
| Test message | Delete it from the test user's **Sent Items** and from the external mailbox if you own that mailbox. Copies held elsewhere are outside your control; record them. |
| Admin notification emails | Delete lab notifications from recipients' mailboxes if the owner asks. |
| Evidence | Keep only the approved private record and any sanitized summary required for review. Don't commit raw exports, identifiers or screenshots. |
| Test user, mailboxes and licences | Remove them only if they were created for this lab and their owner approves. Don't delete accounts merely to make the inventory look empty. |

---
## 4.6 Record residual data and the next step

Deleting the policy doesn't erase everything this lab produced:

- Audit records for the test user's actions remain, subject to the tenant's
  audit retention.
- Cases are never deleted with a policy. Alerts linked to a case remain, and
  the **Delete only the policy** option doesn't include the alert cleanup.
- Delivered copies of the test message can remain in mailboxes you don't
  control.

Record this residual data instead of promising complete erasure. Update the
private record with the actual dates, expected and observed results, waits,
alert outcome and cleanup state. The lab remains `draft` until authorized
execution and cleanup are recorded and the repository's review requirements
are met.

You have practiced the core IRM loop: **baseline**, **scoped policy**,
**trigger**, **readiness gates** and **honest evidence**. One test user and one
benign message don't establish how a policy behaves across an organization.

If your policy produced a test alert, continue to
[Alert triage and case investigation](../../Purview%20IRM/Alert%20triage%20and%20case%20investigation/README.md),
which needs an existing test alert like the one this policy may have produced.
To strengthen the DLP trigger route, see
[Cloud DLP policy tips across Microsoft 365](../../Purview%20DLP/Cloud%20DLP%20policy%20tips%20across%20Microsoft%20365/README.md).
Reuse the [Lab Foundations checklist](../../Lab%20Foundations/README.md)
before your next exercise, or return to the [Purview IRM module](../README.md).

---
## ✅ What you took away

- [ ] I chose keep or remove deliberately and recorded the reason.
- [ ] If I removed the policy, I recorded the delete option and verified it disappeared.
- [ ] My **After cleanup** column matches the baseline, or records each intentional difference.
- [ ] Temporary access is removed or expires as approved, and other people's access is unchanged.
- [ ] I recorded residual audit, alert, case and mail data instead of claiming full erasure.

---
## References

- [Delete a policy and its alerts and users](https://learn.microsoft.com/en-us/purview/insider-risk-management-policies).
- [Policy indicators](https://learn.microsoft.com/en-us/purview/insider-risk-management-settings-policy-indicators).
- [Purview role groups and expiring assignments](https://learn.microsoft.com/en-us/purview/purview-permissions).
- [Insider Risk Management permissions and role groups](https://learn.microsoft.com/en-us/purview/insider-risk-management-permissions).
- [Search the audit log](https://learn.microsoft.com/en-us/purview/audit-search).

➡️ **Continue:** Return to the [Data leaks policy for a scoped test user](README.md) landing page.
