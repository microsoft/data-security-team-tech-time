# Lab Foundations

**Status: Shared preparation guidance. This area has no labs of its own.**

This additional area supports all thirteen modules. It is not a product module
or a deployable environment. Product-specific prerequisites belong in each lab.

## Preparation checklist

| Prepare | Why it matters |
| --- | --- |
| Written authorization for an isolated nonproduction environment | Prevent accidental changes to production or someone else's resources. |
| Current licences and least-privilege roles for each exercise | Avoid assuming broad admin access or entitlements. |
| Synthetic documents and messages | Real customer, employee and investigation data must stay out of labs. |
| Dedicated test identities and scoped access | Keep activity attributable without exposing real identities in evidence. |
| Supported, patched test endpoints and clients | Record versions and enrollment state rather than guessing prerequisites. |
| Baseline configuration and a cleanup inventory | Know exactly what to restore, remove or retain before making changes. |
| Cost estimate, spending controls and teardown plan | Avoid ongoing charges from resources, subscriptions or retained artifacts. |
| Preparation, active and propagation time estimates | Help learners distinguish a slow service from a failed exercise. |

Use safe simulation or audit-first modes only when supported and verified.
Never assume retention or records changes are reversible. If cleanup cannot be
demonstrated safely, redesign the exercise rather than conceal the limitation.

---
## Synthetic fixture conventions

Use `corp.contoso.com`, `<tenant>.onmicrosoft.com`, `<your-handle>`,
`<workspaceId>` and `<DC_PRIVATE_IP>` as placeholders, not real environment
details. Documentation IPs must use RFC5737 ranges; ASNs must use RFC6996 private
ranges. Do not include real tenant identifiers, hostnames, customer names,
credentials, internal screenshots or contact lists.

Create `screenshots/`, `sample-data/` or `template-repo/` only when an exercise
has actual referenced assets. Keep proof and provenance portable within each lab.
Never link or commit private source working folders.

---
## Labs

| Lab | Level | Lifecycle | Active time |
| --- | --- | --- | --- |
| None yet | Not assigned | Planned shared area | Not estimated |

---
## Suggested order

After completing the preparation checklist, choose a starting lab from the
[recommended build order](../START-HERE.md). These draft labs need no earlier
lab, although each still lists its own licensing, role and fixture prerequisites:

- [Publish and apply a sensitivity label](../Purview%20MIP/Publish%20and%20apply%20a%20sensitivity%20label/README.md): a first hands-on result in Word. Allow up to 24 hours for policy delivery.
- [Data risk assessment with DSPM](../Purview%20DSPM/Data%20risk%20assessment%20with%20DSPM/README.md): choose this first if you want to assess exposure; its two service waits total at least four days.
- [Cloud DLP policy tips across Microsoft 365](../Purview%20DLP/Cloud%20DLP%20policy%20tips%20across%20Microsoft%20365/README.md) and
  [Endpoint DLP from audit to block](../Purview%20DLP/Endpoint%20DLP%20from%20audit%20to%20block/README.md): simulate before you enforce.
- [Audit search for an investigation](../Purview%20Audit/Audit%20search%20for%20an%20investigation/README.md): find and interpret your own test activity.
- [Retention policy with a safe test scope](../Purview%20DLM/Retention%20policy%20with%20a%20safe%20test%20scope/README.md): practise lifecycle controls on disposable content.

This page does not provision tenants, devices, labels, SITs or test users.
Future foundational labs should document reciprocal links to consuming labs
without implying that every product requires the same preparation.

---
## Contribute

Stewards: unassigned; consent is required. Read
[CONTRIBUTING](../CONTRIBUTING.md), use the
[authoring example](../templates/Lab%20Authoring/README.md), and return to
[START-HERE](../START-HERE.md) or the [catalogue](../README.md#catalogue).
