# Step 2 — Create a retain-only policy

> **Duration:** 12 minutes | **Mode:** Hands-on
>
> **Goal:** Create one static retention policy that includes only the test site, keeps items for 30 days and then does nothing, and wait until it has been distributed successfully.

---
## Table of Contents

- [2.1 Start the policy wizard](#21-start-the-policy-wizard)
- [2.2 Include only the test site](#22-include-only-the-test-site)
- [2.3 Choose retain-only settings](#23-choose-retain-only-settings)
- [2.4 Review and create the policy](#24-review-and-create-the-policy)
- [2.5 Pass the readiness gate](#25-pass-the-readiness-gate)
- [✅ What you built](#-what-you-built)
- [References](#references)

---
## 2.1 Start the policy wizard

Complete [Step 1 — Plan a safe retention scope](Step1-Plan-Safe-Scope.md)
first. The three synthetic files must already exist.

1. Sign in to the [Microsoft Purview portal](https://purview.microsoft.com) as
   the retention administrator.
2. Select **Solutions** > **Data Lifecycle Management** > **Policies** >
   **Retention policies**, then **New retention policy**.
3. Name the policy `TTT DLM retain-only - lab01`. Add a description such as
   `Lab only: retain-only, one test site, synthetic data. Delete after test.`
4. On **Assign admin units**, keep **Full directory**.
5. On **Choose the type of retention policy to create**, select **Static**.

> ⚠️ **Watch out** The policy name, the scope type and the retention settings
> other than the retention period can't be changed after the policy is
> created. Check each page before you continue rather than planning to fix it
> later.

---
## 2.2 Include only the test site

On **Choose locations to apply the policy**:

1. Turn on **SharePoint classic and communication sites** only. Leave every
   other location off, including Exchange mailboxes, OneDrive accounts,
   Microsoft 365 Group mailboxes & sites, Teams and the Copilot and AI app
   locations.
2. For that location, change the included sites from **All sites** to the
   single site URL you recorded in Step 1. The control is usually an
   **Edit** link; portal labels can vary.
3. Don't add any excluded sites.

The wizard validates site URLs at the end, so a typo is reported before the
policy is created.

> ⚠️ **Watch out** If you later remove the last included site, the location
> reverts to **All sites**. Never release this lab by editing the site list.
> Step 4 deletes the whole policy instead.

> 💡 **Why** OneDrive is left off to keep one variable. If you add a test
> user's OneDrive account later, note that its URL exists only after the user
> first opens OneDrive, and it changes if the user's sign-in name changes.

---
## 2.3 Choose retain-only settings

On **Decide if you want to retain content, delete it, or both**, use these
settings:

| Setting | Value | Why |
| --- | --- | --- |
| Option | **Retain items for a specific period** | Keeps copies but never deletes the live files |
| Retention period | **30 days** | Leaves room for up to seven days of distribution before Step 3 |
| Start the retention period based on | **When items were created** | The seeded files' creation times are already recorded |
| At the end of the retention period | **Do nothing** | Nothing is deleted when the period ends |
| Archive retained items | Leave unselected | Avoids Microsoft 365 Archive cost and setup |

Don't choose the option to retain items forever, a delete action at the end
of the period, or the option that only deletes items.

> 💡 **Why** The period counts from each file's creation time, and Learn says
> a policy can take up to seven days to apply. A very short period could
> expire before the test user acts; an expired item isn't retained, so the
> test would prove nothing. If scheduling delays push Step 3 beyond about
> three weeks after you seeded the files, lengthen the retention period on the
> existing policy instead of reseeding.

---
## 2.4 Review and create the policy

On the summary page, confirm all of the following:

- One location: **SharePoint classic and communication sites**.
- One included site: the exact test site URL. No excluded sites.
- Retain for 30 days from when items were created, then do nothing.
- No archive setting.

Complete the configuration and save your settings. Record the date and time
you created the policy.

The portal wizard doesn't offer Preservation Lock; it's applied only through
PowerShell. Don't run any command that sets a restrictive policy.

---
## 2.5 Pass the readiness gate

A retention policy is distributed first and then applied to content. Learn
states that this can take up to seven days. Don't start Step 3 until the
policy passes this gate:

1. On the **Retention policies** page, select the lab policy to open its
   details flyout and read the status.
2. Wait until the distribution status shows **Success**. If it is still
   pending, wait; don't edit the policy while distribution is pending.
3. Open **Policy lookup** again, enter the exact site URL and confirm that
   `TTT DLM retain-only - lab01` is now listed alongside the baseline you
   recorded in Step 1.

If the status shows an error, Learn's guidance is to retry distribution from
Security & Compliance PowerShell:

```powershell
Set-RetentionCompliancePolicy -Identity "TTT DLM retain-only - lab01" -RetryDistribution
```

This optional read-only command shows the distribution status:

```powershell
Get-RetentionCompliancePolicy -Identity "TTT DLM retain-only - lab01" -DistributionDetail |
    Format-List Name, DistributionStatus
```

> 🔍 **Prove it to yourself** Record the status, the time it reached
> **Success** and the Policy lookup result. Because application to content
> can lag behind distribution, a conservative plan is to run Step 3 in a later
> session. This lab hasn't measured that interval.

> ⚠️ **Watch out** If the status stays in error after a retry, stop and
> review the
> [errors troubleshooting guidance](https://learn.microsoft.com/en-us/troubleshoot/microsoft-365/purview/retention/identify-errors-in-retention-and-retention-label-policies).
> Don't work around it by creating a second policy with a wider scope.

---
## ✅ What you built

- [ ] A static policy named `TTT DLM retain-only - lab01` exists with **Full directory** admin units.
- [ ] Only **SharePoint classic and communication sites** is on, and it includes only the test site.
- [ ] The policy retains items for 30 days from creation and then does nothing.
- [ ] No delete action, archive setting or Preservation Lock was used.
- [ ] The distribution status reached **Success**, and Policy lookup lists the policy for the site URL.

---
## References

- [Create and configure retention policies](https://learn.microsoft.com/en-us/purview/create-retention-policies).
- [Common settings for retaining and deleting content](https://learn.microsoft.com/en-us/purview/retention-settings).
- [Identify errors in retention policies](https://learn.microsoft.com/en-us/troubleshoot/microsoft-365/purview/retention/identify-errors-in-retention-and-retention-label-policies).
- [Policy lookup](https://learn.microsoft.com/en-us/purview/retention#policy-lookup).

➡️ **Continue:** [Step 3 — Edit, delete and verify retention](Step3-Edit-Delete-and-Verify.md)
