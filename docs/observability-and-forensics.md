# Observability and forensics

[Guide index](index.md) · [Executive overview](../README.md) · [Architecture](architecture.md) · [Engineering evidence](validation-and-evidence.md) · [Live console](live-control-center.md)

**Which records explain a change of owner?**

[![Durable Trace](../assets/badges/durable-trace0.svg)](#evidence-has-several-complementary-views)

[![Correlate the dispatch for the shared run with decisions on the execution and the receiver observed for each attempt.](../assets/diagrams/forensics.png)](../assets/diagrams/forensics.png)

*Start with the dispatch record. Match the decision to the exact receiver incarnation, then check the recovery outcome independently.*

**A replacement appears in the registry.** This establishes membership at an observation time. To show that the report resumed, find the transfer for the original execution and its next accepted step. [Compare the recovery view](live-control-center.md#shared-work-and-recovery).

A shared request can pass through several physical receivers. Start from the durable execution, follow its parent and child relations, then identify the receiver incarnation that held authority at each transition.

## Evidence has several complementary views

| View | Question it helps answer |
| --- | --- |
| **Decision Ledger** | Which execution and control decisions were recorded? |
| **Runtime Lifecycle Journal** | Which hosts, Pods, instances, and placements existed over time? |
| **Recovery Forensics** | Which work was affected, how was it transferred, and what completed? |
| **Trace and execution evidence** | How do operations, results, and events relate causally? |
| **Snapshots and fingerprints** | Does retained terminal state satisfy the replay checks? |

Public replay remains addressed to the published root. Descendants can be inspected through their authorized observation, result, and tree surfaces. The richer governed evidence does not imply unrestricted replay of arbitrary native child IDs.

## Construct an incident timeline

- Start with the SharedRun admission and exact dispatch. Match the local attempt to its recorded runtime incarnation.
- Use the **Runtime Pool Failure Journal** to establish which member or parent boundary failed. The **Runtime Lifecycle Journal** supplies membership history.
- Compare the **Decision Ledger** with **Durable Trace** events for claims, steps and continuations. The **Invocation Journal** distinguishes an accepted worker result from application to the DAG.
- Read Recovery Forensics for the affected inventory, successor and final outcome. Check the retained snapshot and replay result independently.

A chart samples activity. An event stream can prompt a fresh read. Neither grants ownership. A timestamp sort across sources is useful for investigation, but causal links and receipts establish which transition consumed which result.

## Follow one incident without mixing tenants

A recovery investigation can start through an authorized MCP read or the Console. Select the failed receiver and the affected tenant. Compare the in-flight and local queue inventories with the replacement’s receipts, then check that unaffected tenant work stayed outside the transfer. The process-host recovery exercise included this check.

The historical DAG and a current registry entry can refer to different physical owners. Keep their observation times attached when presenting the sequence to an operator.

## Verify an export

With signing enabled, the administration service rebuilds an authorized incident export from retained evidence and signs its digest. Verification checks content integrity and the publisher signature against trusted key material. Key rotation preserves the ability to verify historical bundles. A valid signature cannot fill a gap in source coverage.

[![Decision ledger durable trace](../assets/screenshots/decision-ledger-durable-trace.webp)](../assets/screenshots/decision-ledger-durable-trace.webp)

*The evidence view reports separate ledger, trace, lifecycle and forensic coverage. A chronological list alone cannot prove causation.*

---

Related reading · [Crash recovery](resilience-and-recovery.md) · [Live Control Center](live-control-center.md)

← [Persistence and replay](persistence-replay-and-audit.md) · [All guides](index.md) · [Live Control Center](live-control-center.md) →
