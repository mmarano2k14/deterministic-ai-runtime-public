# Runtime pools

[Guide index](index.md) · [Executive overview](../README.md) · [Architecture](architecture.md) · [Engineering evidence](validation-and-evidence.md) · [Live console](live-control-center.md)

**What survives the loss of a process, a host or a Pod?**

[![Simultaneous pools](../assets/badges/simultaneous-pools0.svg)](#processhostpool)

[![A controller selects runtimes within a process host or a Kubernetes Pod. Either physical boundary can contain several runtimes.](../assets/diagrams/pools.png)](../assets/diagrams/pools.png)

*Count the members inside the failed host or Pod before estimating impact. The transport alone cannot identify which runtimes disappeared.*

Compare the [recorded process and Pod losses](resilience-and-recovery.md#two-physical-losses-during-one-recovery) with the [native matrix](validation-and-evidence.md#native-adversarial-recovery-matrix). A lost physical member and a recovered shared run have different units.

The Runtime separates the execution contract from the physical hosting model. The same logical work can be managed through local instances, real processes, or Kubernetes-hosted capacity using the corresponding configured providers.

| Boundary | Dispatch and reuse |
|---|---|
| Local | In-process dispatch |
| Process | Standalone runtime over HTTP or gRPC |
| Kubernetes | Standalone runtime behind a Pod and Service |
| Process host pool | Reusable child processes per host, routed over HTTP or gRPC |
| Kubernetes pool | Reusable runtimes per Pod, routed over HTTP or gRPC |

## ProcessHostPool

A ProcessHost is a parent hosting boundary. Each child Runtime has its own identity, registration, capacity, and exact route. The Control Plane can select one child without treating the entire host as a single interchangeable worker.

This creates two different failure scopes. If one child Runtime disappears, its healthy siblings and parent host can remain in service. If the ProcessHost disappears, the exact membership under that host defines the affected work. Replacement capacity is registered through the existing native path.

Healthy capacity can stay warm between execution cycles. Work does not require rebuilding the entire pool for every mission, and replacement is tied to the failed boundary rather than unrelated arrivals.

## KubernetesPool

KubernetesPool applies this hierarchy inside Kubernetes. A Pod is the physical infrastructure boundary. The Runtime instances inside it remain independently selectable execution capacity.

The recorded scenarios exercised these boundaries.

- bounded numbers of Pods and Runtime instances per Pod
- Pod/Service readiness and registration before use
- HTTP and gRPC dispatch to the intended Runtime instance
- loss and replacement of one in-Pod Runtime while its siblings survive
- full Pod loss and recovery of the exact failed membership
- external Pod deletion in the recorded qualification scenarios
- warm reuse of healthy Pod capacity
- retained placement, failure, recovery, and replay evidence.

The transport preserves the selected `RuntimeInstanceId`. It must not silently redirect an exact-runtime command to a healthy sibling. The Pod identity, route incarnation, and execution identity answer separate questions.

## Simultaneous pools and shared admission

One Control Plane can operate ProcessHostPool and KubernetesPool concurrently in the qualified composition. Work assigned to a pool retains that placement boundary. The simultaneous-pool witnesses include both receiver-loss directions and cancellation of Kubernetes work while ProcessHost work remains intact.

Shared admission and durable queueing manage pressure when capacity is unavailable. Registry, reservations, configured bounds, and provider-backed scale-out determine how capacity becomes available. A fulfilled scale-out request returns the original shared work to the native dispatch path.

## Capacity in context

The following workloads used two cycles each. A parent boundary was a host process or a Pod. Each boundary contained five runtimes. Each run had 50 logical steps.

| Profile | Boundaries × runtimes · DAGs per scenario |
|---|---|
| Process hosts over gRPC | 7 × 5 · 1,400 |
| Process hosts over HTTP | 3 × 5 · 150 |
| Kubernetes over gRPC | 5 × 5 · 250 |
| Kubernetes over HTTP | 3 × 5 · 150 |

These profiles used different submission counts. Their totals cannot rank transport speed.

A recorded gRPC process pool used seven parent hosts with five runtimes each. Twenty rounds over 35 slots yielded 700 DAGs per cycle. A worker slot, a runtime instance and a physical host are different units. See the [two separate failure profiles](validation-and-evidence.md#warm-capacity) for the workload and recovery counts.

[![Runtime infrastructure topology](../assets/screenshots/runtime-infrastructure-topology.webp)](../assets/screenshots/runtime-infrastructure-topology.webp)

*Topology connects one Pod to three registered runtimes. Readiness describes the last observation.*

---

Related reading · [Distributed control plane](distributed-control-plane.md) · [Validation and evidence](validation-and-evidence.md)

← [Distributed control plane](distributed-control-plane.md) · [All guides](index.md) · [Crash recovery](resilience-and-recovery.md) →
