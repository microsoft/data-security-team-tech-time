# Step 3 — Enforce the policy and collect evidence

> **Duration:** 20 minutes | **Mode:** Hands-on
>
> **Goal:** Turn the policy on only after simulation passes, test positive and control content in each location, and correlate what users saw with DLP alerts, Activity explorer and audit records.

---
## Table of Contents

- [3.1 Decide whether to enforce](#31-decide-whether-to-enforce)
- [3.2 Turn the policy on](#32-turn-the-policy-on)
- [3.3 Test each location](#33-test-each-location)
- [3.4 Review alerts, activity and audit](#34-review-alerts-activity-and-audit)
- [3.5 Record expected versus observed](#35-record-expected-versus-observed)
- [3.6 Diagnose unexpected results](#36-diagnose-unexpected-results)
- [✅ What you built](#-what-you-built)
- [References](#references)

---
## 3.1 Decide whether to enforce

Use the simulation record from [Step 2](Step2-Create-and-Simulate-Policy.md).
Continue only if all of these are true:

- The positive items matched in each location you are testing.
- The control items did not match.
- No user or site outside the lab scope appeared in the simulation.
- You know who will turn the policy off if something unexpected happens.

If any check fails, keep the policy in simulation and use
[3.6](#36-diagnose-unexpected-results) first.

---
## 3.2 Turn the policy on

1. In **Data loss prevention > Policies**, edit **TTT Cloud DLP - lab01**.
2. On **Policy mode**, select **Turn it on right away**. Keep the same
   locations, scopes, condition, action, notifications and overrides.
3. Submit the change and note the time.
4. Wait before testing. Learn says policies generally take effect about an
   hour after being turned on, and Teams changes need about an hour to sync.

> ⚠️ **Watch out** This is a real enforcement change for the two test users
> and the test site. If it affects anything unexpected, turn off **this lab
> policy** and follow [Step 4](Step4-Rollback-and-Cleanup.md). Do not turn
> off other policies.

---
## 3.3 Test each location

Use new names ending in `-enf` so each result belongs to one policy state.
Sign in as `<test-user-1>` in one private browser window and as
`<test-user-2>` in another.

**Email (Outlook on the web, Outlook for Microsoft 365 or new Outlook)**

1. **E1:** Compose a message to `<test-user-2>` with the positive snippet and
   the subject `TTT enf positive 1`. Look for the policy tip above the
   recipients. Send it without choosing to override.
2. **E2:** Compose a second positive message, `TTT enf positive 2`. In the
   policy tip, choose **Show details > Override**, enter the justification
   `TTT lab test, synthetic data`, confirm, and send.
3. **E3:** Send the control snippet with the subject `TTT enf control`.
4. As `<test-user-2>`, check which of the three messages arrived.

**SharePoint (the test site)**

1. **S1:** Upload `ttt-positive-enf.docx` and `ttt-control-enf.docx` to the
   test site library. Files are evaluated after upload, so allow time before
   checking.
2. As `<test-user-1>`, select the positive file and open its details pane.
   Look for the policy tip.
3. Share the positive file with `<test-user-2>` using a link for specific
   people. As `<test-user-2>`, try to open it, then open the control file.

**OneDrive**

1. **O1:** Upload `ttt-positive-enf.docx` and `ttt-control-enf.docx` to
   `<test-user-1>`'s OneDrive and share each with `<test-user-2>`.
2. As `<test-user-2>`, try to open each file from **Shared with you** or the
   sharing link.

**Teams**

1. **T1:** In the 1:1 chat, send the positive snippet. As the sender, look
   for the blocked message and the **What can I do?** link. Open it and
   record which options appear, such as override or report. Don't override
   this message.
2. **T2:** Send the control snippet.
3. As `<test-user-2>`, check what is shown for each message.
4. Optional: if you have a test team where both users are members, repeat
   T1 in a channel.

> 💡 **Why** Each positive test has a control sent the same way, by the same
> user, at the same time. If the control is also blocked, the problem is not
> your rule's SIT match, and you've learned that before trusting the result.

**Optional external test**

Only if you control a second authorized test tenant, send one positive
message to a mailbox in that tenant. With **Block everyone**, expect it not
to be delivered. Never send test content to a real external person or
organization. This test is not part of the timed exercise.

---
## 3.4 Review alerts, activity and audit

These sources are delayed. Alerts can take up to three hours to appear after
alert settings are configured. Activity explorer and audit data for core
services typically arrive after 60–90 minutes. Record the time you checked.

1. **DLP alerts.** As the reviewer, open **Data loss prevention > Alerts**
   and filter to the lab policy. Expect High severity alerts for the
   positive tests and none for the controls. SharePoint and OneDrive send one
   alert per file per rule. Microsoft recommends the Microsoft Defender
   portal for deeper alert investigation; this lab only needs the alert list.
2. **Activity explorer.** Open **Data loss prevention > Activity explorer**.
   Filter to the lab policy and look for **DLP rule matched** activities.
   Use the **Policy mode** filter to separate the simulation events
   (**TestWithNotifyUser**) from enforcement events (**enforce**).
3. **Audit.** Open the **Audit** solution and search the test window for
   `<test-user-1>`, with the operation `DlpRuleMatch`. The audit schema
   documents this operation for Exchange and for SharePoint and OneDrive.
   Exchange records include override information. SharePoint and OneDrive
   overrides and false-positive reports are recorded separately as `DLPInfo`.

The audit schema does not list Teams for `DlpRuleMatch`. Use the alert and
Activity explorer for Teams evidence, and record whether an audit record
appeared.

> 🔍 **Prove it to yourself** Line up each positive test with one alert, one
> Activity explorer event and, for email and files, one audit record. The
> E2 audit record should contain your override justification. Matching times
> and item names are stronger evidence than a count of alerts.

---
## 3.5 Record expected versus observed

Copy this table into your approved private evidence record. Replace
**Not run** only after testing; keep failures and delays.

| Check | Expected | Observed |
| --- | --- | --- |
| Baseline from Step 1 | All items delivered or opened; no tip from the lab policy | Not run |
| Simulation from Step 2 | Positives matched and nothing blocked; controls unmatched | Not run |
| E1 Outlook positive, no override | Policy tip while composing; not received by `<test-user-2>` | Not run |
| E2 Outlook positive, override | Policy tip with override; received after justification | Not run |
| E3 Outlook control | No tip; received | Not run |
| S1 SharePoint positive | Policy tip on the file; `<test-user-2>` blocked, even with a sharing link | Not run |
| S1 SharePoint control | No tip; opens for `<test-user-2>` | Not run |
| O1 OneDrive positive | Policy tip on the file; `<test-user-2>` blocked | Not run |
| O1 OneDrive control | No tip; opens for `<test-user-2>` | Not run |
| T1 Teams positive | Sender sees a blocked message and **What can I do?**; recipient sees a blocked notice | Not run |
| T2 Teams control | Delivered | Not run |
| User notification emails | `<test-user-1>` receives them for email and file matches; none for Teams | Not run |
| DLP alerts | High severity alerts for positive tests only | Not run |
| Activity explorer | **DLP rule matched** events with policy mode **enforce** at the test times | Not run |
| Audit search | `DlpRuleMatch` for email and file tests; E2 includes the justification | Not run |
| Optional external test | Not delivered | Not run |

Also record the clients and browsers used, policy state-change times, test
times, the waits before each check and any existing policy that also
matched. Keep real identifiers and raw records private. A repository summary
should use placeholders and state exactly which assertions passed or failed.

---
## 3.6 Diagnose unexpected results

| Symptom | Check before retrying |
| --- | --- |
| No policy tip in Outlook | The client supports policy tips; the sender is a member of the lab group; the policy is on and about an hour has passed. Policy tips configured in the Exchange admin center stop Purview tips appearing until they are turned off there; ask the Exchange owner rather than changing it yourself. |
| Positive email delivered without override | Sender membership and group type, policy state, and whether another rule with a higher priority matched first |
| SharePoint or OneDrive file not flagged | The file is in the scoped site or the scoped user's OneDrive, enough time has passed for evaluation, and you are using the web client; sync clients don't show policy tips |
| `<test-user-2>` can still open the positive file | `<test-user-2>` is not the owner, last modifier or site admin; the file was evaluated after the policy was on |
| Teams message not blocked | Teams DLP licence and the **Microsoft Communications DLP** service plan, group scope, and about an hour of sync time |
| A control is blocked or tipped | Read the matched policy and rule in the alert or activity; another policy may match, or the control may contain matching content. Don't edit shared SITs or other policies. |
| Positive snippet not matched, but the file was | The snippet lacks supporting evidence for the confidence level; return it to the SIT owner for a verified snippet |
| No alert | The rule's incident report settings, the reviewer's role, the policy filter and the up-to-three-hour delay |
| No activity or audit record | Time range, filters and reviewer role; wait for ingestion before assuming failure |

Keep the lab marked `draft` if the intended sequence cannot be demonstrated.
Do not record an unrelated historical event as evidence for your current
test.

---
## ✅ What you built

- [ ] I enforced the policy only after the simulation gate passed.
- [ ] I tested positive and control content in email, SharePoint, OneDrive and Teams.
- [ ] I recorded the Outlook override with a business justification.
- [ ] I correlated alerts, Activity explorer events and audit records with my tests.
- [ ] My evidence records actual results, delays and failures without claiming untested behavior.

---
## References

- [User notifications and policy tips](https://learn.microsoft.com/en-us/purview/dlp-use-notifications-and-policy-tips).
- [Policy tip support by app](https://learn.microsoft.com/en-us/purview/dlp-policy-tips-reference).
- [DLP for Microsoft Teams](https://learn.microsoft.com/en-us/purview/dlp-microsoft-teams).
- [DLP policy reference: actions and overrides](https://learn.microsoft.com/en-us/purview/dlp-policy-reference).
- [Learn about DLP: policy timing and activity](https://learn.microsoft.com/en-us/purview/dlp-learn-about-dlp).
- [Get started with DLP alerts](https://learn.microsoft.com/en-us/purview/dlp-alerts-get-started).
- [Activity explorer](https://learn.microsoft.com/en-us/purview/data-classification-activity-explorer).
- [Search the audit log](https://learn.microsoft.com/en-us/purview/audit-search).
- [Audit schema for DLP events](https://learn.microsoft.com/en-us/office/office-365-management-api/office-365-management-activity-api-schema).

➡️ **Continue:** [Step 4 — Roll back and clean up](Step4-Rollback-and-Cleanup.md)
