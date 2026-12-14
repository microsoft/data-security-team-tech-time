# Microsoft Purview — eDiscovery case from search to export

> **Goal of this lab:** Seed synthetic mail, chat and files that carry one unique marker, find them with a scoped eDiscovery case search, review and tag them in a review set, and prove that a small export contains exactly the expected items before cleaning everything up.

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
| Tested environment | Not recorded; intended environment is an isolated commercial Microsoft 365 tenant with two licensed test users who have Exchange Online, Teams and OneDrive |
| Tested prerequisites | Not recorded; confirm the licences, eDiscovery role assignment, premium feature status and required eDiscovery apps below before execution |
| Evidence | Not collected; Step 4 supplies an expected-versus-observed record |
| Limitations | Search, statistics, review set ingestion, tagging, export and cleanup have not been validated; no hold is placed; no channel messages, guests, Copilot or other AI interaction data, non-Microsoft 365 data, pay-as-you-go, Graph API or Security Copilot coverage is claimed |
| Cleanup results | Not executed; Step 5 covers the local export, case deletion, seeded items and temporary role removal; audit records and any retention-preserved copies persist |
| Documentation reviewed | 2026-12-08; public references below |

## By the end you will have…

- A small set of synthetic emails, a Teams chat message and a OneDrive document
  that share one made-up marker, plus control items that must **not** be found.
- One eDiscovery case with the two test users as data sources and a search that
  combines a keyword, a date range and that data-source scope.
- Search statistics and a sample that you compared with your seed plan.
- A review set in which every item carries a verification tag.
- A small export, downloaded to a protected local folder and reconciled item by
  item against the seed plan, then deleted.
- A cleanup record that distinguishes what was deleted from what persists.

