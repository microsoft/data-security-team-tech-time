# Microsoft Purview — Alert triage and case investigation

> **Goal of this lab:** Take one existing Insider Risk Management test alert about a dedicated test user, triage it with least-privilege access and pseudonymized usernames, confirm it into a case, investigate and resolve that case, and record honest evidence and cleanup.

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
| Tested environment | Not recorded; intended environment is an isolated commercial Microsoft 365 tenant where a narrowly scoped Insider Risk Management test policy has already produced one alert about a dedicated test user |
| Tested prerequisites | Not recorded; confirm the licences, role groups, privacy setting and prerequisite test alert below before execution |
| Evidence | Not collected; Step 4 supplies an expected-versus-observed record |
| Limitations | Alert views, triage actions, case creation, Content explorer population and case resolution have not been validated; no HR connector, departing-user, forensic evidence, eDiscovery escalation, Microsoft Defender or Triage Agent execution is claimed |
| Cleanup results | Not executed; Step 4 resolves the lab case and removes temporary role-group membership; alert and case history, notes and audit records persist under service retention; the test policy is removed by the prerequisite lab's cleanup |
| Documentation reviewed | 2026-12-08; public references below |

## By the end you will have…

- A dedicated reviewer account with temporary, least-privilege Insider Risk
  Management role-group membership, with anonymized usernames left on.
- A structured triage note for one test alert about `<test-user-1>`: what
  happened, which indicator fired, whether it was expected, your decision and
  its justification.
- A confirmed alert and one lab case, investigated tab by tab, with a case
  note that records your reasoning.
- A resolved case, an expected-versus-observed record and a cleanup inventory
  that is honest about what persists.

You will work only in the Microsoft Purview portal, on an alert that a scoped
test policy already produced. **Creating or tuning policies, HR connectors,
departing-user and data-theft scenarios, forensic evidence, eDiscovery
escalation and Microsoft Defender configuration are outside this lab.**
Optional case actions are explained so you know when to use them, but the timed
path does not run them against any person.

---
## The big picture

```text
+---------------------+    +---------------------+    +---------------------+
| Prerequisite alert  |    | Reviewer access     |    | Triage the alert    |
| Scoped test policy  | -> | Least privilege;    | -> | Read, write a note, |
| for <test-user-1>   |    | pseudonyms stay on  |    | then decide         |
+---------------------+    +---------------------+    +---------------------+
                                                                 |
                                                                 v
+---------------------+    +---------------------+    +---------------------+
| Clean up access     |    | Resolve the case    |    | Create the case     |
| Remove roles, then  | <- | Resolve as Benign;  | <- | Confirm the alert;  |
| policy lab cleanup  |    | record evidence     |    | review tabs, notes  |
+---------------------+    +---------------------+    +---------------------+
```

---
## Lab steps

| # | File | What you do | Hands-on? | Duration |
| --- | --- | --- | --- | --- |
| 1 | [Step 1 — Prepare least-privilege review access](Step1-Prepare-Review-Access.md) | Confirm the test alert exists, assign a temporary reviewer role group and check pseudonymization | Yes: Hands-on | 10 minutes |
| 2 | [Step 2 — Triage the test alert](Step2-Triage-The-Alert.md) | Read the alert, review its activity and write a structured triage note and decision | Yes: Hands-on | 15 minutes |
| 3 | [Step 3 — Confirm the alert and investigate the case](Step3-Investigate-The-Case.md) | Create a lab case, walk through its tabs, add a case note and learn the optional actions | Yes: Hands-on | 15 minutes |
| 4 | [Step 4 — Resolve the case and clean up](Step4-Resolve-And-Clean-Up.md) | Resolve the case, record evidence, remove temporary access and hand back to the policy lab | Yes: Hands-on | 10 minutes |

**Total active time:** 50 minutes. All active timings are estimates.
**Preparation time:** Complete the prerequisite policy lab first, including its
own waits for activity to be scored and an alert to appear; that can take far
longer than this lab. Allow another 15–30 minutes if you still need a dedicated
reviewer account, licence assignment or a role-group administrator.
**Propagation/processing waits:** Additional and excluded from active time.
Microsoft Learn states that role-group permissions can take up to 30 minutes to
apply, and that Content explorer usually takes about an hour to populate for a
new case. Alert generation is not real-time, and an untriaged alert's severity
can change over time. Use the readiness gates in each step rather than a timer.

---
## Prerequisites

| You need… | Why |
| --- | --- |
| Authorization for an isolated nonproduction Microsoft 365 tenant | Insider risk reviewers see user activity and, in cases, copies of content. If the tenant holds any real Insider Risk Management alerts or cases, stop: reviewer role groups grant access to them too. |
| One existing alert with **Needs review** status about `<test-user-1>` | This lab consumes an alert; it never generates one. If no alert exists, stop and finish the prerequisite policy lab. Do not fabricate activity or involve real users. |
| The prerequisite policy's name and what the test user did | The username is pseudonymized, so you identify the alert by policy, time and activity, then compare what you expected with what you observe. |
| Insider Risk Management entitlement for the test user and the reviewer | The Microsoft Purview service description lists Insider Risk Management as included in plans such as Microsoft 365 E5/A5/G5 and Microsoft Purview Suite, and counts both users with a Purview role and users whose activity is monitored as benefiting users. Verify the current description; do not assume trial or partial licences cover this. |
| A dedicated reviewer account, `<irm-reviewer>@<tenant>.onmicrosoft.com` | It must not be the test user and should not be a Global Administrator. Separating the reviewer from the monitored user keeps the exercise honest and least-privilege. |
| A role-group administrator for temporary membership | Step 1 adds the reviewer to one Insider Risk Management role group for the lab only; Step 4 removes it. |
| The privacy setting **Show anonymized versions of usernames** left on | Users are pseudonymized by default. Changing the privacy setting is outside this lab and affects every alert and case in the tenant. |
| A private evidence location | Triage notes, alert and case IDs and timestamps belong in your approved private record. Publish only a sanitized summary; never commit raw exports or screenshots. |
| A cost and cleanup plan | The timed path creates no Azure resources and does not enable pay-as-you-go features, Security Copilot agents, forensic evidence or eDiscovery cases. The optional Triage Agent in Step 3 consumes Security Compute Units and is never required. Existing subscriptions still cost money. |

