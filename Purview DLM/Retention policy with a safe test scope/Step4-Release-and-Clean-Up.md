# Step 4 — Release the policy and clean up

> **Duration:** 10 minutes | **Mode:** Hands-on
>
> **Goal:** Delete only the lab policy, record honestly what persists afterwards and when it ends, then remove the lab's files, site and temporary access without touching anything else.

---
## Table of Contents

- [4.1 Delete only the lab policy](#41-delete-only-the-lab-policy)
- [4.2 Understand what remains](#42-understand-what-remains)
- [4.3 Remove the files, site and access](#43-remove-the-files-site-and-access)
- [4.4 Record the outcome and where to go next](#44-record-the-outcome-and-where-to-go-next)
- [✅ What you took away](#-what-you-took-away)
- [References](#references)

---
## 4.1 Delete only the lab policy

Complete the expected-versus-observed record in
[Step 3 — Edit, delete and verify retention](Step3-Edit-Delete-and-Verify.md)
before you release anything.

1. Sign in to the [Microsoft Purview portal](https://purview.microsoft.com) as
   the retention administrator.
2. Open **Solutions** > **Data Lifecycle Management** > **Policies** >
   **Retention policies**.
3. Select `TTT DLM retain-only - lab01` only, confirm its name and its single
   included site, then delete it.
4. Record the time. Later, confirm that the policy is no longer listed and
   that **Policy lookup** for the exact site URL no longer shows it. This lab
   hasn't measured how long those changes take.

> ⚠️ **Watch out** Release the lab by deleting the policy, not by editing its
> site list. Removing the last included site makes the location revert to
> **All sites**. Learn also notes that excluding sites makes the cleanup job
> delete their Preservation Hold library files without the 30-day grace
> period. Leave every other retention policy, label and hold unchanged,
> including any organization-wide policy you recorded in Step 1.

---
## 4.2 Understand what remains

Deleting a retention policy releases it, but SharePoint doesn't discard the
retained copies straight away. Learn documents these stages for SharePoint:

| Stage | What happens | How long |
| --- | --- | --- |
| Grace period | Content retained by the policy is still kept. Files deleted from the site are still added to the Preservation Hold library, and its cleanup timer job is suspended for them. Re-enabling the policy in this window causes no permanent data loss. | 30 days |
| Preservation Hold library cleanup | A timer job runs every seven days and only acts on content that has been in the library for more than 30 days. Content it removes goes to the second-stage Recycle Bin. | Up to about 7 more days |
| Second-stage Recycle Bin | Content is permanently deleted at the end of 93 days. Site collection administrators can view and restore it; end users can't. | 93 days |
| Audit records | Your changes to retention policies remain in the audit log under the tenant's audit retention settings. | Per audit settings |
| Other policies | Any organization-wide policy from your Step 1 baseline still applies to the site. | Unchanged |

Adding those windows together, retained copies can remain for roughly four
months after you delete the policy. Nothing in this lab is instantly
reversible. Don't try to speed this up by deleting files from the
Preservation Hold library yourself; Learn states that's unsupported.

> 💡 **Why** The grace period protects against an accidental release. In a
> real organization, it gives administrators time to notice that a policy was
> deleted by mistake and restore it before retained content is lost.

---
## 4.3 Remove the files, site and access

Agree with the tenant owner whether to keep the test site for future labs or
delete it.

**If you keep the site:** as the site owner, delete the synthetic files A and
C. During the grace period, deleted files are still copied to the
Preservation Hold library; that's expected and they age out with the rest.
Remove `<test-user-1>` from the site's **Members** group.

**If you delete the site:** as a SharePoint Administrator, open **Active
sites** in the SharePoint admin center, select the test site and delete it.

- Learn states that users see an error if they try to delete a site that's
  subject to retention. Microsoft's troubleshooting article quotes this
  error:
  `Can't delete site. A compliance policy is currently blocking this site deletion.`
  If you see it, record it and wait; don't change other policies to get past
  it.
- Microsoft's troubleshooting guidance treats a block that persists more than
  24 hours after a site was removed from a policy as a problem to diagnose.
  Its diagnostic needs the Compliance Administrator role, so ask an
  authorized administrator to follow
  [the site-deletion troubleshooting article](https://learn.microsoft.com/en-us/troubleshoot/sharepoint/sites/compliance-policy-blocking-site-deletion).
- A deleted site is kept for 93 days and can be restored from **Deleted
  sites**. Permanently deleting it sooner is a separate decision for the
  tenant owner.

Then remove temporary access:

- Remove lab members from `TTT Retention Managers - lab01`, and delete the
  role group if it was created only for this lab.
- Remove any temporary SharePoint Administrator or Compliance Administrator
  assignments.
- Remove licence assignments or test accounts only if they were created for
  this lab and their owner approves.

> ⚠️ **Watch out** If your Step 1 baseline showed an organization-wide
> SharePoint retention policy, that policy still retains the site's content
> and may block site deletion. Keep the site, record it as intentionally
> retained and leave that policy alone.

---
## 4.4 Record the outcome and where to go next

Update your private test record with the actual dates, the distribution
time, the expected-versus-observed table, the release time and any site
deletion result. Add a reminder to check after the grace period and Recycle
Bin windows that the retained copies have gone. If you propose a repository
evidence update, use a sanitized summary and keep untested claims explicit.
The lab remains `draft` until authorized execution and cleanup are recorded
and the repository's review requirements are met.

You have practiced the safest shape of retention: a **static scope** of one
site, a **retain-only** setting, a **readiness gate**, user-driven
**evidence** and an honest **release**. A production design would also need
retention requirements from the business, a decision on labels versus
policies and a review of existing organization-wide policies; this
one-site test doesn't establish production readiness.

For further exercises, return to the [Purview DLM module](../README.md). To
see how retained content is found and preserved during an investigation, try
[eDiscovery case from search to export](../../Purview%20eDiscovery/eDiscovery%20case%20from%20search%20to%20export/README.md).
Reuse the [Lab Foundations checklist](../../Lab%20Foundations/README.md)
before expanding to another workload.

---
## ✅ What you took away

- [ ] I deleted only the lab retention policy and left every other policy, label and hold unchanged.
- [ ] I can explain the 30-day grace period and why retained copies outlive the policy.
- [ ] I recorded the site deletion result, or why the site was intentionally kept.
- [ ] I removed the lab files, test membership and temporary roles that were created for this lab.
- [ ] My evidence records actual results without claiming unperformed product tests.

---
## References

- [Releasing a policy for retention](https://learn.microsoft.com/en-us/purview/retention).
- [How retention works for SharePoint and OneDrive](https://learn.microsoft.com/en-us/purview/retention-policies-sharepoint#how-retention-works-for-sharepoint-and-onedrive).
- [Delete a site](https://learn.microsoft.com/en-us/sharepoint/delete-site-collection).
- [A compliance policy blocks site deletion](https://learn.microsoft.com/en-us/troubleshoot/sharepoint/sites/compliance-policy-blocking-site-deletion).
- [Permissions for data lifecycle management](https://learn.microsoft.com/en-us/purview/get-started-with-data-lifecycle-management).

➡️ **Continue:** Return to the [Retention policy with a safe test scope](README.md) landing page.
