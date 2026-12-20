![Deterministic AI Runtime by Marco Marano](assets/hero.png)

# Deterministic AI Runtime

**What survives when a worker fails halfway through an agent’s mission?**

An agent finds two conflicting figures in a report. It delegates a source check, then asks a reviewer to approve the correction. The reviewer agrees. Before the agent can publish the report, its worker fails.

**The accepted decision stays with the execution.** Deterministic AI Runtime records progress and checks which worker may continue the remaining work. The application chooses the model and interprets its answer. State transitions follow deterministic rules. Model responses can vary.

[Follow a mission](#follow-a-mission) · [Governance](#governance) · [Architecture](#architecture) · [Console](#inside-the-control-center) · [Evidence](#recorded-engineering-evidence) · [Guides](#reading-paths)

## Follow a mission

[![A delegated check and a recorded approval precede a worker failure. An authorized successor continues the original mission.](assets/diagrams/mission.png)](assets/diagrams/mission.png)

*Illustrative workflow combining documented Runtime capabilities. The reviewer’s decision stands. The successor still needs authority to publish.*

| Moment | Follow the question |
|---|---|
| Admission | [Who may submit this document?](docs/governance-and-tenant-isolation.md#how-rights-follow-work) Check the SDK caller, tenant, roles and any applicable mandate. |
| Input | [Where do the bytes go?](docs/artifacts-and-large-payloads.md#from-upload-to-output) Verify the upload, then submit its immutable reference over MCP. |
| Delegation | [Who checks the second source?](docs/agentic-orchestration.md) A child graph can delegate again within inherited limits. |
| Review | [Which version did the reviewer approve?](docs/human-in-the-loop.md) Match the reviewer and the exact pending decision. |
| Failure | [Which work survives the crash?](docs/resilience-and-recovery.md) Keep accepted results and reject a stale owner’s reply. |
| Investigation | [How can I verify the outcome?](docs/observability-and-forensics.md) Correlate the decision, owner change and result before [replay](docs/persistence-replay-and-audit.md). |

### Did the delegated work finish?

In this **separate Console observation**, look for four completed executions, including three child DAGs. The hierarchy is complete even though the event history has partial coverage.

[![Runs and Executions shows a completed three-level hierarchy above a bounded evidence trail.](assets/screenshots/recursive-run-evidence.webp)](assets/screenshots/recursive-run-evidence.webp)

[Open the full-resolution view](assets/screenshots/recursive-run-evidence.webp) · [Read the evidence panel](docs/live-control-center.md#reading-the-evidence-panel) · [Check recovery after process loss](docs/validation-and-evidence.md#native-adversarial-recovery-matrix)

## Governance

An agent proposes a check. The server admits a permitted child only if the published definition, tenant scope and expansion limits allow it. The parent can release its slot while it waits. An authorized reviewer can approve the exact pending proposal.

**Can someone else read the correction?** The server checks result access separately. A reader from another tenant who copies the execution ID is [denied access](docs/governance-and-tenant-isolation.md#three-different-permissions).

In the [qualified application mandate profile](docs/governance-and-tenant-isolation.md#application-mandates-for-long-running-workflows), processing can continue after the submitting client disconnects. A later read needs an authenticated request.

[![Dynamic Child DAG](assets/badges/dynamic-child-dag1.svg)](docs/agentic-orchestration.md) [![Multi-Tenant RBAC](assets/badges/multi-tenant-rbac1.svg)](docs/governance-and-tenant-isolation.md) [![Large Artifacts](assets/badges/large-artifacts1.svg)](docs/artifacts-and-large-payloads.md)

## Architecture

[![A client submits through MCP. The controller reserves a pool receiver, which schedules work for a worker.](assets/sections/platform.png)](docs/architecture.md)

The SDK submits a published directed acyclic graph (DAG). The controller selects eligible capacity. A Runtime instance schedules ready steps and accepts results from compatible workers. Clients and hosted functions can use different languages.

Redis and Lua coordinate active work. MongoDB retains execution evidence. The Console reads through the authorized Admin API. [Follow a document](docs/architecture.md#follow-a-document) or [open the full platform map](assets/diagrams/platform.png).

[![.NET + C#](assets/badges/net-c0.svg)](docs/technology-stack.md) [![Redis + Lua](assets/badges/redis-lua0.svg)](docs/distributed-control-plane.md) [![MongoDB](assets/badges/mongodb0.svg)](docs/persistence-replay-and-audit.md) [![Docker](assets/badges/docker0.svg)](docs/hosted-multilanguage-execution.md) [![Kubernetes](assets/badges/kubernetes0.svg)](docs/runtime-pools.md) [![HTTP + gRPC](assets/badges/http-grpc0.svg)](docs/distributed-control-plane.md)

[![.NET SDK](assets/badges/net-sdk1.svg)](docs/sdk-and-mcp.md#net) [![TypeScript SDK](assets/badges/typescript-sdk1.svg)](docs/sdk-and-mcp.md#typescript) [![Python SDK](assets/badges/python-sdk1.svg)](docs/sdk-and-mcp.md#python)

## Explore the platform

[![Deterministic DAG](assets/badges/deterministic-dag1.svg)](docs/deterministic-execution.md) [![Durable Execution](assets/badges/durable-execution1.svg)](docs/architecture.md) [![Crash Recovery](assets/badges/crash-recovery1.svg)](docs/resilience-and-recovery.md) [![Replay & Audit](assets/badges/replay-audit1.svg)](docs/persistence-replay-and-audit.md)

| Capability | What to look for |
|---|---|
| [Deterministic execution](docs/deterministic-execution.md) | Atomic claims, parallel branches and pinned definitions |
| [Governed delegation](docs/agentic-orchestration.md) | Child results that wake the original parent |
| [Human review](docs/human-in-the-loop.md) | Approval tied to a specific versioned wait |
| [Artifacts and large payloads](docs/artifacts-and-large-payloads.md) | Immutable binary inputs, authorized downloads and direct DAG execution |
| [Runtime pools](docs/runtime-pools.md) | Process hosts and Kubernetes Pods operating together |
| [Crash recovery](docs/resilience-and-recovery.md) | Recovery after losing a receiver or its entire host |
| [Governance and tenant isolation](docs/governance-and-tenant-isolation.md) | Authorization across placement, control and evidence |
| [Persistence and replay](docs/persistence-replay-and-audit.md) | Check a recorded outcome without repeating the tool call |

## Inside the Control Center

[![Start with activity, follow the execution tree and inspect an individual step.](assets/sections/console.png)](docs/live-control-center.md#gallery)

These views show independent observations. Select an image for full resolution.

**Is work waiting for capacity?** Compare available slots and verified pending work in Pulse. Gaps in the chart are unobserved intervals.

[![Pulse aligns measured activity, free slots and verified pending work.](assets/screenshots/operational-pulse.webp)](assets/screenshots/operational-pulse.webp)

**Which children finished?** [Return to the recursive view](#did-the-delegated-work-finish) to compare tree depth with completion and event coverage.

**What had the step already consumed?** In this historical snapshot of 51 steps, inspect the selected step’s dependencies. Use current execution state to check live ownership.

[![DAG Explorer shows dependencies for a completed step in a historical graph.](assets/screenshots/live-dag-explorer.webp)](assets/screenshots/live-dag-explorer.webp)

[![Real-Time Console](assets/badges/real-time-console1.svg)](docs/live-control-center.md)

[View all eleven demonstration screens](docs/live-control-center.md#gallery) · [Investigate an incident](docs/observability-and-forensics.md)

## Recorded engineering evidence

[![Native adversarial recovery matrix · 36 scenarios · 72 cycles. Parent and child executions 5,184. Logical steps 263,088. Shared runs recovered 288. Ownership-transition violations 0. Parent replay proofs 1,296 / 1,296.](assets/sections/native-recovery.png)](docs/validation-and-evidence.md#native-adversarial-recovery-matrix)

The [native recovery matrix](docs/validation-and-evidence.md#native-adversarial-recovery-matrix) covered **36/36 scenarios** over **72 cycles**. Nine cases ran on each combination of two pool models and two transports.

- **5,184 executions** included 1,296 parents and 3,888 recursive children.
- **263,088 logical steps** comprised 66,096 parent steps and 196,992 child steps.
- **288 shared runs** recovered. All **72/72** identity checks after process termination passed, with **0** violations observed in the recorded ownership transitions.
- **1,296/1,296 replay proofs** covered parents only.

[![36/36 adversarial](assets/badges/36-36-adversarial2.svg)](docs/validation-and-evidence.md#native-adversarial-recovery-matrix) [![28/28 dynamic](assets/badges/28-28-dynamic2.svg)](docs/validation-and-evidence.md#governed-delegation) [![37/37 Docker SDK](assets/badges/37-37-docker-sdk2.svg)](docs/validation-and-evidence.md#hosted-execution)

| Recorded scope | Result |
|---|---|
| [Parent replay proofs](docs/validation-and-evidence.md#native-adversarial-recovery-matrix) | 1,296 of 1,296 across 72 cycles |
| [Governed delegation](docs/validation-and-evidence.md#governed-delegation) | 28/28 cells across 14 check families per pool model. Each cell covers its transport checks. |
| [Docker interoperability](docs/validation-and-evidence.md#hosted-execution) | 37/37 ProcessHostPool scenarios including 9 client and worker language pairs |
| [Document workflow](docs/artifacts-and-large-payloads.md#local-process-pool) | 15 steps per execution across three SDK clients |

> [!NOTE]
> Each row has its own scope. Execution counts describe the recorded workloads. Deployment sizing and service objectives require workload-specific testing.

## Reading paths

[Choose a question](docs/index.md#choose-a-route) · [Engineering evidence](docs/validation-and-evidence.md) · [Live console](docs/live-control-center.md)

- **Evaluate the platform** · [Application patterns](docs/application-patterns.md) → [Validation and evidence](docs/validation-and-evidence.md)
- **Design an integration** · [SDKs and MCP](docs/sdk-and-mcp.md) → [Hosted functions](docs/hosted-multilanguage-execution.md) → [Artifacts and large payloads](docs/artifacts-and-large-payloads.md)
- **Operate a fleet** · [Distributed control plane](docs/distributed-control-plane.md) → [Runtime pools](docs/runtime-pools.md) → [Live Control Center](docs/live-control-center.md)
- **Explore the engineering** · [Technology stack](docs/technology-stack.md) → [Complete guide index](docs/index.md)
- **Check access** · [Who can approve a change?](docs/human-in-the-loop.md) → [Who can read the result?](docs/governance-and-tenant-isolation.md)
- **Audit a result** · [Which decision took effect?](docs/observability-and-forensics.md) → [What can replay verify?](docs/persistence-replay-and-audit.md)

## Availability and demonstration

The implementation is private and remains subject to its applicable license terms. Access to source, package distribution and deployment are arranged separately.

The package results describe local installations. For a technical demonstration, contact [Marco Marano](https://github.com/mmarano2k14). Bring a workflow that must survive a worker failure. We’ll trace what the Runtime retained, who can resume the work and how to verify the outcome.

[Executive overview](README.md) · [All guides](docs/index.md) · [Diagram sources](assets/source/diagrams) · [Export instructions](tools/render.py)

<details><summary>Technology marks</summary>

The badges identify technologies used in the documented profiles. The marks belong to their respective owners. Redis is a registered trademark of Redis Ltd. Any rights therein are reserved to Redis Ltd. Kubernetes is a registered trademark of The Linux Foundation. The .NET logo is copyright of the .NET authors. Python and its logo are trademarks of the Python Software Foundation. The Redis, Kubernetes, TypeScript and Python badges use artwork from Simple Icons 13.21.0. No endorsement is implied.

</details>
