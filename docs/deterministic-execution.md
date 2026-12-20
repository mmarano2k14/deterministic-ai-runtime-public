# Deterministic execution

[Guide index](index.md) · [Executive overview](../README.md) · [Architecture](architecture.md) · [Engineering evidence](validation-and-evidence.md) · [Live console](live-control-center.md)

**How does a graph converge when parallel steps finish out of order?**

[![Deterministic DAG](../assets/badges/deterministic-dag0.svg)](#from-definition-to-result)

[![Reading the table and the notes can overlap. Comparison depends on both results.](../assets/diagrams/dag.png)](../assets/diagrams/dag.png)

*The notes may finish first. The comparison becomes eligible only when the table is ready too. Capacity and an atomic claim still govern when it starts.*

**If the table reader disappears**, check whether its result was accepted before choosing a retry. [Recovery](resilience-and-recovery.md#recover-the-original-work) can preserve an accepted result even if its owner disappears.

A directed acyclic graph (DAG) connects operations through dependencies. Independent steps can progress concurrently. Dependent steps wait for the required state and results. The engine coordinates durable step state, atomic claims, retry, waiting, cancellation, retention, and terminal convergence.

A published run is tied to an immutable publication. Publishing a new function version does not change an existing execution's pinned code or dependencies. Required missing material produces an explicit failure rather than an implicit switch to another implementation.

Logical identities follow work across physical attempts.

| Identity | What it identifies |
| --- | --- |
| `TenantId` | The durable tenant boundary. |
| `SharedRunId` | Work accepted by shared orchestration, including work awaiting dispatch. |
| `ExecutionId` | The durable DAG execution. |
| Step within an execution | The logical operation whose claims and attempts may change while its committed result stays attached to the graph. |
| `LocalRunId` | A Runtime-local physical execution attempt. |
| `RuntimeInstanceId` | An independently selectable unit of trusted Runtime capacity. |
| Pool, host, and Pod identities | The physical placement and failure boundaries around that capacity. |
| Child relation and invocation identities | The precise delegated work, function invocation, and continuation. |
| `WaitId` | The exact versioned decision point awaiting external input. |

**A physical attempt can change while the logical execution remains the same.** This is the basis for following work through a replacement receiver without confusing it with a new business request.

## From definition to result

Graph validation resolves step names and dependencies and rejects cycles. Configuration selects handlers, context helpers and policies. Compilation binds the published pipeline to function versions, dependency material and input contracts. Pinning keeps a later deployment from changing the meaning of a running step.

For example, a parser and a metadata checker can run in parallel after a document arrives. Each worker acquires an atomic claim before starting. The merge waits for both required results and uses their declared roles even if metadata arrives first. In a sequential chain, each dependent step waits for its single predecessor.

| Event | Scheduler response |
|---|---|
| A handler reports a retryable error | Apply the error policy, timeout and remaining retry budget. |
| An owner stops renewing its lease | Check eligibility and fence stale writes. Reclaiming ownership has separate accounting from handler retries. |
| A concurrency limit binds | Defer eligible work until a step, worker or runtime slot becomes available. Distributed throttles can also protect a shared provider. |
| Control requests a pause | Keep progress at a durable boundary and check control state before advancing. |

## Retry, resume or inspect?

A transient provider timeout can consume a policy-defined retry. A worker that disappears requires an ownership check. A parent waiting for a person or a child needs its recorded wake. Each path consults the retained step state before advancing. Once a result is committed, an audit can inspect the recorded output without invoking the provider again.

## Context and integration

Resolvers combine configuration, execution input and predecessor outputs into step context. Helpers select or transform values for pluggable handlers. A retrieval-augmented generation (RAG) pipeline can fetch passages, assemble a prompt and run a model step without passing the entire corpus to every handler. The EventDriven model uses canonical events for integrations and observation hooks. Only the scheduler commits execution transitions.

The [native matrix](validation-and-evidence.md#native-adversarial-recovery-matrix) accounts for logical steps across recovery. The step inspector shows a separate example of retained state.

[![Step result retention inspector](../assets/screenshots/step-result-retention-inspector.webp)](../assets/screenshots/step-result-retention-inspector.webp)

*The selected step retains a synthetic inline result. Eviction and compaction are both marked No.*

---

Related reading · [Human review](human-in-the-loop.md) · [Persistence and replay](persistence-replay-and-audit.md)

← [Architecture](architecture.md) · [All guides](index.md) · [Governed delegation](agentic-orchestration.md) →
