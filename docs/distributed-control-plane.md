# Distributed control plane

[Guide index](index.md) · [Executive overview](../README.md) · [Architecture](architecture.md) · [Engineering evidence](validation-and-evidence.md) · [Live console](live-control-center.md)

**How does a queued request reach one authorized receiver?**

[![HTTP + gRPC](../assets/badges/http-grpc0.svg)](#from-queue-to-claim)

[![A single shared run stays queued until a reservation selects receiver B.](../assets/diagrams/dispatch.png)](../assets/diagrams/dispatch.png)

*The two rows show the same request at different times. The full receiver gets no dispatch. When a slot opens, the controller reserves a specific destination.*

**A slot just appeared in the Console.** Check the assignment, tenant and reservation before inferring a delay. The [capacity view](live-control-center.md#capacity-and-activity) can include slots outside the request’s allowed pool.

Consider a burst of requests when all receivers are occupied. QueueFirst admission gives the caller a durable SharedRun identity before a worker becomes available. The Shared Runtime Controller can track that work while capacity changes.

## From queue to claim

| Stage | What becomes known |
|---|---|
| Admit | Authenticate the client and bind its tenant, tenant group, Control Plane and allowed pool. Reconcile the original submission key. |
| Queue | The Shared Queue retains pending work. A queue pump claims an eligible item under bounded concurrency. |
| Select | Discovery and heartbeats describe members, readiness and reported slots. Reservation checks current authority and capacity before assignment. |
| Dispatch | Persist the exact placement and address the receiver through a local, HTTP or gRPC provider. An accepted dispatch still needs execution evidence. |
| Schedule | The receiver evaluates graph dependencies. Workers claim ready steps within their individual limits. |

## When acknowledgement is lost

A committed enqueue can outlive its response. In the lost-acknowledgement scenario, reconciliation recovered the original child receipt, placement and enqueue decision. The provider was called once. A second submission under a new key would describe a different request and defeat that safeguard.

## Why free slots can coexist with queued work

A free worker in another pool cannot satisfy a restricted assignment. A heartbeat can also precede a competing reservation. Operators can compare a pending index, sampled queue states and the current registry, then inspect the specific receipt before drawing a conclusion.

Redis and Lua protect conditional coordination changes. MongoDB retains publications, journals and execution evidence. After a single controller restart, reconciliation checks retained assignment and dispatch records before delivering outstanding work. The governed crash-after-dispatch cases preserved the original provider receipt and active child across replacement.

[![Shared runs global operations](../assets/screenshots/shared-runs-global-operations.webp)](../assets/screenshots/shared-runs-global-operations.webp)

*Global Operations shows shared queue observations and sampled dispatch records. Dispatch alone cannot confirm a DAG result.*

---

Related reading · [Crash recovery](resilience-and-recovery.md) · [Governance and tenant isolation](governance-and-tenant-isolation.md)

← [Human review](human-in-the-loop.md) · [All guides](index.md) · [Runtime pools](runtime-pools.md) →
