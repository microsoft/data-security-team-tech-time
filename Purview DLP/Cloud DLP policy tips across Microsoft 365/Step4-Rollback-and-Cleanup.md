# Step 4 — Roll back and clean up

> **Duration:** 10 minutes | **Mode:** Hands-on
>
> **Goal:** Prove that turning the lab policy off removes its effect, delete only what the lab created, record what persists and choose where to go next.

---
## Table of Contents

- [4.1 Decide whether to keep the policy](#41-decide-whether-to-keep-the-policy)
- [4.2 Turn off and prove rollback](#42-turn-off-and-prove-rollback)
- [4.3 Remove only lab resources](#43-remove-only-lab-resources)
- [4.4 Record what persists](#44-record-what-persists)
- [4.5 Where to go next](#45-where-to-go-next)
- [✅ What you took away](#-what-you-took-away)
- [References](#references)

---
## 4.1 Decide whether to keep the policy

Use the policy name, cleanup inventory and evidence record from
[Step 3](Step3-Enforce-and-Collect-Evidence.md). Perform this cleanup even if
a test failed.

If you will start the insider risk data leaks lab in
[4.5](#45-where-to-go-next) straight away, you can keep this policy on for
that lab. Record the owner and a planned deletion date, finish that lab, and
then return to 4.2. Otherwise, continue now.

---
## 4.2 Turn off and prove rollback

1. In **Data loss prevention > Policies**, edit **TTT Cloud DLP - lab01**,
   select **Keep it off** on **Policy mode** and submit. Do not turn off other
   policies.
2. Allow about an hour for the change to reach every location, including
   Teams. This wait is excluded from active time.
3. As `<test-user-1>`, send a new positive email, `TTT rollback positive`,
   and a new positive Teams chat message to `<test-user-2>`.
4. Upload `ttt-positive-rollback.docx` to `<test-user-1>`'s OneDrive and
   share it with `<test-user-2>`.
5. As `<test-user-2>`, confirm that the email and chat message arrive and the
   file opens. Record the results.

| Rollback check | Expected after the policy is off | Observed |
| --- | --- | --- |
| New positive email | Received; no tip from the lab policy | Not run |
| New positive Teams message | Delivered | Not run |
| New positive OneDrive file | Opens for `<test-user-2>` | Not run |
| Files blocked in Step 3 | Record whether access is restored; don't assume it | Not run |

If content is still blocked or tipped, open the related alert or activity
and read the policy and rule name. Another policy, or a change that hasn't
reached the location yet, may explain it. Don't turn off other policies as a
shortcut.

> 💡 **Why** An observed rollback is stronger evidence than a deleted policy
> row. It shows that the services stopped enforcing this lab's rule.

---
## 4.3 Remove only lab resources

| Item | Cleanup and verification |
| --- | --- |
| Lab DLP policy | After rollback succeeds, delete only **TTT Cloud DLP - lab01**. Confirm it no longer appears in the policy list. |
| Existing SIT | Preserve it unchanged. It is a prerequisite, not a lab resource. |
| Default and other DLP policies | Leave them unchanged. Do not modify the default policies to tidy up. |
| Lab files | Delete the `ttt-` copies from the test site library and from `<test-user-1>`'s OneDrive; their sharing links go with them. Preserve the prepared originals. Check the site and OneDrive recycle bins and record whether deleted copies remain there. |
| Test emails and notifications | Delete the `TTT` messages and the DLP notification emails from both test mailboxes. |
| Test Teams messages | Delete the lab messages that the client lets you delete; record any that remain. |
| Lab group | Delete **TTT Cloud DLP pilot** only if you created it for this lab and no other lab needs it. |
| Test users and test site | Preserve them unless they were created only for this lab and their owner approves removal. |
| Temporary access | Have the authorized role administrator remove only the lab-specific role group assignments from Step 1. |
| Evidence | Keep only the approved private record and any sanitized summary. Do not commit raw exports, identifiers or screenshots. |

---
## 4.4 Record what persists

Deleting the policy and content does **not** erase what the services already
recorded. Record these as residual data instead of promising complete
removal:

- **DLP alerts** remain available for review; Learn states that alert
  visibility follows audit log retention.
- **Activity explorer** shows up to 30 days of activity, including your
  simulation and enforcement events.
- **Audit records** such as `DlpRuleMatch` and override details remain for
  the tenant's audit retention period.
- **Simulation results** are kept for 30 days.
- **Notification emails and Teams activity** already delivered may remain in
  recipients' mailboxes, activity feeds or retained content, depending on the
  tenant's retention settings.

This lab created no Azure resources and required no pay-as-you-go feature.
Record any licence you assigned only for the lab and who decides whether to
keep it.

---
## 4.5 Where to go next

Update the private test record with the actual test date, clients,
expected and observed results, failures, waits and cleanup outcome. The lab
remains `draft` until authorized execution and cleanup are recorded and the
repository's review requirements are met.

You have practiced consuming an **existing SIT**, then applying **scoped
locations**, **simulation with policy tips**, **enforcement with override**
and **correlated evidence**. A broader rollout would need representative
content, more users and pilot feedback; this two-user test does not
establish production readiness.

- **Detect risky users, not just risky content.** In
  [Data leaks policy for a scoped test user](../../Purview%20IRM/Data%20leaks%20policy%20for%20a%20scoped%20test%20user/README.md),
  an insider risk management data leaks policy can use a DLP policy match
  as its trigger. Learn states that only rules with **Incident reports** set
  to **High** severity trigger it, that alerts generated only by Teams DLP
  aren't currently evaluated, and that only users in scope of both policies
  are processed. This lab's rule already uses High severity; treat its
  Teams matches as out of scope for that trigger. If you kept the
  policy on in
  [4.1](#41-decide-whether-to-keep-the-policy), confirm its scope covers
  that lab's test user before you rely on it.
- **Investigate the trail.** In
  [Audit search for an investigation](../../Purview%20Audit/Audit%20search%20for%20an%20investigation/README.md),
  search for the `DlpRuleMatch` events this lab produced and practice
  narrowing a search by user, activity and time.
- **Protect devices too.** Apply the same audit-first discipline to a
  Windows endpoint in
  [Endpoint DLP from audit to block](../../Purview%20DLP/Endpoint%20DLP%20from%20audit%20to%20block/README.md).

For more exercises, return to the [Purview DLP module](../README.md). Reuse
the [Lab Foundations checklist](../../Lab%20Foundations/README.md) before
expanding to another workload.

---
## ✅ What you took away

- [ ] I observed new positive content flow normally after the lab policy was turned off.
- [ ] I deleted only the lab policy, lab content, lab group and temporary access, preserving the SIT and other policies.
- [ ] I recorded alerts, activity, audit records and simulation data that persist.
- [ ] I chose a next lab and know which policy settings it relies on.

---
## References

- [DLP policy states and deployment](https://learn.microsoft.com/en-us/purview/dlp-create-deploy-policy).
- [Learn about simulation mode: data retention](https://learn.microsoft.com/en-us/purview/dlp-simulation-mode-learn).
- [Get started with DLP alerts](https://learn.microsoft.com/en-us/purview/dlp-alerts-get-started).
- [Activity explorer](https://learn.microsoft.com/en-us/purview/data-classification-activity-explorer).
- [Insider risk management policy templates: DLP trigger](https://learn.microsoft.com/en-us/purview/insider-risk-management-policy-templates).

➡️ **Continue:** Return to the [Cloud DLP policy tips across Microsoft 365](README.md) landing page.
