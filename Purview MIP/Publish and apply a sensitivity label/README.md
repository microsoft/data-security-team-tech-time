# Microsoft Purview — Publish and apply a sensitivity label

> **Goal of this lab:** Create one lab-only, non-encrypting sensitivity label, publish it to a single test user, and prove it in desktop Word by saving a labeled synthetic document beside an unlabeled control.

**Draft lab:** These are instructions for an authorized test environment, not
evidence that the exercise has been run successfully. If you run it end to
end, share a [lab test report](https://github.com/microsoft/data-security-team-tech-time/issues/new?template=lab-test-report.md)
to help validate it.

| Lab detail | This lab |
| --- | --- |
| Level | Beginner |
| Lifecycle | draft |
| Last tested | Not tested in a live tenant |
| Consenting stewards | Unassigned |
| Tested environment | Not recorded; intended environment is an isolated commercial Microsoft 365 tenant and a Windows device running a subscription edition of Microsoft 365 Apps |
| Tested prerequisites | Not recorded; confirm the licences, roles, label scheme and Office version below before execution |
| Evidence | Not collected; Step 3 supplies an expected-versus-observed record |
| Limitations | Label creation, policy propagation, labeling in Word, optional reporting and cleanup have not been validated; no encryption, auto-labeling, email, meeting, site or group scenarios are covered |
| Cleanup results | Not executed; Step 4 offers a keep path for follow-on labs and a removal path that preserves existing labels and label policies |
| Documentation reviewed | 2026-12-08; public references below |

## By the end you will have…

- One lab-only sensitivity label, **TTT Lab - Confidential Test**, scoped to
  files, adding a visible header and **no** encryption.
- One label policy that publishes only that label to only one dedicated test
  user, with no default label and no mandatory labeling.
- A labeled synthetic `.docx` and an unlabeled control `.docx` in a local,
  non-synchronized folder.
- An expected-versus-observed record and a deliberate cleanup decision: keep
  the label for a follow-on lab, or unpublish it and remove only what you
  created.

You will use the Microsoft Purview portal as an administrator and desktop Word
as the test user. The labeled/control pair is exactly what the **Existing
sensitivity label** route of
[Endpoint DLP from audit to block](../../Purview%20DLP/Endpoint%20DLP%20from%20audit%20to%20block/README.md)
expects. **Encryption, auto-labeling, labels for emails, meetings, sites or
groups, turning on labeling for SharePoint and OneDrive, and changes to
existing labels or label policies are outside this lab.**

---
## The big picture

```text
+-------------------+    +-------------------+    +-------------------+
| Lab-only label    | -> | Label policy      | -> | Readiness check   |
| Files scope;      |    | Test user only;   |    | Label visible in  |
| header marking;   |    | no default or     |    | the test user's   |
| no encryption     |    | mandatory label   |    | desktop Word      |
+-------------------+    +-------------------+    +-------------------+
                                                            |
                                                            v
+-------------------+    +-------------------+    +-------------------+
| Keep for next lab | <- | Evidence record   | <- | Apply in Word     |
| OR unpublish,     |    | Expected vs       |    | Labeled .docx +   |
| then decide on    |    | observed; audit   |    | unlabeled control |
| label deletion    |    | is optional       |    | in a local folder |
+-------------------+    +-------------------+    +-------------------+
```

---
## Lab steps

| # | File | What you do | Hands-on? | Duration |
| --- | --- | --- | --- | --- |
| 1 | [Step 1 — Create a lab-only sensitivity label](Step1-Create-Lab-Label.md) | Record the baseline, confirm access and create a files-only label with a header | Yes: Hands-on | 15 minutes |
| 2 | [Step 2 — Publish the label to one test user](Step2-Publish-Scoped-Policy.md) | Create a label policy for the test user only, then use readiness checks | Yes: Hands-on | 10 minutes |
| 3 | [Step 3 — Apply the label and collect evidence](Step3-Apply-and-Verify.md) | Save a labeled file and a control, then compare expected and observed results | Yes: Hands-on | 15 minutes |
| 4 | [Step 4 — Keep or clean up the lab label](Step4-Keep-or-Cleanup.md) | Hand off to a follow-on lab, or unpublish and remove only lab-created items | Yes: Hands-on | 10 minutes |

**Total active time:** 50 minutes. All active timings are estimates.
**Preparation time:** Allow roughly 30–60 minutes or more if you still need a
dedicated test user, licence assignments, role assignments, or a Windows device
with current Microsoft 365 Apps signed in as the test user.
**Propagation/processing waits:** Additional and excluded from active time.
Microsoft Learn advises allowing up to 24 hours for new labels and label policy
settings to reach users and services, and 24–48 hours for group membership
changes to take effect. Removing a label from users also takes time to
replicate. Activity explorer and audit records typically appear 60–90 minutes
after activity in core services, with no guaranteed time. Pausing overnight
between Steps 2 and 3 is normal; use the readiness checks in Step 2 rather than
a timer alone.

---
## Prerequisites

| You need… | Why |
| --- | --- |
| Authorization for an isolated nonproduction Microsoft 365 tenant | Labels and label policies are tenant-wide objects that other administrators can see and reuse. A "test" in a production tenant is still a production change. |
| A dedicated, non-admin test user with a licence that includes manual sensitivity labeling | The service description lists **Manual Sensitivity Labeling** in plans such as Microsoft 365 E3/E5 and Business Premium, Office 365 E3/E5 and Enterprise Mobility + Security E3/E5. Check the current table and its notes for your plan rather than assuming every plan qualifies. |
| A licensed administrator with label-management permissions | Learn notes that admins also need a licence to manage sensitivity labels. Step 1 lists the least-privilege role groups. The test user needs no Purview role to apply a label. |
| A Windows device with a subscription edition of Microsoft 365 Apps, signed in as the test user | Learn states that built-in labeling requires a subscription edition of Office, not a perpetual (one-time purchase) edition. The labeling entitlement and the desktop apps are separate checks. Using the device you plan for the Endpoint DLP lab avoids moving files later. |
| A local, writable, non-synchronized working folder on that device | Keeps the labeled/control pair on the device and out of OneDrive, SharePoint and shared locations. |
| Synthetic document text only | This lab tests label metadata and content marking, not content detection. Never practice on real sensitive documents. |
| A record of the existing labels and label policies | You must be able to show that you changed nothing except the lab label and the lab policy. Some tenants already publish default labels to all users, which can include your test user. |
| A cost and cleanup plan | This lab creates no Azure resources and needs no pay-as-you-go, Security Copilot or add-on purchase. Existing subscriptions and test licences still cost money; decide who owns any label, policy or files you keep. |

Word for the web is optional. Use it only if your tenant **already** has
sensitivity labels turned on for Office files in SharePoint and OneDrive.
Turning that on is a tenant-wide opt-in for a global administrator and is
outside this lab.

> 💡 **Why** Read [Lab Foundations](../../Lab%20Foundations/README.md) first for
> the shared safety checklist. No other lab is required, and no preconfigured
> demo tenant, default label or existing label policy is assumed.

> 💡 **Why** If you completed the DSPM lab,
> [Data risk assessment with DSPM](../../Purview%20DSPM/Data%20risk%20assessment%20with%20DSPM/README.md),
> its findings may motivate where to apply this label. That lab is optional;
> this one stands alone and uses only synthetic files.

---
## How to use this guide

- Follow the four steps in order. **Expected** results are hypotheses to check,
  not pre-filled test evidence.
- 💡 **Why** explains a design choice.
- ⚠️ **Watch out** identifies a safety boundary or common failure.
- 🔍 **Prove it to yourself** names the evidence to collect.
- Tick the ✅ checklists only after observing the result. Keep real identifiers,
  portal exports and screenshots in your approved private evidence location;
  publish only a sanitized summary.
- Portal labels can change. If a page, option or required permission differs,
  use the linked current guidance and keep the change scoped to the lab label
  and the test user until the difference is understood.

---
## Key references

- [Get started with sensitivity labels, including licensing and permissions](https://learn.microsoft.com/en-us/purview/get-started-with-sensitivity-labels).
- [Create and publish sensitivity labels](https://learn.microsoft.com/en-us/purview/create-sensitivity-labels).
- [Learn about sensitivity labels, label priority and label policy priority](https://learn.microsoft.com/en-us/purview/sensitivity-labels).
- [Manage sensitivity labels in Office apps](https://learn.microsoft.com/en-us/purview/sensitivity-labels-office-apps).
- [Minimum versions for sensitivity labels in Microsoft 365 Apps](https://learn.microsoft.com/en-us/purview/sensitivity-labels-versions).
- [Apply sensitivity labels to your files (end-user guidance)](https://support.microsoft.com/topic/apply-sensitivity-labels-to-your-files-and-email-in-office-2f96e7cd-d5a4-403b-8bd7-4cc636bae0f9).
- [Get started with Activity explorer](https://learn.microsoft.com/en-us/purview/data-classification-activity-explorer).
- [Microsoft Purview service description: sensitivity labeling](https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-purview-service-description#microsoft-purview-information-protection-sensitivity-labeling).

**Provenance:** The workflow was adapted from the contributor's local
`Information Protection Demo_02_01_2023_V1.3.docx`, titled *Information
Protection Demo Guide*, and a local plain-text notes file titled
*Microsoft Information Protection — New Features Demo Notes*, both reviewed on
2026-12-08. The
contributor explicitly confirmed permission to adapt their workflow on
2026-12-08. That confirmation is specific to this adaptation, not approval to
publish other local materials or to change the repository's release status.

| Source treatment | Record |
| --- | --- |
| Retained contribution | The original guide's create label → publish to users → apply manually in Word → observe the marking workflow is acknowledged here, together with the notes' reminder that newer tenants use label groups. |
| Changes | Replaced demo-tenant accounts, demo personas and broad publishing with one dedicated test user, a files-only non-encrypting label and a test-only policy without default or mandatory labeling. Removed encryption, auto-labeling, container labels and client add-ins. Added the label scheme check, priority guidance, readiness checks, a control file, optional reporting checks and a keep-or-remove cleanup. |
| Source assets and notices | The original documents remain unchanged locally. No original prose, screenshots, scripts, tenant details or packaged assets are redistributed; the source acknowledgement is retained above. |
| New content | Instructions are newly authored using the cited public technical guidance. Learners type their own synthetic text; no source assets are bundled. Repository content and code terms remain as described in the [licensing notice](../../README.md#licensing). |
| Approval boundary | Adaptation permission does not establish product validation, peer approval or public-release approval; [governance](../../GOVERNANCE.md) still applies. |

---
> **Ready?** Start with [Step 1 — Create a lab-only sensitivity label](Step1-Create-Lab-Label.md) →
