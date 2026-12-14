# Microsoft Purview — Endpoint DLP from audit to block

> **Goal of this lab:** Use an existing sensitive information type or sensitivity label to configure Endpoint DLP, observe a scoped policy in simulation, and prove that it blocks a matching file from printing while allowing a negative control.

**Draft lab:** These are instructions for an authorized test environment, not
evidence that the exercise has been run successfully. If you run it end to
end, share a [lab test report](https://github.com/microsoft/data-security-team-tech-time/issues/new?template=lab-test-report.md)
to help validate it.

| Lab detail | This lab |
| --- | --- |
| Level | Intermediate |
| Lifecycle | draft |
| Last tested | Not tested in a live tenant |
| Consenting stewards | Unassigned |
| Tested environment | Not recorded; intended environment is an isolated commercial Microsoft 365 tenant and a supported Windows 11 device |
| Tested prerequisites | Not recorded; confirm the licences, roles, Windows build and client versions below before execution |
| Evidence | Not collected; Step 3 supplies an expected-versus-observed record |
| Limitations | Product execution, policy propagation, print enforcement and cleanup have not been validated; no macOS, cloud-app, USB or RDP coverage is claimed |
| Cleanup results | Not executed; Step 4 covers policy rollback, working copies and lab-only onboarding; existing SITs and labels are preserved |
| Documentation reviewed | 2026-11-19; public references below |

## By the end you will have…

- One Windows 11 test device reporting to Microsoft Purview.
- A new DLP policy scoped to one test user and one test device, using an
  existing sensitive information type (SIT) **or** sensitivity label.
- Evidence comparing simulation, enforcement and rollback.
- A cleanup inventory that distinguishes lab-created resources from existing
  security configuration.

You will use Notepad for text files or desktop Word for Word documents, and
**Microsoft Print to PDF** inside the test device.
There is no need to send data externally, attach a USB drive, enable network
discovery or copy files out of a remote session. **Creating or tuning SITs,
creating or publishing labels, and configuring auto-labeling are outside this
lab.** Bring those capabilities and their synthetic test files as prerequisites.

---
## The big picture

```text
+-------------------+    +-------------------+    +-------------------+
| Prepared files    | -> | Existing SIT      | -> | Scoped DLP policy |
| Positive +        |    | OR published      |    | Test user AND     |
| negative control  |    | file label        |    | test device       |
+-------------------+    +-------------------+    +-------------------+
                                                            |
                                                            v
+-------------------+    +-------------------+    +-------------------+
| Restore baseline  | <- | Enforce + verify  | <- | Simulate + verify |
| Remove lab-only   |    | Matching print    |    | Print allowed;    |
| changes           |    | blocked; control  |    | match recorded    |
|                   |    | still prints      |    |                   |
+-------------------+    +-------------------+    +-------------------+
```

---
## Lab steps

| # | File | What you do | Hands-on? | Duration |
| --- | --- | --- | --- | --- |
| 1 | [Step 1 — Prepare and onboard the test device](Step1-Prepare-and-Onboard.md) | Confirm existing detection prerequisites, access and device readiness | Yes: Hands-on | 15 minutes |
| 2 | [Step 2 — Create a narrowly scoped policy](Step2-Create-Scoped-Policy.md) | Select the existing SIT or label, review the policy while off, then simulate | Yes: Hands-on | 15 minutes |
| 3 | [Step 3 — Compare simulation with enforcement](Step3-Test-and-Collect-Evidence.md) | Print the prepared files, enable blocking and compare results | Yes: Hands-on | 15 minutes |
| 4 | [Step 4 — Restore and clean up](Step4-Cleanup.md) | Prove rollback and remove only lab-created resources | Yes: Hands-on | 10 minutes |

**Total active time:** 55 minutes. All active timings are estimates.
**Preparation time:** Allow roughly 45–90 minutes or more if you still need a
Windows VM, updates, Microsoft 365 Apps, test accounts or role assignments.
SIT/label setup and preparation of verified synthetic files must also be
completed separately, before the timed exercise.
**Propagation/processing waits:** Additional and excluded from active time.
Device policy status can take up to two hours to update. Activity explorer is
not real-time, and endpoint reporting has no guaranteed arrival time. Keep the
device online and use the readiness gates in each step rather than a timer alone.

---
## Prerequisites

| You need… | Why |
| --- | --- |
| Authorization for an isolated nonproduction Microsoft 365 tenant | Device onboarding is shared with Defender for Endpoint; enabling it is not just a local file operation. |
| A dedicated test user with Endpoint DLP entitlement | Microsoft 365 E5 is one supported option. An eligible base licence plus an appropriate Microsoft Purview Suite add-on is another; verify the current service description for every benefiting user. Office 365 E5 or cloud DLP access alone is not proof of Endpoint DLP entitlement. |
| A supported, patched Windows 11 device joined, hybrid joined or registered to the test tenant | Endpoint DLP needs a supported device identity, healthy Defender components and connectivity. Prefer a disposable VM, not your everyday workstation. |
| An existing SIT **or** an existing published sensitivity label | Choose one of the two detection routes below; neither is created or modified in this lab. |
| Prepared synthetic positive and negative-control files | The files must already be known to match and not match the chosen detection criterion. Do not use real sensitive content. |
| Supported, licensed Microsoft 365 Apps installed and up to date | Required by Windows onboarding guidance; the label route uses desktop Word with built-in sensitivity labeling. |
| The appropriate desktop app and Microsoft Print to PDF working inside the device | Use Notepad for `.txt` or Word for `.docx`; a local print-to-file destination avoids a physical printer and external transfers. |
| Task-specific administrative access | Use the role breakdown in Step 1; the test user should not perform ordinary file actions as an administrator. |
| A local, writable, non-synchronized working folder | Save the samples on the endpoint so they can be classified; keep them out of OneDrive and excluded paths. |
| A cost and cleanup plan | Windows, Microsoft 365 and any VM hosting require valid entitlements. This route creates no Azure resources and does not enable pay-as-you-go, Security Copilot, network DLP or full-file evidence collection. Existing subscriptions still cost money. |

**Choose one ready-to-use detection route:**

| Route | Required before starting |
| --- | --- |
| Existing SIT | A built-in or custom pattern-based SIT supported by Endpoint DLP, with its exact name, confidence level and occurrence threshold recorded. Bring synthetic `.txt` or `.docx` files already verified to match and not match at those settings. Advanced-classification setup is outside this exercise. |
| Existing sensitivity label | A file-scoped label from the **same tenant**, already published to the test user. Bring a synthetic `.docx` with that exact label applied and a control `.docx` without that label, using another permitted label if labeling is mandatory. For this print exercise, use non-encrypting test labels so encryption rights do not independently block printing. Do not weaken existing labels or policies. |

If your chosen route is not ready, complete that preparation with the information
protection owner before continuing. This lab consumes the existing detection
configuration; it does not teach its creation.

> 💡 **Why** Read [Lab Foundations](../../Lab%20Foundations/README.md) first for
> the shared safety checklist. No other completed lab is required, and no
> preconfigured demo tenant or default DLP policy is assumed. The detection
> prerequisites above are required even though there is no prerequisite lab.

> 💡 **Why** If you want the label route but have no published test label yet,
> complete [Publish and apply a sensitivity label](../../Purview%20MIP/Publish%20and%20apply%20a%20sensitivity%20label/README.md)
> first. It produces a non-encrypting, file-scoped label published to a test
> user, which this lab can consume unchanged. For the same detection applied to
> cloud workloads instead of a device, see the sibling
> [Cloud DLP policy tips across Microsoft 365](../Cloud%20DLP%20policy%20tips%20across%20Microsoft%20365/README.md) lab.

The local-script onboarding route avoids requiring Intune enrollment changes.
If the test device is already onboarded to Defender for Endpoint in this tenant,
do not onboard it again. If it belongs to another tenant, stop and prepare a
different authorized test device.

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
- Portal labels can change. If a location, scope control or required permission
  differs, use the linked current guidance and leave enforcement off until the
  difference is understood.

---
## Key references

- [Get started with Endpoint DLP](https://learn.microsoft.com/en-us/purview/endpoint-dlp-getting-started).
- [Windows device onboarding and prerequisites](https://learn.microsoft.com/en-us/purview/device-onboarding-overview).
- [Sensitivity labels in Office apps](https://learn.microsoft.com/en-us/purview/sensitivity-labels-office-apps).
- [SIT verification guidance for prerequisite preparation](https://learn.microsoft.com/en-us/purview/sit-test-a-sit).
- [Create and deploy a DLP policy](https://learn.microsoft.com/en-us/purview/dlp-create-deploy-policy).
- [Create a policy using device scoping](https://learn.microsoft.com/en-us/purview/endpoint-dlp-create-policy-device-scoping).
- [Endpoint settings, including print-to-file support](https://learn.microsoft.com/en-us/purview/dlp-configure-endpoint-settings).
- [Activity explorer and reporting delays](https://learn.microsoft.com/en-us/purview/data-classification-activity-explorer).
- [Microsoft Purview service description and licensing](https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-purview-service-description).

**Provenance:** The workflow was adapted from the contributor's local
`Endpoint DLP Lab.docx`, titled *Automatic Classification and Endpoint DLP Lab*,
reviewed on 2026-11-19. The contributor explicitly confirmed permission to adapt
that document on 2026-11-19 and requested fresh or simpler public instructions.
That confirmation is specific to this adaptation, not approval to publish other
local materials or to change the repository's release status.

| Source treatment | Record |
| --- | --- |
| Retained contribution | The original guide's prepare → onboard → configure → exercise → inspect workflow is acknowledged here. |
| Changes | Replaced demo-tenant dependencies, tenant-wide Intune assignments, default-policy edits and RDP transfer with explicit prerequisites, local-script onboarding, narrow user/device scope, local printing and audit-first verification. SITs or published file labels and prepared synthetic files are prerequisites; their creation, tuning and publishing are excluded. Added controls, waits, costs and cleanup. |
| Source assets and notices | The original document remains unchanged locally. No original prose, screenshots, scripts, tenant details or packaged assets are redistributed; the source acknowledgement is retained above. |
| New content | Instructions are newly authored using the cited public technical guidance. Learners supply synthetic files appropriate to their existing SIT or label; no source assets are bundled. Repository content and code terms remain as described in the [licensing notice](../../README.md#licensing). |
| Approval boundary | Adaptation permission does not establish product validation, peer approval or public-release approval; [governance](../../GOVERNANCE.md) still applies. |

---
> **Ready?** Start with [Step 1 — Prepare and onboard the test device](Step1-Prepare-and-Onboard.md) →
