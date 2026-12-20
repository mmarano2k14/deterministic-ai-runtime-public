# Application patterns

[Guide index](index.md) · [Executive overview](../README.md) · [Architecture](architecture.md) · [Engineering evidence](validation-and-evidence.md) · [Live console](live-control-center.md)

**Where do model choice, human judgment and tool calls fit?**

[![Agent workflows](../assets/badges/agent-workflows0.svg)](#interactive-ai-agent-with-human-review)

[![The application chooses how to resolve conflicting figures. The Runtime checks the proposed child and records decisions.](../assets/diagrams/application.png)](../assets/diagrams/application.png)

*The source may justify a correction or leave the discrepancy open. The application interprets the finding. The Runtime preserves the path to that finding.*

The report is an illustration. The [documentary application](#documentary-research-with-dynamic-child-dags) and the [interactive review](#interactive-ai-agent-with-human-review) exercise these capabilities in separate settings.

## Interactive AI agent with human review

The interactive SDK demonstration combines a Runtime-native model step, Child DAG delegation, a human review boundary, a final model step, result retrieval, and deterministic replay.

External .NET, TypeScript, and Python consumers use the same public contract. The recorded live paths include ProcessHostPool over HTTP and KubernetesPool over HTTP, with authentication, immutable publication, durable execution, and continuation on the same identity after human input.

This example demonstrates that an AI interaction can include delegated work and a human decision while retaining a durable execution history that remains inspectable afterward.

## Documentary research with Dynamic Child DAGs

The Python documentary application receives a question, a bounded corpus, required topics, child limits, and an optional review requirement. It inspects small structured UTF-8 documents, extracts facts expressed as `topic: value`, and attaches those findings to retained child results.

Missing topics or contradictory facts can lead the parent to request another source. The final report includes the inspected sources, conclusions, unresolved topics, contradictions, and decision history. The submitting client can close and another process can later observe the same mission from its receipt.

The default selection policy is deterministic. An optional local-model witness chooses the initial permitted document. Inspection and subsequent continuation follow explicit worker rules. This keeps the role of inference clear while demonstrating result-driven delegation, budget refusal, Human Approval, retained results, and replay.

## Evidence-driven Runtime investigation

A separate analysis application examines bounded execution evidence, proposes an experiment, evaluates it against deterministic policy, and asks for explicit human approval. The approved experiment executes as durable child work and its result is verified.

The investigation can stop when the evidence is conclusive or propose another materially useful experiment subject to the same policy and approval boundaries. It demonstrates how application-level reasoning can guide Runtime execution without changing the engine's authority.

## Document processing with artifacts

Imagine reviewing a large supplier report. Upload the source once, bind the reference to a published graph and let a child check a disputed figure. A reviewer can authorize a follow-up. Return the signed-off report as an output reference and verify its digest on download. This example combines the [tested artifact primitives](artifacts-and-large-payloads.md) into an illustrative business workflow.

## Where inference happens

| Decision | Responsible party |
|---|---|
| Which model should examine the discrepancy? | Application code or its configured step selects the integration. The documentary example can use a local model for the first selection. |
| Who produces and interprets the answer? | The configured model performs inference. Application logic interprets the output and can propose a tool call or a child. |
| What if a tool call times out? | The calling step needs [effect evidence](persistence-replay-and-audit.md#when-a-tool-may-already-have-acted) before repeating an uncertain action. A model recommendation cannot settle whether the tool already acted. |

## Integrating an agent framework

Keep conversation memory, retrieval strategy and model selection in the application when they express domain knowledge. A retrieval step can combine local indexes with an external model, or use a local provider for a bounded selection task. Put admission, waits, retry budgets, tool receipts and execution history under Runtime control. The application can then explain both the model’s recommendation and the authorized action that followed.

---

Related reading · [Governed delegation](agentic-orchestration.md) · [Artifacts and large payloads](artifacts-and-large-payloads.md)

← [Live Control Center](live-control-center.md) · [All guides](index.md) · [Validation and evidence](validation-and-evidence.md) →
