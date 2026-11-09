# Start here

**There are no real labs yet.** Choose a planned topic to help shape the
curriculum, not to deploy an exercise. No product dependency or licensing
entitlement is implied by catalogue order.

## For learners

Read [Lab Foundations](Lab%20Foundations/README.md) before selecting future
exercises. Use only an authorized, isolated nonproduction environment. A lab
marked draft is not known to work; even validated labs must be checked against
your current licensing, roles, environment, costs, and test date.

---
## Provisional phases

These are planning groups, not required prerequisites. Move topics when actual
lab evidence supports a better sequence.

| Phase | Intended focus | Planned indexes | Availability |
| --- | --- | --- | --- |
| Prepare | Safe environment and synthetic fixtures | [Lab Foundations](Lab%20Foundations/README.md) | Guidance only |
| Explore posture | Assess data exposure and prioritize risk reduction | [Purview DSPM](Purview%20DSPM/README.md) | No labs |
| Explore protection | Investigate protection scenarios | [Purview DLP](Purview%20DLP/README.md), [Purview MIP](Purview%20MIP/README.md), [Purview IRM](Purview%20IRM/README.md) | No labs |
| Explore information lifecycle | Investigate lifecycle and records scenarios | [Purview DLM](Purview%20DLM/README.md), [Purview Records Management](Purview%20Records%20Management/README.md) | No labs |
| Explore investigation and oversight | Investigate evidence and review scenarios | [Purview eDiscovery](Purview%20eDiscovery/README.md), [Purview Communication Compliance](Purview%20Communication%20Compliance/README.md), [Purview Audit](Purview%20Audit/README.md), [Compliance Management](Compliance%20Management/README.md) | No labs |
| Explore emerging scenarios | Confirm terminology and supported capabilities first | [Agent 365 and Secure AI](Agent%20365%20and%20Secure%20AI/README.md), [Purview DSI](Purview%20DSI/README.md) | No labs |
| Connect | Reuse module exercises by linking | [End to End Use Cases](End%20to%20End%20Use%20Cases/README.md) | No labs |

---
## Planning map

This map groups planning work only. Dotted arrows are recommended preparation;
there are currently **no asserted required product dependencies**. For real labs,
add a node and an edge here: solid arrows mean evidence-backed required
prerequisites, dotted arrows mean recommended preparation. A lab without incoming
lab dependencies connects from the entry node and uses the `standalone` class.
Record reciprocal links in both affected labs.

```mermaid
flowchart TD
    foundations["Lab Foundations: guidance only"]
    dspm["Purview DSPM: planned"]
    protection["Protection topics: planned"]
    lifecycle["Lifecycle topics: planned"]
    oversight["Investigation and oversight: planned"]
    emerging["Emerging scenarios: planned"]
    connected["End to End Use Cases: planned"]
    entry["Standalone lab entry: none yet"]
    click dspm "Purview%20DSPM/README.md"
    foundations -.-> dspm
    foundations -.-> protection
    foundations -.-> lifecycle
    foundations -.-> oversight
    foundations -.-> emerging
    foundations -.-> connected
    classDef standalone fill:#eef,stroke:#446
    class entry standalone
```

---
## For contributors

Contribute across the repository; modules are not ownership silos.

1. Open a lab proposal using the issue template. Confirm scope and safe access.
2. Read [CONTRIBUTING](CONTRIBUTING.md), then copy the
   [authoring example](templates/Lab%20Authoring/README.md) into a module.
3. Replace every author instruction and example outcome. Leave the lab draft
   until a real authorized test establishes its evidence and cleanup results.
4. Update the root catalogue's availability, root lab ToC and tree, module lab
   table and suggested order, this phase table, and the map together.
5. Follow the [contribution walkthrough](CONTRIBUTING.md#the-contribution-process):
   run `python tools/validate_content.py`, inspect the changes, and open a
   **pull request (PR)** to propose them for review before merging into `main`.
   One qualified authorized peer other than the author must approve.

Prerequisite and next-step links must work in both directions. End-to-end labs
link to existing module steps rather than copying their instructions.

---
## What is safe to contribute now

Original proposals, synthetic fixtures, and authoring improvements are welcome.
Do not upload source exports, private review links, real identities, customer
material, or screenshots from internal environments. Resolve reuse rights and
publication approval before importing any existing source.
