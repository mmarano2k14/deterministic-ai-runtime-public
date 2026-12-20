# Live Control Center

[Guide index](index.md) · [Executive overview](../README.md) · [Architecture](architecture.md) · [Engineering evidence](validation-and-evidence.md) · [Live console](live-control-center.md)

**How does an operator move from fleet activity to a single step?**

[![Real-Time Console](../assets/badges/real-time-console0.svg)](#gallery)

[![A completed run has four visible executions and three child DAGs. Its evidence trail reports partial coverage.](../assets/diagrams/console.png)](../assets/diagrams/console.png)

*The tree accounts for every visible execution. The event list has narrower coverage. Open the [full observation](../assets/screenshots/recursive-run-evidence.webp) to compare both labels.*

[Start with the gallery](#gallery) for a visual tour, or [follow a run](#follow-a-run) to check whether its graph is active or historical.

The **Next.js / React Administration Console** is the operational interface to the Runtime. It connects logical work with live observations, retained execution material, physical placement, and recovery evidence within the operator's authorized scope.

It provides more than a final success/failure list. An operator can follow a root Run, see new descendants appear, keep the selected child in focus, open its exact DAG, understand an observed wait, and inspect the receiver involved in recovery.

## Main workspaces

| Workspace | Operational purpose |
| --- | --- |
| **Overview** | Enter the selected authorized scope and navigate to its relevant observations. |
| **Live** | Follow bounded live monitoring and host-local metric history. |
| **Runs** | Inspect root executions, recursive descendants, selected subtrees, and retained evidence. |
| **Execution and DAG views** | Open the exact active graph or retained snapshot, with step and source context. |
| **Operations** | Investigate shared work, admission/queue state, execution state, and recovery. |
| **Runtime** | Inspect pools, instances, observed capacity, and physical placement history. |
| **Scenario Runner** | Launch supported local scenarios through their controlled path and inspect retained attempts and corroborating test evidence. |
| **Identity** | Use authorized directory and administration views, with Runtime mapping views kept within their supported read scope. |

## Real-time updates with source context

SignalR notifications invalidate relevant observations. Authorized REST reads supply the displayed state and freshness. The browser remains a consumer of server-authorized projections.

The hierarchy supports exact execution selection as child work is appended. Navigation links preserve the chosen execution rather than opening an approximate or similarly named receiver. Browser refresh and return navigation restore supported context through authorized rereads.

An active DAG can be available in Redis before a terminal snapshot is written to MongoDB. The Console can display the authorized graph while identifying missing relation or trace projections separately. A missing optional source and an access denial remain different outcomes.

In a Kubernetes gRPC exercise, a waiting root and its pending child were visible in active graph state before either had a terminal snapshot. After completion, both had a retained snapshot. A different scope received neither identity nor step details. This is why the source and its observation time appear alongside progression.

## From a waiting agent to a recovery investigation

For a dynamic mission, an operator can inspect the root and its descendants, examine available child results, identify a durable wait, and follow the later continuation. If a receiver fails, the same investigation can connect the logical work to its recorded failure and successor evidence.

Partial tree coverage is shown as partial. A retained placement is presented as history rather than proof of current ownership. A recovery record is distinguished from a completed recovery transition. These details help explain what the system actually observed instead of inferring completion from a connected socket or a historical graph.

Application interfaces use the SDK for Human Approval. The Console supplies the operational visibility around that decision and its effect on the execution.

## Follow a run

Filter by status or pipeline, then resolve the root within the authorized pages. Compare progress and depth before selecting a descendant. In DAG Explorer, check whether the graph is active or historical, follow dependencies and open the step result. Read the retention flags before interpreting an absent payload. If replay evidence is available, check readiness for the published root.

## Operator controls

Scenario Runner and Matrix retain the selected case, attempt and corroborating results. Identity and Access separates directory views from runtime mappings. Protected physical operations require a current authorized scope, a verified target and a fresh check before execution. Review the resulting operation history independently of the preview.

For live parent and child observation, the recorded configuration uses MongoDB change streams. Historical REST reads and a connected SignalR session can exist independently of that feed. See [Console validation](validation-and-evidence.md#console-and-applications).

## Reading the evidence panel

In the [recorded hierarchy](#run-hierarchy-and-evidence), the execution tree is complete while the event history has partial coverage. Tree completeness answers which executions belong to the run. Event coverage answers which sources contributed to this read. A zero count in the returned rows cannot establish that an incident never occurred.

The [artifact view](artifacts-and-large-payloads.md#what-an-operator-can-see) has separate contract and fixture evidence. The gallery documents the screens captured during demonstration and qualification.

## Gallery

[Topology](#infrastructure-and-membership) · [Pulse](#capacity-and-activity) · [Operations](#shared-work-and-recovery) · [Runs](#run-hierarchy-and-evidence) · [DAG](#graph-and-step-inspection)

These eleven demonstration and qualification views are independent observations. Select any image to inspect its identifiers at full resolution. Match the run and execution before comparing records.

### Infrastructure and membership

#### Which runtimes share a Pod?

[![Runtime infrastructure topology](../assets/screenshots/runtime-infrastructure-topology.webp)](../assets/screenshots/runtime-infrastructure-topology.webp)

*Topology connects one Pod to three registered runtimes. Readiness describes the last observation.*

#### How recent is each registration?

[![Runtime registry instances](../assets/screenshots/runtime-registry-instances.webp)](../assets/screenshots/runtime-registry-instances.webp)

*Compare freshness by instance within each physical group. A registration can outlast a heartbeat.*

### Capacity and activity

#### Which slots belong to this pool?

[![Live pool capacity](../assets/screenshots/live-pool-capacity.webp)](../assets/screenshots/live-pool-capacity.webp)

*Pool cards separate ready members, free slots and running work. The third card groups unassigned capacity.*

#### Does pending work coincide with available slots?

[![Operational pulse](../assets/screenshots/operational-pulse.webp)](../assets/screenshots/operational-pulse.webp)

*Pulse aligns measured activity, available slots and verified pending work. Gaps remain unobserved.*

### Shared work and recovery

#### Has dispatch been observed?

[![Shared runs global operations](../assets/screenshots/shared-runs-global-operations.webp)](../assets/screenshots/shared-runs-global-operations.webp)

*Global Operations shows shared queue observations and sampled dispatch records. Dispatch alone cannot confirm a DAG result.*

#### How many records describe recovery?

[![Runtime recovery evidence](../assets/screenshots/runtime-recovery-evidence.webp)](../assets/screenshots/runtime-recovery-evidence.webp)

*The sample contains twelve recovery records and zero failure records. Several records can describe one incident.*

### Run hierarchy and evidence

#### Which run needs attention first?

[![Runs executions progress](../assets/screenshots/runs-executions-progress.webp)](../assets/screenshots/runs-executions-progress.webp)

*Runs & Executions compares completion, progress, depth and source context across a loaded page. The page covers only the returned rows.*

#### Did every visible descendant finish?

[![Recursive run evidence](../assets/screenshots/recursive-run-evidence.webp)](../assets/screenshots/recursive-run-evidence.webp)

*Four completed executions form a three-level hierarchy. The event timeline still reports bounded coverage.*

#### Which sources support this decision?

[![Decision ledger durable trace](../assets/screenshots/decision-ledger-durable-trace.webp)](../assets/screenshots/decision-ledger-durable-trace.webp)

*The evidence view reports separate ledger, trace, lifecycle and forensic coverage. A chronological list alone cannot prove causation.*

### Graph and step inspection

#### Is this the active graph or a snapshot?

[![DAG Explorer historical snapshot](../assets/screenshots/live-dag-explorer.webp)](../assets/screenshots/live-dag-explorer.webp)

*DAG Explorer displays a historical snapshot with 51 steps. The selected completed step lists its dependencies.*

#### Is the result still stored inline?

[![Step result retention inspector](../assets/screenshots/step-result-retention-inspector.webp)](../assets/screenshots/step-result-retention-inspector.webp)

*The selected step retains a synthetic inline result. Eviction and compaction are both marked No for this step. Other steps can retain only a reference.*

---

Related reading · [Artifacts and large payloads](artifacts-and-large-payloads.md) · [Observability and forensics](observability-and-forensics.md)

← [Observability and forensics](observability-and-forensics.md) · [All guides](index.md) · [Application patterns](application-patterns.md) →
