# Step 3 — Run a custom data risk assessment

> **Duration:** 13 minutes | **Mode:** Hands-on
>
> **Goal:** Read the default data risk assessment without acting on it, then create one custom assessment scoped to your test site and wait honestly for its results.

---
## Table of Contents

- [3.1 Review the default assessment read-only](#31-review-the-default-assessment-read-only)
- [3.2 Create the custom assessment](#32-create-the-custom-assessment)
- [3.3 Wait for results honestly](#33-wait-for-results-honestly)
- [3.4 Optional: item-level scanning with an approved app](#34-optional-item-level-scanning-with-an-approved-app)
- [✅ What you built](#-what-you-built)
- [References](#references)

---
## 3.1 Review the default assessment read-only

Confirm that your [Step 1](Step1-Prepare-Test-Site.md) baseline still holds:
the shared file has exactly one link and the control file has none broader
than **Only people added**. You don't need anything from the
[Step 2 tour](Step2-Tour-Posture-Pages.md) beyond knowing where
**Data risk assessments** lives.

1. Select **DSPM** > **Discover** > **Data risk assessments**, then the
   **Microsoft 365** tab. Leave the **Fabric** tab alone; it needs separate
   setup that's outside this lab.
2. Read the **Default** assessment summary. Learn says it runs weekly for the
   top 100 SharePoint sites based on usage and summarizes the total items
   found, the sensitive data detected and the number of links sharing data with
   anyone. The first default results take four days to appear.
3. If results exist, select **View details** and open one site's flyout to see
   its **Overview**, **Identify**, **Protect** and **Monitor** tabs. Read them
   only.

> ⚠️ **Watch out** The **Protect** tab's options create real tenant
> configuration: a DLP policy that restricts access by label, SharePoint
> Restricted Content Discovery, an auto-labeling policy or retention policies
> that can delete content. The **Identify** tab can start an on-demand
> classification scan. Don't select any of them in this lab.

Your new test site is unlikely to be one of the top 100 sites by usage. That's
expected, and it's why you create a custom assessment next.

---
## 3.2 Create the custom assessment

Switch to the account that holds the **Compliance Administrator** assignment
from Step 1. Learn describes the wizard as choosing all or selected users, the
data sources to scan and a scan level. Field names and page order can differ;
if a page offers a broader scope than the choices below, stop and record it
rather than scanning more data.

1. On the **Microsoft 365** tab, select **Create custom assessment**.
2. If the wizard asks for a name, enter `TTT DSPM - lab01`.
3. **Users:** keep **All users** unless the tenant owner prefers a selection.
   The data source choice, not the user choice, keeps the scan on your site.
   Learn doesn't describe how this choice changes results, so record it.
4. **Data sources:** choose SharePoint and select **only** the
   **TTT-DSPM-Lab** site. Don't add OneDrive locations or other sites.
5. **Scan level:** keep the default site-level scan for the core path. Choose
   **Item-level** only if you completed the optional route in 3.4 first.
6. Review your selections, then run the assessment. Record the assessment name,
   your selections and the creation time (UTC) privately.

> 💡 **Why** Scoping to one site you seeded makes every number predictable.
> A tenant-wide or multi-site assessment would mix your test link with real
> users' sharing, which is harder to interpret and not yours to remediate.

---
## 3.3 Wait for results honestly

Learn says the custom assessment appears in the **Custom assessments**
category. Wait for its status to show **Completed**, and allow at least 48
hours after it runs before expecting results.

| Behavior from Learn | What it means for this lab |
| --- | --- |
| Results appear at least 48 hours after the assessment runs | End this session here; resume Step 4 later. |
| Results don't update again | Changing your link later won't change `TTT DSPM - lab01`. |
| A new assessment is needed to see changes | Step 4 duplicates the assessment after you remove the link. |
| Results expire after 30 days; the duplicate option creates a new assessment with the same selections | Finish the comparison within that window, or duplicate again. |
| Limits apply, such as a maximum of 200,000 items per location | A small test site is far below them; record any limit message you see. |

> ⚠️ **Watch out** Don't remove or change the test link while you wait. If the
> link changes before the scan reads it, the first result can't show the
> before state. If you used an Anyone link, confirm that its expiry is still
> in the future each time you resume.

---
## 3.4 Optional: item-level scanning with an approved app

Item-level scanning lists the individual items Learn calls **potentially
overshared** and offers remediation actions. It's optional because it needs a
high-privilege Microsoft Entra app registration. Use it only if the tenant
owner approves, and complete this section **before** you create the
assessment in 3.2.

| Requirement from Learn | What to record or check |
| --- | --- |
| Created by someone with the Microsoft Entra **Cloud Application Administrator**, **Application Administrator** or **Privileged Role Administrator** role | Who created the app, and the owner who approved it |
| Single-tenant app with Microsoft Graph **application** permissions: `Application.Read.All`, `Directory.Read.All`, `Files.ReadWrite.All`, `SensitivityLabels.Read.All`, `Sites.ReadWrite.All` and `User.Read.All` | Name it `TTT DSPM item-level scan`. Several of these permissions grant tenant-wide read or write access, so they need a deliberate owner decision. |
| Admin consent granted for the tenant | Who granted consent, and when |
| A client secret, shown only once, plus the app's **Application (client) ID** | Store the secret only in an approved secret store, with the shortest practical expiry. Never paste it into notes, tickets or the repository. |

Then, in 3.2, choose **Item-level** on the **Scan level** page and select
**Authenticate** to enter the app details.

Learn says item-level scanning currently applies to SharePoint sites only. It
flags items with a sharing link for external or anonymous users and shows each
item's owner and any sensitivity label. If you used Route A (an Anyone link) in
Step 1, expect `TTT-DSPM-shared.docx` to be flagged. If you used Route B (an
organization link), Learn doesn't say that it's flagged; record what you see.

> ⚠️ **Watch out** The app registration and its secret are lab objects with
> real privileges. Add them to your cleanup inventory now; Step 4 deletes them
> or hands them to a named owner.

---
## ✅ What you built

- [ ] I read the default assessment and its site flyout without selecting any Protect or Identify action.
- [ ] I created one custom assessment scoped to only my test site.
- [ ] I recorded the assessment's name, selections, creation time and status.
- [ ] I scheduled my return for at least 48 hours later, with the test link still unchanged.
- [ ] If I used item-level scanning, I recorded the app's owner, consent and secret expiry.

---
## References

- [Prevent oversharing with data risk assessments](https://learn.microsoft.com/en-us/purview/data-security-posture-management-oversharing).
- [Prerequisites for Microsoft 365 item-level scanning](https://learn.microsoft.com/en-us/purview/dspm-for-ai-considerations#prerequisites-for-microsoft-365-item-level-scanning-for-data-risk-assessments).
- [Permissions for DSPM](https://learn.microsoft.com/en-us/purview/data-security-posture-management-permissions).
- [Learn about Data Security Posture Management](https://learn.microsoft.com/en-us/purview/data-security-posture-management-learn-about).

➡️ **Continue:** [Step 4 — Remediate the test link and clean up](Step4-Remediate-and-Cleanup.md)
