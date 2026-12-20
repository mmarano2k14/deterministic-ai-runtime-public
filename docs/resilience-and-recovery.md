# Crash recovery

[Guide index](index.md) · [Executive overview](../README.md) · [Architecture](architecture.md) · [Engineering evidence](validation-and-evidence.md) · [Live console](live-control-center.md)

**Which work resumes when its owner disappears?**

[![Crash Recovery](../assets/badges/crash-recovery0.svg)](#recover-the-original-work)

[![The execution ID stays fixed as authority passes from A to B. A late reply from A cannot advance the graph.](../assets/diagrams/recovery.png)](../assets/diagrams/recovery.png)

*Look for a change in owner alongside an unchanged execution ID. The successor checks accepted work before claiming what remains.*

**Suppose the report was approved just before failure.** Keep the recorded decision. If a publication request may already have reached an external system, [reconcile its effect](persistence-replay-and-audit.md#when-a-tool-may-already-have-acted) before sending another. The [process-kill checks](validation-and-evidence.md#native-adversarial-recovery-matrix) measure identity continuity.

Crash recovery is organized around durable work and exact failure scope. The system must distinguish a failed physical receiver from the execution it was carrying, and identify which other work was never affected.

## Recover the original work

For an in-flight DAG, recovery retains the original `ExecutionId` while physical placement or the local attempt can change. The local-queue case starts earlier. Shared admission succeeded, but the receiver disappeared before a DAG began. Recovery preserves the `SharedRunId`, clears the failed placement and selects eligible capacity. The replacement starts a new `ExecutionId` because no prior execution existed.

> [!NOTE]
> Start an investigation with the shared receipt. Use the execution ID to check continuity only after the DAG has started. The [Docker SDK matrix](validation-and-evidence.md#hosted-execution) exercised both paths.

Recovery follows six checks.

1. Record the failed Runtime or host boundary and remove unsafe capacity from selection.
2. Identify the exact affected membership and work inventory.
3. Acquire the native recovery authority for that inventory.
4. Establish or select authorized replacement capacity.
5. Resume existing execution state or redispatch accepted work lost from the local queue.
6. Record the transition and verify the resulting state and retained evidence.

Multiple observers may see the same failure. Mutation remains protected by claims, leases, epochs, and conditional state changes. A late worker result cannot grant an obsolete receiver permission to advance the DAG.

## Different failures require different handling

| Failure boundary | Intended recovery behavior |
| --- | --- |
| **Client or observer disconnect** | Continue admitted work and allow later authorized observation. |
| **One Runtime inside a pool** | Recover its affected work while retaining healthy siblings and their parent boundary. |
| **Entire ProcessHost or Pod** | Recover the exact failed membership and provision replacement capacity as required. |
| **Hosted result retained before interruption** | Reconcile and apply the accepted result through native continuation without treating it as a new logical invocation. |
| **Input accepted before wake delivery** | Preserve the original wait/input and reconcile native handoff under current authority. |
| **Control Plane restart** | Reconcile retained work in the specific single-Control-Plane configurations and interruption boundaries that were qualified. |

Failure detection and successful recovery are separate facts. The Console can show a recorded incident before a completion transition exists. Forensics ties the original work, failed receiver, successor, and outcome together.

The recovery model is deliberately explicit about uncertainty. If an external service may already have performed an action, an expired lease or missing response alone is not permission to repeat it. That outcome must be handled through the supported effect evidence and reconciliation boundary.

## Two physical losses during one recovery

In a standalone gRPC process test, one tenant ran a 60-step DAG. The first process died after twelve steps. Its successor died during resume, before it could mark the execution running. The next recovery acquired the exact predecessor’s authority and completed the same work. This witness covers standalone processes. The pool campaigns measure their own failure boundaries.

## Reconnecting the controller

A single controller can reconcile its retained queue and reattach to active receivers after restart. In the saturated gRPC test, nine executions occupied each pool. The controller restarted, the original owners remained in place and all eighteen executions completed. A freed Kubernetes slot accepted redispatched work.

## Slow or abandoned?

Elapsed time alone cannot establish loss. Check active leases, receiver membership, recorded progress and continuing authorization. A recovery decision needs evidence that the old owner can no longer act, plus authority for the successor. Competing recoverers cannot both commit the same transfer. Work for unaffected tenants stays outside the failed inventory.

Consider a slow document analysis after the client disconnects. Under a [local application mandate](governance-and-tenant-isolation.md#application-mandates-for-long-running-workflows), the next action depends on the evidence available.

- **Renew active work.** A live assignment and valid authority allow renewal while the original call continues. A quiet interval alone gives no reason to dispatch again.
- **Continue scheduled work.** Check the committed wake receipt and the previously reserved calls. A replacement needs evidence of the prior owner’s loss and the applicable authorization. A wake already committed can be consumed without scheduling it again.
- **Recover from retained state.** If the original access context and cached execution state are gone, verify the snapshot, original admission, ownership history and fresh recovery authorization. Apply the accepted result before advancing. Conflicting evidence stops recovery for review.

A separate [loopback result recovery](artifacts-and-large-payloads.md#after-result-acceptance) interrupted the gap between accepting a worker result and applying it. [Replay](persistence-replay-and-audit.md) checks the retained history after convergence.

---

Related reading · [Persistence and replay](persistence-replay-and-audit.md) · [Observability and forensics](observability-and-forensics.md)

← [Runtime pools](runtime-pools.md) · [All guides](index.md) · [SDKs and MCP](sdk-and-mcp.md) →
