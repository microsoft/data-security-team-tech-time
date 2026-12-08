# Step 4 — Remediate the test link and clean up

> **Duration:** 15 minutes | **Mode:** Hands-on
>
> **Goal:** Review the assessment results, remove only your own test link, prove the change with a fresh assessment, then clean up the lab objects and record what persists.

---
## Table of Contents

- [4.1 Review the assessment results](#41-review-the-assessment-results)
- [4.2 Remove only your own test link](#42-remove-only-your-own-test-link)
- [4.3 Duplicate the assessment and compare](#43-duplicate-the-assessment-and-compare)
- [4.4 Record expected versus observed results](#44-record-expected-versus-observed-results)
- [4.5 Clean up and record what persists](#45-clean-up-and-record-what-persists)
- [4.6 Where to go next](#46-where-to-go-next)
- [✅ What you took away](#-what-you-took-away)
- [References](#references)

---
## 4.1 Review the assessment results

Resume only when `TTT DSPM - lab01` from
[Step 3](Step3-Run-Custom-Assessment.md) shows **Completed** and at least 48
hours have passed since it ran.

1. In **DSPM** > **Discover** > **Data risk assessments** > **Microsoft 365**,
   open `TTT DSPM - lab01` and select **View details**.
2. Select the **TTT-DSPM-Lab** site to open its flyout.
3. On **Overview**, record the total items, the sensitive items and the links
   sharing data with anyone, as the portal labels them.
4. On **Monitor**, record the number of items shared with anyone, with
   everyone in the organization, with specific people and externally.
5. If you used item-level scanning, open the **Potentially overshared items**
   tab. Record whether `TTT-DSPM-shared.docx` is listed, with its owner and
   label, and confirm that the control file isn't listed.

> ⚠️ **Watch out** Read the **Protect** and **Identify** tabs without selecting
> their actions, and don't start a SharePoint site access review. On the
> item-level tab, don't use **Apply sensitivity label** or **Notify**; Notify
> sends a non-customizable email. If you use **Export**, save the file only to
> your approved private evidence location.

---
## 4.2 Remove only your own test link

Remediate only the link you created in Step 1, on `TTT-DSPM-shared.docx`. Don't
change other files, site permissions or sharing settings.

1. In the test site's **Documents** library, select `TTT-DSPM-shared.docx` and
   open its sharing details (**Share** or **Manage access**).
2. Find the link you created and remove it:
   - If it's listed under **Other links**, select its **X**, then confirm
     **Remove link**.
   - If it's the file's main link under **File link settings**, select its
     current audience text and change it to **Only people added**.
3. Check the sharing details again. The file should show no link with your
   Step 1 audience, and the control file should still show none broader than
   **Only people added**.
4. Record the removal time (UTC).

If you used item-level scanning, you can instead select your own file on the
**Potentially overshared items** tab and choose **Remove sharing link**. Learn
says to use this action sparingly because it can block legitimate access, so
use it only on `TTT-DSPM-shared.docx` and still confirm the result in
SharePoint.

> 💡 **Why** Removing the link in SharePoint is the fix. The assessment is only
> the measurement, and its results don't update, so `TTT DSPM - lab01` keeps
> showing the "before" state.

---
## 4.3 Duplicate the assessment and compare

1. Return to **Data risk assessments** > **Microsoft 365** and select
   `TTT DSPM - lab01`.
2. Choose the duplicate option. Learn says it creates a new assessment with the
   same selections. If you can edit the name, use `TTT DSPM - lab02`; if not,
   record the name the portal assigns.
3. Confirm the selections still cover only **TTT-DSPM-Lab**, then run it.
   Record the creation time (UTC).
4. Wait until the duplicate shows **Completed** and at least 48 hours have
   passed. Then repeat the 4.1 review for the duplicate.

> 🔍 **Prove it to yourself** Compare the two assessments side by side. The
> fix is proven only if the duplicate ran **after** the removal time and its
> counts for your link's audience have dropped, while the control file stays
> unshared in both.

---
## 4.4 Record expected versus observed results

| Check | Expected | Observed |
| --- | --- | --- |
| Baseline in SharePoint before lab01 | Shared file has exactly one link with the Step 1 audience; control has none broader than **Only people added** | Not run |
| lab01 status | **Completed**; results visible at least 48 hours after it ran | Not run |
| lab01 site results, Route A (Anyone link) | At least one link sharing data with anyone for the test site | Not run |
| lab01 Monitor tab, Route B (organization link) | At least one item shared with everyone in the organization (categorization not confirmed on Learn) | Not run |
| lab01 item-level results (optional, Route A) | Shared file listed as potentially overshared; control file not listed | Not run |
| SharePoint after removal | No link with the Step 1 audience on the shared file; control unchanged | Not run |
| lab01 after removal | Unchanged, because results don't update | Not run |
| Duplicate assessment | Counts for your link's audience drop to zero; control still unshared | Not run |
| Tenant-wide settings | DSPM setup, auditing and policies match the Step 1 record | Not run |

| Symptom | Check before retrying |
| --- | --- |
| Status isn't **Completed** after 48 hours | Keep waiting and record the time; don't create extra assessments to "speed it up". |
| The test site doesn't appear in results | Data source selection, files present in the library, your view roles, and whether an Anyone link expired before the scan |
| Counts are higher than your files | Other content or links in the site; a site that isn't dedicated to the lab produces unpredictable numbers |
| No **Potentially overshared items** tab | The scan level was site level, or item-level authentication didn't complete |
| The duplicate still shows your link | Compare its creation time with the removal time, and check the sharing details for a second link created by **Copy link** |
| File details are hidden | The Content Explorer List Viewer assignment from Step 1 is missing |

---
## 4.5 Clean up and record what persists

Perform this cleanup even if a check failed.

| Item | Cleanup and verification |
| --- | --- |
| Test sharing link | Already removed in 4.2. Confirm no lab links remain on any file in the site. |
| Lab custom assessments | Delete `TTT DSPM - lab01` and its duplicate if the portal offers a delete option. Learn, checked on 2026-12-08, documents duplication and a 30-day results expiry but not deletion; if no delete option exists, record their names and expiry dates. |
| Synthetic files | Delete the shared file, the control file and any optional SIT sample. Deleted files can remain in the site's recycle bin; follow the site owner's practice. |
| Test site | Delete it only if it was created solely for this lab and its owner agrees; otherwise keep the site and remove only the lab files. |
| Optional app registration | Delete the client secret and then the `TTT DSPM item-level scan` app registration, or hand both to a named owner with the secret's expiry date recorded. |
| Evidence and exports | Keep only your approved private record and a sanitized summary. Don't commit exports, identifiers, link URLs or screenshots. |
| Temporary access | Have the role administrator remove only the lab-specific role assignments, or let their approved expiry run. Preserve existing access. |
| DSPM setup, auditing, analytics and policies | Leave unchanged. If the tenant owner turned anything on for this lab, record what, who owns it and any ongoing cost, such as pay-as-you-go billing or Security Copilot capacity. |

Results, posture trends, reports and the default assessment's history don't
disappear when you remove the link or files. Your sharing, assessment and
removal activities can also remain in audit records under the tenant's
retention. Record this residual data instead of promising complete erasure.

---
## 4.6 Where to go next

Update your private test record with the actual dates, roles, route, waits,
expected and observed results, failures and cleanup outcome. If you propose a
repository evidence update, use a sanitized summary. The lab remains `draft`
until authorized execution and cleanup are recorded and the repository's
review requirements are met.

You've practiced the **measure, fix, measure again** loop that DSPM supports:
a scoped assessment, a remediation you own and a fresh assessment as proof.
A broader rollout needs owner-approved scope, representative data and
agreement on who remediates which sites; this one-site test doesn't establish
production readiness.

To act on findings with protection rather than link removal, try
[Publish and apply a sensitivity label](../../Purview%20MIP/Publish%20and%20apply%20a%20sensitivity%20label/README.md),
then [Cloud DLP policy tips across Microsoft 365](../../Purview%20DLP/Cloud%20DLP%20policy%20tips%20across%20Microsoft%20365/README.md).
For other posture exercises, return to the [Purview DSPM module](../README.md),
and reuse the [Lab Foundations checklist](../../Lab%20Foundations/README.md)
before expanding to another workload.

---
## ✅ What you took away

- [ ] I reviewed a scoped assessment without applying any Protect, Identify or one-click action.
- [ ] I removed only my own test link and confirmed the change in SharePoint.
- [ ] I proved the fix with a duplicate assessment that ran after the removal.
- [ ] I cleaned up the lab objects and recorded what persists, including any retained assessments or app.
- [ ] My evidence records actual results without claiming unperformed product tests.

---
## References

- [Prevent oversharing with data risk assessments](https://learn.microsoft.com/en-us/purview/data-security-posture-management-oversharing).
- [Prerequisites for Microsoft 365 item-level scanning](https://learn.microsoft.com/en-us/purview/dspm-for-ai-considerations#prerequisites-for-microsoft-365-item-level-scanning-for-data-risk-assessments).
- [Permissions for DSPM](https://learn.microsoft.com/en-us/purview/data-security-posture-management-permissions).
- [Manage sharing and permissions in OneDrive and SharePoint](https://support.microsoft.com/en-us/onedrive/sharepoint/manage-sharing-and-permissions-in-onedrive-and-sharepoint).
- [How shareable links work in OneDrive and SharePoint](https://learn.microsoft.com/en-us/sharepoint/shareable-links-anyone-specific-people-organization).
- [Turn auditing on or off](https://learn.microsoft.com/en-us/purview/audit-log-enable-disable).

➡️ **Continue:** Return to the [Data risk assessment with DSPM](README.md) landing page.
