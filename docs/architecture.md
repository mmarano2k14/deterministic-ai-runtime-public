# Architecture

[Guide index](index.md) · [Executive overview](../README.md) · [Architecture](architecture.md) · [Engineering evidence](validation-and-evidence.md) · [Live console](live-control-center.md)

**Who decides whether a proposed action can run?**

[![Control Plane](../assets/badges/control-plane0.svg)](#shared-orchestration-exact-execution)

[![The controller reserves a receiver. The receiver schedules steps and sends function calls to a worker. A separate API serves the Console.](../assets/diagrams/platform.png)](../assets/diagrams/platform.png)

*Follow the cyan arrows from submission to execution. The green arrow shows how an operator sees the result through an authorized read.*

**Who can move the graph forward?** A client can disconnect and the Console can refresh while the same execution continues. Only a current owner acting within its assignment can commit the next transition. [Trace the reservation](distributed-control-plane.md#from-queue-to-claim).

A document review service can change its model without changing the rules for admitting a reviewer, recording a decision or replacing a lost worker. The platform separates three responsibilities.

## Shared orchestration, exact execution

The **Control Plane** manages shared submissions, admission, queueing, capacity reservations, Runtime selection, and configured reconciliation. Providers connect it to the chosen execution capacity over the supported local, HTTP, or gRPC paths.

A **Runtime instance** executes the DAG. It evaluates dependencies, acquires claims, applies control gates and policies, invokes work, records transitions, and finalizes the execution. A hosted worker invokes the published function. The receiver keeps control of graph transitions and terminal state.

The **SDK** publishes, submits, controls, and observes. The **Admin API and Console** expose authorized operational information and supported administration actions. Neither a browser subscription nor an SDK watcher owns the execution.

## State and evidence have different roles

| Component | Responsibility |
| --- | --- |
| **Redis** | Active DAG coordination, shared queues, claims, reservations, registry/capacity state, and atomic conditional transitions. |
| **MongoDB** | Retained execution material, publications, payloads, snapshots, durable invocation records, and evidence stores. |
| **Invocation journal** | Frozen invocation input, assignment and lease authority, accepted results, and continuation obligations. |
| **Failure and recovery records** | Exact incidents, affected work, recovery ownership, and observed transitions. |
| **Ledger, lifecycle, and trace** | Correlated evidence explaining execution decisions, physical history, and causal progression. |

Redis participates directly in execution authority. MongoDB supplies durable records that remain useful after the original process disappears. Conditional transitions and reconciliation connect these boundaries. A single global transaction across the stores is not assumed.

## Follow a document

1. An application publishes a graph and submits a reference to a prepared document. Admission returns a receipt.
2. Shared orchestration reserves a receiver. The native scheduler runs the steps that have satisfied their dependencies.
3. A function can request another source. The parent parks while an admitted child inspects it. Both executions keep their own results.
4. An authorized reader follows the hierarchy, checks the decision and retrieves the final document. Replay can examine the retained path independently.

The [cross-client transfer and DAG records](artifacts-and-large-payloads.md) test the document path. The [dynamic matrix](validation-and-evidence.md#governed-delegation) tests delegation separately.

---

Related reading · [Distributed control plane](distributed-control-plane.md) · [Persistence and replay](persistence-replay-and-audit.md)

← [Executive overview](../README.md) · [All guides](index.md) · [Deterministic execution](deterministic-execution.md) →