> 💡 **Why** Read [Lab Foundations](../../Lab%20Foundations/README.md) first for
> the shared safety checklist: authorized tenant, dedicated test identities,
> synthetic data, least privilege and an honest cleanup record.

> 💡 **Why** The recommended way to obtain the prerequisite alert is the
> [Data leaks policy for a scoped test user](../../Purview%20IRM/Data%20leaks%20policy%20for%20a%20scoped%20test%20user/README.md)
> lab. It scopes one policy to one test user, so any alert from that policy can
> only be about synthetic activity. Leave its cleanup until you finish here;
> Step 4 sends you back to it.

The reviewer works only with the alert produced by that scoped policy. If the
alerts queue shows other policies or users, do not open them. Insider risk
review is privacy-sensitive even in a test tenant.

---
## How to use this guide

- Follow the four steps in order. **Expected** results are hypotheses to check,
  not pre-filled test evidence.
- 💡 **Why** explains a design choice.
- ⚠️ **Watch out** identifies a safety boundary or common failure.
- 🔍 **Prove it to yourself** names the evidence to collect.
- Tick the ✅ checklists only after observing the result. Keep real
  identifiers, portal exports and screenshots in your approved private evidence
  location; publish only a sanitized summary.
- Alert and case notes are permanent and can't be edited or deleted. Write
  only synthetic, professional text in them.
- Portal labels change, and several alert features are in preview. If a
  navigation item, tab or action differs, use the linked current guidance and
  record the difference instead of guessing.

---
## Key references

- [Investigate Insider Risk Management alerts](https://learn.microsoft.com/en-us/purview/insider-risk-management-activities).
- [Manage Insider Risk Management cases](https://learn.microsoft.com/en-us/purview/insider-risk-management-cases).
- [Assign permissions in Insider Risk Management](https://learn.microsoft.com/en-us/purview/insider-risk-management-permissions).
- [Manage username privacy](https://learn.microsoft.com/en-us/purview/insider-risk-management-settings-privacy).
- [Review data with the Insider Risk Management Content explorer](https://learn.microsoft.com/en-us/purview/insider-risk-management-content-explorer).
- [Create notice templates](https://learn.microsoft.com/en-us/purview/insider-risk-management-notices).
- [Get started with Insider Risk Management](https://learn.microsoft.com/en-us/purview/insider-risk-management-configure).
- [Get started with the Triage Agent in Insider Risk Management](https://learn.microsoft.com/en-us/purview/copilot-in-purview-triage-irm-agent-get-started).
- [Investigate insider risk alerts in the Microsoft Defender portal](https://learn.microsoft.com/en-us/defender-xdr/irm-investigate-alerts-defender).
- [Microsoft Purview service description and licensing](https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-purview-service-description).

**Provenance:** The workflow was adapted from the contributor's local
`Insider Risk Management Demo Guide_02_01_2023_V1.3.docx`, titled *Microsoft
Purview Insider Risk Management Demo Guide* (its alerts and cases sections),
and the contributor's local notes titled *Insider Risk Management —
New Features Demo Notes*, both reviewed on 2026-12-08. The contributor
explicitly confirmed permission to adapt those documents' workflow on
2026-12-08. That confirmation is specific to this adaptation, not approval to
publish other local materials or to change the repository's release status.

| Source treatment | Record |
| --- | --- |
| Retained contribution | The original guide's open alert → review activity → confirm and create case → investigate tabs → resolve workflow, and the notes' emphasis on triage aids such as content preview and the Triage Agent, are acknowledged here. |
| Changes | Replaced demo-tenant personas, preloaded scenarios and broad administrator access with one scoped test alert, a dedicated reviewer account, temporary least-privilege role groups and pseudonymized usernames. Case actions that reach people or create other resources are explained, not executed. The retiring data risk graph is excluded. Added a structured triage note, evidence, waits and honest cleanup. |
| Source assets and notices | The original documents remain unchanged locally. No original prose, screenshots, scripts, tenant details, persona names or packaged assets are redistributed; the source acknowledgement is retained above. |
| New content | Instructions are newly authored using the cited public technical guidance. The learner supplies an alert produced by their own scoped test policy; no source assets are bundled. Repository content and code terms remain as described in the [licensing notice](../../README.md#licensing). |
| Approval boundary | Adaptation permission does not establish product validation, peer approval or public-release approval; [governance](../../GOVERNANCE.md) still applies. |

---
> **Ready?** Start with [Step 1 — Prepare least-privilege review access](Step1-Prepare-Review-Access.md) →
