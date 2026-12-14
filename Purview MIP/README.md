# Purview MIP

**Status: Two draft labs available; live product validation is not yet recorded.**

Explore classification and sensitivity labelling with synthetic documents:
create and publish a test-only label, then let an auto-labeling policy apply it
in SharePoint, simulating before you enforce.

## Labs

| Lab | Level | Lifecycle | Active time |
| --- | --- | --- | --- |
| [Publish and apply a sensitivity label](Publish%20and%20apply%20a%20sensitivity%20label/README.md) | Beginner | draft | ~50 minutes |
| [SharePoint auto-labeling from simulation to enforcement](SharePoint%20auto-labeling%20from%20simulation%20to%20enforcement/README.md) | Intermediate | draft | ~55 minutes |

---
## Suggested order

1. Review [Lab Foundations](../Lab%20Foundations/README.md) for shared
   preparation. Optionally run
   [Data risk assessment with DSPM](../Purview%20DSPM/Data%20risk%20assessment%20with%20DSPM/README.md)
   first to decide what is worth labelling.
2. [Publish and apply a sensitivity label](Publish%20and%20apply%20a%20sensitivity%20label/README.md):
   create one files-only, non-encrypting lab label, publish it to one test user
   and prove it in desktop Word beside an unlabeled control.
3. [SharePoint auto-labeling from simulation to enforcement](SharePoint%20auto-labeling%20from%20simulation%20to%20enforcement/README.md):
   reuse that label with an existing SIT, simulate an auto-labeling policy on one
   test site, then turn it on and verify the labeled files.

The published label also satisfies the label route of
[Endpoint DLP from audit to block](../Purview%20DLP/Endpoint%20DLP%20from%20audit%20to%20block/README.md).

---
## Contribute

Stewards: unassigned; consent is required. Repository-wide contributions are
welcome. Use [CONTRIBUTING](../CONTRIBUTING.md) and the
[authoring example](../templates/Lab%20Authoring/README.md).
Return to [START-HERE](../START-HERE.md) or the [catalogue](../README.md#catalogue).
