# Documentation

[Executive overview](../README.md) · [Architecture](architecture.md) · [Engineering evidence](validation-and-evidence.md) · [Live console](live-control-center.md)

[![An SDK submits work over MCP. The controller selects a receiver, workers claim steps and the Console reads state and evidence through the Admin API.](../assets/diagrams/platform.png)](../assets/diagrams/platform.png)

*Conceptual architecture · An SDK submits work over MCP. The controller selects a receiver, workers claim steps and the Console reads state and evidence through the Admin API.*

## Choose a route

[Execution and control](#execution-and-control) · [Integration and authority](#integration-and-authority) · [Operations and evidence](#operations-and-evidence)

| Reader | Start here |
|---|---|
| Technology leader | [System boundaries](architecture.md) → [Applications](application-patterns.md) → [Validation](validation-and-evidence.md) |
| Architect | [Control plane](distributed-control-plane.md) → [Pools](runtime-pools.md) → [Isolation](governance-and-tenant-isolation.md) |
| Application engineer | [SDKs](sdk-and-mcp.md) → [Artifacts](artifacts-and-large-payloads.md) → [Review](human-in-the-loop.md) |
| Operator | [Gallery](live-control-center.md#gallery) → [Recovery](resilience-and-recovery.md) → [Forensics](observability-and-forensics.md) |

## Find a specific result

- [Which SDKs exchanged files?](artifacts-and-large-payloads.md#local-process-pool)
- [How did the parent resume after a crash?](agentic-orchestration.md#two-failures-around-a-wake)
- [What did the 37 Docker scenarios cover?](validation-and-evidence.md#hosted-execution)
- [Which view shows a historical DAG?](live-control-center.md#graph-and-step-inspection)

## Execution and control

| Guide | Question |
|---|---|
| [Architecture](architecture.md) | Who decides whether a proposed action can run? |
| [Deterministic execution](deterministic-execution.md) | How does a graph converge when parallel steps finish out of order? |
| [Governed delegation](agentic-orchestration.md) | How can a parent request more work without holding a worker slot? |
| [Human review](human-in-the-loop.md) | What keeps an approval attached to the proposal a person saw? |
| [Distributed control plane](distributed-control-plane.md) | How does a queued request reach one authorized receiver? |
| [Runtime pools](runtime-pools.md) | What survives the loss of a process, a host or a Pod? |
| [Crash recovery](resilience-and-recovery.md) | Which work resumes when its owner disappears? |

## Integration and authority

| Guide | Question |
|---|---|
| [SDKs and MCP](sdk-and-mcp.md) | How does a client reconnect after losing a submission response? |
| [Hosted functions](hosted-multilanguage-execution.md) | Can a TypeScript client run a pinned Python function? |
| [Artifacts and large payloads](artifacts-and-large-payloads.md) | How do binary documents cross a workflow without bloating the queue? |
| [Governance and tenant isolation](governance-and-tenant-isolation.md) | Where are tenant scope and execution rights checked? |
| [Application patterns](application-patterns.md) | Where do model choice, human judgment and tool calls fit? |

## Operations and evidence

| Guide | Question |
|---|---|
| [Persistence and replay](persistence-replay-and-audit.md) | Can an auditor check the result without calling the model again? |
| [Observability and forensics](observability-and-forensics.md) | Which records explain a change of owner? |
| [Live Control Center](live-control-center.md) | How does an operator move from fleet activity to a single step? |
| [Validation and evidence](validation-and-evidence.md) | Which scenarios ran, on which topology, and what did they measure? |
| [Technology stack](technology-stack.md) | Which components coordinate, execute and retain the work? |

---

[Executive overview](../README.md) · [Architecture](architecture.md) · [Engineering evidence](validation-and-evidence.md) · [Live console](live-control-center.md)
