# Step 4 — Restore and clean up

> **Duration:** 10 minutes | **Mode:** Hands-on
>
> **Goal:** Prove that the lab block is removed, clean up only your resources and record the remaining limitations.

---
## Table of Contents

- [4.1 Prove rollback before deleting anything](#41-prove-rollback-before-deleting-anything)
- [4.2 Remove the lab configuration and files](#42-remove-the-lab-configuration-and-files)
- [4.3 Reconcile onboarding and costs](#43-reconcile-onboarding-and-costs)
- [4.4 Record the outcome and next step](#44-record-the-outcome-and-next-step)
- [✅ What you took away](#-what-you-took-away)
- [References](#references)

---
## 4.1 Prove rollback before deleting anything

Use the policy name and cleanup inventory from earlier steps, including the
[Step 3 evidence record](Step3-Test-and-Collect-Evidence.md).
Perform this cleanup even if a test failed.

1. In **Data loss prevention > Policies**, turn off your **TTT Endpoint DLP -
   lab01** policy. Do not turn off other policies.
2. Leave the test device online until its policy sync is current with that
   change. Check the last sync time, not just the presence of the policy in
   the portal.
3. In the same desktop app used for the tests, print the unchanged positive file to a new
   `sensitive-after-cleanup.pdf`.
4. Open it and confirm the expected synthetic text is present. Record this result
   in the rollback row before removing the test files.

If printing remains blocked, inspect the event's policy and rule. Another
policy or stale device configuration may explain it. Resolve the ownership
and sync issue; do not disable the protection service as a shortcut.

> 💡 **Why** An observed rollback is stronger evidence than a deleted policy
> row. It shows that the endpoint stopped enforcing this lab's rule.

---
## 4.2 Remove the lab configuration and files

| Item | Cleanup and verification |
| --- | --- |
| Lab DLP policy | After rollback succeeds, delete only the policy you created. Confirm it no longer appears in the policy list. |
| Existing SIT, sensitivity label and publishing policy | Preserve them unchanged. They are prerequisites, not resources created by this lab. Do not remove labels from documents to demonstrate rollback. |
| Synthetic working copies | Delete only the positive/control copies and generated PDFs in your lab working folder. Preserve the original prepared files. Confirm that no lab print jobs remain queued. |
| Onboarding packages | Remove the temporary package copies you downloaded; never commit them. |
| Evidence | Keep only the approved private record and any sanitized summary required for review. Do not commit raw exports, identifiers or screenshots. |
| Temporary access | Have the authorized role administrator remove only lab-specific assignments or allow their approved expiry; preserve existing access. |

Remove the working folder only if it is now empty and was created solely for
this lab. Do not delete a user profile, repository or shared directory.

Historical activity and audit records do **not** disappear when you remove
the policy or local files. They remain subject to the service's retention.
Record this residual data instead of promising complete erasure.

---
## 4.3 Reconcile onboarding and costs

If the device was onboarded before the lab, leave it onboarded. Removing the
test policy is not permission to remove existing Defender protection.

If you onboarded a disposable device solely for this exercise, ask the device
owner to choose between retaining it for the next lab or offboarding it:

- For authorized offboarding, download a fresh local-script offboarding
  package from the test tenant and run the supplied script elevated **on that
  device**, following the linked Microsoft instructions. The package expires
  after 30 days. Do not deploy onboarding and offboarding instructions
  simultaneously.
- Offboarding is shared with Defender for Endpoint and stops sensor reporting.
  Record that consequence and verify the script outcome. A stale portal entry
  is not proof of failure; offline device entries can remain for 180 days.
- Remove the offboarding-package copies after use. Remove a disposable VM,
  test identity or licence assignment only if it was created for this lab
  and its owner approved that cleanup.
- This local route created no Azure resources. If you chose separately
  provisioned paid hosting, reconcile compute, disks, snapshots and other
  retained resources with its owner. Shutting down Windows alone does not
  establish that cloud charges stopped.

Do not turn off tenant-wide device onboarding, cancel shared subscriptions or
delete device/account records merely to make the lab inventory look empty.
Record intentionally retained resources and their ongoing cost owner.

---
## 4.4 Record the outcome and next step

Update the private test record with the actual test date, versions,
expected/observed results, failures, waits and cleanup outcome. If proposing
a repository evidence update, use a sanitized summary and keep untested claims
explicit. The lab remains `draft` until authorized execution and cleanup are
recorded and the repository's review requirements are met.

You have practiced consuming an **existing detection criterion**, then applying
**endpoint scope**, **simulation**, **enforcement**, and **evidence**. A broader rollout
would need representative data, application coverage and pilot feedback;
this one-device test does not establish production readiness.

For further exercises, return to the [Purview DLP module](../README.md).
To apply the same audit-first discipline to Exchange, SharePoint, OneDrive and
Teams, try [Cloud DLP policy tips across Microsoft 365](../Cloud%20DLP%20policy%20tips%20across%20Microsoft%20365/README.md).
Reuse the [Lab Foundations checklist](../../Lab%20Foundations/README.md)
before expanding to another workload.

---
## ✅ What you took away

- [ ] I observed the positive sample print successfully after rollback.
- [ ] I removed only the lab policy and working copies, preserving existing SITs and labels.
- [ ] I documented any retained onboarding, audit data, resources and costs.
- [ ] My evidence records actual results without claiming unperformed product tests.

---
## References

- [DLP policy states and deployment](https://learn.microsoft.com/en-us/purview/dlp-create-deploy-policy).
- [Offboard with a local script](https://learn.microsoft.com/en-us/purview/device-onboarding-script).
- [Windows onboarding and device visibility](https://learn.microsoft.com/en-us/purview/device-onboarding-overview).

➡️ **Continue:** Return to the [Endpoint DLP from audit to block](README.md) landing page.