You will use the **eDiscovery** solution in the
[Microsoft Purview portal](https://purview.microsoft.com), Outlook on the web,
Teams and OneDrive as the test users, and PowerShell on your own workstation to
inspect the export. **Placing holds, Search and purge, Graph API automation and
tenant-wide searches are outside this lab.** Holds are explained in Step 5 so
you understand how they would change cleanup.

---
## The big picture

```text
+-------------------+    +-------------------+    +-------------------+
| Seed test content | -> | Case + search     | -> | Review set        |
| Marker items +    |    | Two test users;   |    | Copy results;     |
| control items     |    | keyword AND date  |    | tag every item    |
+-------------------+    +-------------------+    +-------------------+
                                                            |
                                                            v
+-------------------+    +-------------------+    +-------------------+
| Clean up          | <- | Verify locally    | <- | Small export      |
| Delete case,      |    | Expected versus   |    | Items + report to |
| export, seed data |    | observed items    |    | protected folder  |
+-------------------+    +-------------------+    +-------------------+
```

---
## Lab steps

| # | File | What you do | Hands-on? | Duration |
| --- | --- | --- | --- | --- |
| 1 | [Step 1 — Prepare access and seed test content](Step1-Prepare-and-Seed.md) | Assign a least-privilege eDiscovery role, choose a marker and create marker and control items | Yes: Hands-on | 12 minutes |
| 2 | [Step 2 — Create the case and search](Step2-Create-Case-and-Search.md) | Create the case, add the test users as data sources, build the query and read statistics | Yes: Hands-on | 12 minutes |
| 3 | [Step 3 — Review and tag in a review set](Step3-Review-and-Tag.md) | Copy the results into a review set, create a verification tag group and tag each item | Yes: Hands-on | 10 minutes |
| 4 | [Step 4 — Export and verify the results](Step4-Export-and-Verify.md) | Export the review set to a protected folder and reconcile it against the seed plan | Yes: Hands-on | 12 minutes |
| 5 | [Step 5 — Close out and clean up](Step5-Close-and-Clean-Up.md) | Understand holds, delete the export and case, remove seeded items and temporary access | Yes: Hands-on | 10 minutes |

**Total active time:** 56 minutes. All active timings are estimates.
**Preparation time:** Allow roughly 30–60 minutes or more if you still need test
users, licence assignments, a first sign-in to provision OneDrive, or a role
administrator to add you to the eDiscovery role group.
**Propagation/processing waits:** Additional and excluded from active time.
New content must be indexed before a search can find it, so plan a break between
Step 1 and Step 2. Statistics, adding to a review set and export each run as a
background process that you track in **Process manager**; their duration depends
on service load. Use the readiness gates in each step rather than a timer alone.

---
## Prerequisites

| You need… | Why |
| --- | --- |
| Written authorization for an isolated nonproduction Microsoft 365 tenant | eDiscovery reads mailbox, chat and file content. Even with synthetic data, searching and exporting are privileged actions that need an approver and a named owner. |
| Two dedicated test users, `<test-user-1>` and `<test-user-2>` in `<tenant>.onmicrosoft.com`, each with a mailbox, Teams and OneDrive | They create the marker and control items and become the case's data sources. Sign in once as each user so OneDrive is provisioned before you search it. |
| Licences that include premium eDiscovery features for the test users | Review sets and tagging are premium features. Microsoft 365 E5, Office 365 E5, the Microsoft Purview Suite and the Microsoft 365 E5 eDiscovery and Audit add-on are among the plans the service description lists for eDiscovery (premium); E3 plans alone are not. Verify every benefiting user against the current service description. |
| A separate operator account, `<your-handle>`, with a Microsoft 365 E3 or E5 licence | Exporting content requires an E3 or E5 licence on the person who exports it; SharePoint and OneDrive items also need a SharePoint E3 licence on that account. Never use a test user as the operator. |
| A role administrator in **Organization Management** or with **Role Management** | Only they can add the operator to the **eDiscovery Manager** subgroup in Step 1 and remove it in Step 5. |
| Premium eDiscovery features and the required eDiscovery apps enabled in the tenant | Ask the tenant administrator to confirm the app checks in the Get started article. You do not change tenant settings in this lab. |
| A managed, encrypted Windows workstation with space for a new, non-synchronized folder | Step 4 creates a separate folder for each run. Record its full path; Step 5 removes only that run's export. Never use OneDrive, a shared drive or a repository. |
| A cost and cleanup plan | The lab uses only Microsoft 365 mail, Teams and OneDrive data, which the billing article lists as included in eDiscovery subscriptions. Do not enable pay-as-you-go billing, Security Copilot, Graph API exports or tag templates (preview). Existing subscriptions still cost money. |

Licensing guidance differs slightly between articles. The permissions article
says the users whose data you analyze with premium features need an E5 licence
or an eligible add-on, while case members do not. The service description says
both the user whose data is analyzed and the administrator doing the analysis
need the appropriate licence or add-on. Follow the stricter reading and confirm
with your licensing owner.

> 💡 **Why** Read [Lab Foundations](../../Lab%20Foundations/README.md) first for
> the shared safety checklist. It covers the isolated tenant, test identities
> and evidence handling that this lab assumes. No preconfigured demo tenant,
> demo mailboxes or existing case is assumed.

> 💡 **Why** Complete [Audit search for an investigation](../../Purview%20Audit/Audit%20search%20for%20an%20investigation/README.md)
> first if you can. It is recommended, not required. Audit establishes **who did
> what and when**; eDiscovery then collects **the content itself**. Knowing the
> audit trail first keeps an investigation's search narrow, and the same audit
> log later records your own eDiscovery actions.

---
## How to use this guide

- Follow the five steps in order. **Expected** results are hypotheses to check,
  not pre-filled test evidence.
- 💡 **Why** explains a design choice.
- ⚠️ **Watch out** identifies a safety boundary or common failure.
- 🔍 **Prove it to yourself** names the evidence to collect.
- Tick the ✅ checklists only after observing the result. Keep the marker,
  real identifiers, process reports and screenshots in your approved private
  evidence location; publish only a sanitized summary.
- Treat the export like real evidence even though it is synthetic. Practicing
  the protected handling is part of the exercise.
- Portal labels can change. If a tab, option or permission differs, use the
  linked current guidance rather than widening the scope.

---
## Key references

- [Learn about eDiscovery](https://learn.microsoft.com/en-us/purview/edisc).
- [Get started with eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-get-started).
- [Assign permissions in eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-permissions).
- [Create and manage cases](https://learn.microsoft.com/en-us/purview/edisc-cases-manage).
- [Create a search for a case](https://learn.microsoft.com/en-us/purview/edisc-search-query).
- [Add search results to a review set](https://learn.microsoft.com/en-us/purview/edisc-search-add-to-review-set).
- [Export items from a review set](https://learn.microsoft.com/en-us/purview/edisc-review-set-export).
- [Limits in eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-ref-limits).
- [eDiscovery billing](https://learn.microsoft.com/en-us/purview/edisc-billing).
- [Microsoft Purview service description and licensing](https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-purview-service-description).

**Provenance:** The workflow was adapted from two of the contributor's local
sources: `Microsoft Purview eDiscovery (Premium).docx`, titled *Microsoft
Purview eDiscovery (Premium) Demo Guide* (October 2023), and
`eDiscovery-playbook.md`, titled *eDiscovery playbook for agent use cases*. Both
were reviewed on 2026-12-08. The contributor explicitly confirmed permission to
adapt their workflow on 2026-12-08. That confirmation is specific to this
adaptation, not approval to publish other local materials or to change the
repository's release status.

| Source treatment | Record |
| --- | --- |
| Retained contribution | The demo guide's case → data sources → search → review set → tag → export sequence, and the playbook's emphasis on scoping before collecting, are acknowledged here. |
| Changes | Rebuilt for the current eDiscovery experience in the Microsoft Purview portal: statistics instead of collections, data sources at case level, processes instead of jobs and the unified export flow. Replaced demo personas, demo mailbox content, hold notifications, non-Microsoft 365 data uploads and storage transfer steps with two test users, a unique synthetic marker, control items and local verification. Holds are explained but not placed. Added least-privilege roles, waits, an expected-versus-observed record, protected data handling and cleanup. |
| Source assets and notices | The original documents remain unchanged locally. No original prose, screenshots, scripts, tenant details, demo personas or packaged assets are redistributed; the source acknowledgement is retained above. |
| New content | Instructions are newly authored using the cited public technical guidance. Learners create their own synthetic content; no source assets are bundled. Repository content and code terms remain as described in the [licensing notice](../../README.md#licensing). |
| Approval boundary | Adaptation permission does not establish product validation, peer approval or public-release approval; [governance](../../GOVERNANCE.md) still applies. |

---
> **Ready?** Start with [Step 1 — Prepare access and seed test content](Step1-Prepare-and-Seed.md) →
