# Persistence and replay

[Guide index](index.md) · [Executive overview](../README.md) · [Architecture](architecture.md) · [Engineering evidence](validation-and-evidence.md) · [Live console](live-control-center.md)

**Can an auditor check the result without calling the model again?**

[![Replay & Audit](../assets/badges/replay-audit0.svg)](#what-replay-checks)

[![A recorded model response and snapshot support replay without another invocation.](../assets/diagrams/replay.png)](../assets/diagrams/replay.png)

*The upper sequence includes the call. The lower sequence can check agreement only when the required evidence survives retention.*

**Three questions, three operations.** Read a journal to find the accepted result. Replay the retained root to check how it reached its terminal state. Submit new work only when a fresh answer is intended. A new call can produce a different answer or repeat an external effect.

Recovery continues interrupted work. Replay examines retained execution state and the decisions and results that led to it.

The public replay path validates an existing authorized published root. It does not create another mission. In the qualified audit paths, recorded model outputs and tool results are reused without new discovery, worker dispatch, or repetition of the recorded external action.

## What replay checks

Retained evidence can include the terminal snapshot, deterministic fingerprint, DAG and step state, payload references, publication pins, child relations, invocation outcomes, and causal records. Governed recursive replay additionally checks retained expansion waves, their order, inherited limits, and descendant results.

This makes replay useful after normal completion and after recovery. It can test whether the retained execution is internally consistent without asking the model to reproduce its original answer.

**Replay readiness** reports the observed structural readiness of retained replay evidence. This bounded read cannot verify every external artifact byte, repair missing evidence, or guarantee future readiness. Native snapshot restoration is a separate Runtime control operation.

## What survives hot-state eviction

Active scheduling uses hot state. A retention policy can keep small results inline, compact eligible material or externalize a payload while preserving a reference. Retained snapshots support reconstruction after hot data expires. Readers must distinguish a missing projection from a recorded empty result.

1. Resolve the authorized terminal root and its immutable definition.
2. Check that the retained steps, child relations, inputs and publication versions support the requested replay.
3. Reconstruct the recorded path and compare the fingerprint and terminal state. For dynamic branches, compare the order and content of recorded expansion waves.
4. Report agreement or the evidence gap. A replay result describes the retained execution.

## When a tool may already have acted

The Invocation Journal distinguishes preparation, lease, accepted result and application. A lease alone cannot establish that a worker started. An accepted result can still need a continuation. Outbound MCP effect evidence records dispatch and confirmation separately. Reuse a confirmed outcome. Reconcile an uncertain outcome against the external system before deciding on further action.

The governed uncertain-effect case counted one call to a loopback tool across logical retry and replay. That witness cannot guarantee exactly-once behavior for arbitrary business systems. The [native matrix](validation-and-evidence.md) separately records 1,296 parent replay proofs.

---

Related reading · [Crash recovery](resilience-and-recovery.md) · [Observability and forensics](observability-and-forensics.md)

← [Governance and tenant isolation](governance-and-tenant-isolation.md) · [All guides](index.md) · [Observability and forensics](observability-and-forensics.md) →
