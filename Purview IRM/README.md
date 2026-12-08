# Purview IRM

**Status: Two draft labs available; live product validation is not yet recorded.**

Explore insider risk scenarios with one scoped test user, privacy controls left
on, and an IRM owner's sign-off. The abbreviation is preserved as agreed; the
labs use the product name Microsoft Purview Insider Risk Management.

## Labs

| Lab | Level | Lifecycle | Active time |
| --- | --- | --- | --- |
| [Data leaks policy for a scoped test user](Data%20leaks%20policy%20for%20a%20scoped%20test%20user/README.md) | Intermediate | draft | ~55 minutes |
| [Alert triage and case investigation](Alert%20triage%20and%20case%20investigation/README.md) | Intermediate | draft | ~50 minutes |

---
## Suggested order

1. Review [Lab Foundations](../Lab%20Foundations/README.md) for authorization
   and privacy boundaries. Optionally complete
   [Cloud DLP policy tips across Microsoft 365](../Purview%20DLP/Cloud%20DLP%20policy%20tips%20across%20Microsoft%20365/README.md)
   if you want a DLP policy to act as the IRM trigger.
2. [Data leaks policy for a scoped test user](Data%20leaks%20policy%20for%20a%20scoped%20test%20user/README.md):
   prepare roles and settings, create a data leaks policy for one test user and
   generate a benign test signal.
3. [Alert triage and case investigation](Alert%20triage%20and%20case%20investigation/README.md):
   triage the resulting alert with a separate reviewer account, investigate it
   as a case, then resolve it and clean up.

The triage lab needs an alert from the policy lab, so take them in this order.

---
## Contribute

Stewards: unassigned; consent is required. Repository-wide contributions are
welcome. Use [CONTRIBUTING](../CONTRIBUTING.md) and the
[authoring example](../templates/Lab%20Authoring/README.md).
Return to [START-HERE](../START-HERE.md) or the [catalogue](../README.md#catalogue).
