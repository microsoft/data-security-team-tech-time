# Purview DLP

**Status: Two draft labs available; live product validation is not yet recorded.**

Explore policy-driven protection of synthetic data in authorized test workloads.
Each lab simulates before it enforces and proves rollback, so you can see the
effect of a rule before it affects anyone.

## Labs

| Lab | Level | Lifecycle | Active time |
| --- | --- | --- | --- |
| [Cloud DLP policy tips across Microsoft 365](Cloud%20DLP%20policy%20tips%20across%20Microsoft%20365/README.md) | Intermediate | draft | ~58 minutes |
| [Endpoint DLP from audit to block](Endpoint%20DLP%20from%20audit%20to%20block/README.md) | Intermediate | draft | ~55 minutes |

---
## Suggested order

1. Review [Lab Foundations](../Lab%20Foundations/README.md) for authorization,
   synthetic data and cleanup preparation. Optionally run
   [Data risk assessment with DSPM](../Purview%20DSPM/Data%20risk%20assessment%20with%20DSPM/README.md)
   first to see where sensitive data is exposed.
2. Work through [Cloud DLP policy tips across Microsoft 365](Cloud%20DLP%20policy%20tips%20across%20Microsoft%20365/README.md):
   bring an existing SIT and verified synthetic content, simulate one policy
   across Exchange, SharePoint, OneDrive and Teams, enforce it with policy tips
   for two test users, then roll back. No device is needed.
3. Work through [Endpoint DLP from audit to block](Endpoint%20DLP%20from%20audit%20to%20block/README.md):
   bring an existing SIT or published file label and prepared synthetic files,
   onboard a test device, simulate a narrowly scoped print rule, compare
   enforcement and prove rollback. Classification and label setup are prerequisites,
   not exercises in this lab.

Either DLP lab can be taken alone. To continue, the cloud lab links forward to
the [IRM data leaks policy](../Purview%20IRM/Data%20leaks%20policy%20for%20a%20scoped%20test%20user/README.md)
(DLP as a trigger) and the [Audit search](../Purview%20Audit/Audit%20search%20for%20an%20investigation/README.md) lab.

---
## Contribute

Stewards: unassigned; consent is required. Repository-wide contributions are
welcome. Use [CONTRIBUTING](../CONTRIBUTING.md) and the
[authoring example](../templates/Lab%20Authoring/README.md).
Return to [START-HERE](../START-HERE.md) or the [catalogue](../README.md#catalogue).
