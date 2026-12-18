![Deterministic AI Runtime by Marco Marano](assets/hero.png)

# Deterministic AI Runtime

**Durable execution infrastructure for governed autonomous agents and distributed AI workflows.**

[![Native adversarial recovery matrix · 36 scenarios · 72 cycles. Parent and child executions 5,184. Logical steps 263,088. Shared runs recovered 288. Ownership-transition violations 0. Parent replay proofs 1,296 / 1,296.](assets/sections/native-recovery.png)](docs/validation-and-evidence.md#native-adversarial-recovery-matrix)

*One recorded campaign across process and Kubernetes pools over HTTP and gRPC. Ownership checks cover observed transitions. Replay proofs cover parent runs only.*

[![.NET + C#](assets/badges/net-c0.svg)](docs/technology-stack.md) [![Redis + Lua](assets/badges/redis-lua0.svg)](docs/distributed-control-plane.md) [![MongoDB](assets/badges/mongodb0.svg)](docs/persistence-replay-and-audit.md) [![Docker](assets/badges/docker0.svg)](docs/hosted-multilanguage-execution.md) [![Kubernetes](assets/badges/kubernetes0.svg)](docs/runtime-pools.md) [![HTTP + gRPC](assets/badges/http-grpc0.svg)](docs/distributed-control-plane.md)

[![Deterministic DAG](assets/badges/deterministic-dag1.svg)](docs/deterministic-execution.md) [![Dynamic Child DAG](assets/badges/dynamic-child-dag1.svg)](docs/agentic-orchestration.md) [![Durable Execution](assets/badges/durable-execution1.svg)](docs/architecture.md) [![Multi-Tenant RBAC](assets/badges/multi-tenant-rbac1.svg)](docs/governance-and-tenant-isolation.md) [![Crash Recovery](assets/badges/crash-recovery1.svg)](docs/resilience-and-recovery.md) [![Replay & Audit](assets/badges/replay-audit1.svg)](docs/persistence-replay-and-audit.md) [![Large Artifacts](assets/badges/large-artifacts1.svg)](docs/artifacts-and-large-payloads.md) [![Real-Time Console](assets/badges/real-time-console1.svg)](docs/live-control-center.md)

[Executive overview](README.md) · [Architecture](docs/architecture.md) · [Engineering evidence](docs/validation-and-evidence.md) · [Live console](docs/live-control-center.md) · [All guides](docs/index.md)

An agent reviewing a report finds two conflicting figures. It asks another agent to check the source, waits for a person to approve the correction and then loses its worker. **Which decisions survive, and what can safely run next?**

The Runtime records the delegated work, releases capacity while the parent waits and resumes the same execution under an authorized owner. The application chooses the model and interprets the answer. Determinism applies to identity, admission and state transitions. Model output can vary.

> [!TIP]
> Follow a [document through the Runtime](docs/architecture.md#follow-a-document), explore the [eleven Console views](docs/live-control-center.md#gallery) or check the [qualification results](docs/validation-and-evidence.md).

## Architecture

[![An SDK submits work over MCP. The controller selects a receiver, workers claim steps and the Console reads state and evidence through the Admin API.](assets/diagrams/platform.png)](assets/diagrams/platform.png)

*Conceptual architecture · An SDK submits work over MCP. The controller selects a receiver, workers claim steps and the Console reads state and evidence through the Admin API.*

Clients and hosted functions can use different languages. A published directed acyclic graph (DAG) defines dependencies. The Runtime can admit new child graphs within the parent’s limits, keep the results and deliver a continuation after a receiver change.

[![.NET SDK](assets/badges/net-sdk1.svg)](docs/sdk-and-mcp.md#net) [![TypeScript SDK](assets/badges/typescript-sdk1.svg)](docs/sdk-and-mcp.md#typescript) [![Python SDK](assets/badges/python-sdk1.svg)](docs/sdk-and-mcp.md#python)

## Explore the platform

![Execute, distribute and verify](assets/sections/platform.png)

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

## Recorded engineering evidence

[![36/36 adversarial](assets/badges/36-36-adversarial2.svg)](docs/validation-and-evidence.md#native-adversarial-recovery-matrix) [![28/28 dynamic](assets/badges/28-28-dynamic2.svg)](docs/validation-and-evidence.md#governed-delegation) [![37/37 Docker SDK](assets/badges/37-37-docker-sdk2.svg)](docs/validation-and-evidence.md#hosted-execution)

| Recorded scope | Result |
|---|---|
| [Parent replay proofs](docs/validation-and-evidence.md#native-adversarial-recovery-matrix) | 1,296 of 1,296 across 72 cycles |
| [Governed delegation](docs/validation-and-evidence.md#governed-delegation) | 14 check families per pool model |
| [Docker interoperability](docs/validation-and-evidence.md#hosted-execution) | 9 client and worker language pairs |
| [Document workflow](docs/artifacts-and-large-payloads.md#local-process-pool) | 15 steps per execution across three SDK clients |

> [!NOTE]
> Each row describes a separate qualification scope. The results measure execution behavior in recorded environments. Deployment sizing and service objectives require workload-specific testing.

## Inside the Control Center

![Observe, trace and inspect](assets/sections/console.png)

These sanitized demonstration views show separate observations. Select an image to read the original resolution. Black masks conceal identifying details.

[![Operational pulse](assets/screenshots/operational-pulse.webp)](assets/screenshots/operational-pulse.webp)

*Pulse aligns measured activity, available slots and verified pending work. Gaps remain unobserved.*

[![Recursive run evidence](assets/screenshots/recursive-run-evidence.webp)](assets/screenshots/recursive-run-evidence.webp)

*Four completed executions form a three-level hierarchy. The event timeline still reports bounded coverage.*

[![DAG Explorer historical snapshot](assets/screenshots/live-dag-explorer.webp)](assets/screenshots/live-dag-explorer.webp)

*DAG Explorer displays a historical snapshot with 51 steps. The selected completed step lists its dependencies.*

[View all eleven sanitized demonstration screens](docs/live-control-center.md#gallery) · [Investigate an incident](docs/observability-and-forensics.md)

---

## Reading paths

- **Evaluate the platform** · [Application patterns](docs/application-patterns.md) → [Validation and evidence](docs/validation-and-evidence.md)
- **Design an integration** · [SDKs and MCP](docs/sdk-and-mcp.md) → [Hosted functions](docs/hosted-multilanguage-execution.md) → [Artifacts and large payloads](docs/artifacts-and-large-payloads.md)
- **Operate a fleet** · [Distributed control plane](docs/distributed-control-plane.md) → [Runtime pools](docs/runtime-pools.md) → [Live Control Center](docs/live-control-center.md)
- **Explore the engineering** · [Technology stack](docs/technology-stack.md) → [Complete guide index](docs/index.md)

## Availability and demonstration

The implementation is private and remains subject to its applicable license terms. Access to source, package distribution and deployment are arranged separately.

The package results describe local installations. For a technical demonstration of governed delegation, recovery or replay, contact [Marco Marano](https://github.com/mmarano2k14).

<details><summary>Technology marks</summary>

The badges identify technologies used in the documented profiles. The marks belong to their respective owners. Redis is a registered trademark of Redis Ltd. Any rights therein are reserved to Redis Ltd. Kubernetes is a registered trademark of The Linux Foundation. The .NET logo is copyright of the .NET authors. Python and its logo are trademarks of the Python Software Foundation. The Redis, Kubernetes, TypeScript and Python badges use artwork from Simple Icons 13.21.0. No endorsement is implied.

</details>
