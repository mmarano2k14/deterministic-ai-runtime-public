# Governed delegation

[Guide index](index.md) · [Executive overview](../README.md) · [Architecture](architecture.md) · [Engineering evidence](validation-and-evidence.md) · [Live console](live-control-center.md)

**How can a parent request more work without holding a worker slot?**

[![Dynamic Child DAG](../assets/badges/dynamic-child-dag0.svg)](#from-results-to-the-next-wave)

[![The root delegates to a child that delegates again. While parked, the parent frees its slot until a retained result permits one logical wake.](../assets/diagrams/delegation.png)](../assets/diagrams/delegation.png)

*Read the tree for ancestry and the lower line for timing. A grandchild inherits limits. It cannot grant the root more time.*

**Try the boundary case.** The source check has finished, but the parent is still waiting. Look for the child result and the parent’s wake receipt separately. [Compare both failure windows](#two-failures-around-a-wake) with the [governed matrix](validation-and-evidence.md#governed-delegation).

A static Child DAG binds a known subgraph at publication. Dynamic delegation lets a discovery step choose the next authorized work after it sees a result.

A parent might inspect one document, find a contradiction, request another source, and then delegate a focused verification. A reviewer might ask a specialist child to resolve a remaining issue. The next useful step can become known during execution instead of being fully enumerated at submission time.

## From results to the next wave

A governed publication contains a catalogue of permitted child publications and their immutable references. A discovery function evaluates the available results and proposes a wave of children. The Runtime validates and records the proposal before admitting native child executions.

The Runtime derives a deterministic child identity from the parent invocation, call site and generation. It freezes the selected child definition and input for recovery. Reconciliation refers to that original intent. A repeated or interrupted request must not silently manufacture an unrelated child or select a different publication version.

The discovery function decides what work would be useful. The Runtime owns the authority to create the children, associate them with the parent, join their results, and schedule continuation.

## Delegation has explicit limits

| Limit or contract | Purpose |
| --- | --- |
| **Maximum depth** | Bound the nesting of descendants. |
| **Maximum waves** | Bound how many rounds of result-driven expansion are allowed. |
| **Children per wave and per root** | Limit local fan-out and the total work attributable to a mission. |
| **Concurrent children** | Control how much delegated work may run at once. |
| **Timeout and inherited deadline** | Keep descendants within the root's execution window. |
| **Input and result contracts** | Constrain the shape and size of exchanged data. |
| **Failure policy** | Select the supported behavior for a failed wave or collected child outcomes. |

These are execution and expansion budgets. Applications can add their own cost or token policies around model use. A child limit is not itself a monetary accounting system.

## Durable waiting, nesting, and continuation

A parent can park while its children execute. Its wait is durable, and it releases the execution capacity that would otherwise be held solely to wait. Child results are retained before the parent's continuation is consumed.

The parent and child reuse the same native queue, claim, control, recovery, and evidence mechanisms as other work. Nested delegation therefore remains part of the original execution hierarchy. A completed child and an unconsumed parent continuation are represented separately, which matters if a failure occurs between them.

The governed qualification includes a **root, child, and grandchild**, with result-driven progression, inherited limits, exact waits, cancellation, receiver replacement, and retained recursive replay across both Runtime Pool models over HTTP and gRPC.

## Two failures around a wake

| Receiver loss | What the replacement needs |
|---|---|
| Child completed, wake absent | Reconcile the retained child result, create the outstanding wake and consume it once. |
| Wake applied, delivery still pending | Deliver the existing queue item to a compatible receiver in the same assignment. Preserve the continuation, parent step version and child result. |

Both cases ran over HTTP and gRPC in process and Kubernetes pools. The first scenario reached a replay-ready parent with one child. The second preserved the original continuation after the parent step had already advanced.

**If two observers see the same completed child**, both can detect the outstanding obligation. Check the consumed wake and parent step version before scheduling more work. The logical continuation belongs to the recorded wait. The number of observers does not determine the number of continuations.

## When two requests race

Three independently started .NET, TypeScript and Python clients submitted one child intent concurrently. All three reconciled the same receipt. The admission record binds the accepted definition, input and parent. An identical retry resolves the original child. A conflicting input or pin is refused. Closing the parent prevents fresh admissions while existing obligations drain.

In a separate cancellation exercise, a new intent was refused both during drain and after cancellation. Repeating the cancellation confirmed the stored decision. Another test followed cancellation through a parent, child and grandchild.

The explicitly configured Debug/Test host exercised waves of zero, one and three children, a follow-up wave, and a parent, child and grandchild. A separate restart case admitted three siblings with a single concurrent reservation. Inherited depth and deadline checks refused further expansion. These are scenario settings. The host must explicitly enable governed expansion.

[See all fourteen families](validation-and-evidence.md#governed-delegation), including cancellation and receiver loss on either side of a wake.

---

Related reading · [Governance and tenant isolation](governance-and-tenant-isolation.md) · [Crash recovery](resilience-and-recovery.md)

← [Deterministic execution](deterministic-execution.md) · [All guides](index.md) · [Human review](human-in-the-loop.md) →
