# Artifacts and large payloads

[Guide index](index.md) · [Executive overview](../README.md) · [Architecture](architecture.md) · [Engineering evidence](validation-and-evidence.md) · [Live console](live-control-center.md)

**How do binary documents cross a workflow without bloating the queue?**

[![Large Artifacts](../assets/badges/large-artifacts0.svg)](#from-upload-to-output)

[![The provider stores verified bytes. A prepared reference enters the DAG and the output requires a separate authorized download.](../assets/diagrams/artifacts.png)](../assets/diagrams/artifacts.png)

*Follow the reference from verified upload to submission. MCP carries the command. Submitting the reference does not implicitly transfer the file bytes.*

**Can the caller open the output?** In the [cross-tenant checks](#dedicated-host-results), four denied downloads left the destination unchanged. Compare the authorization decision with the digest checks on successful reads.

A document can be much larger than the command that schedules its analysis. The Runtime can carry a small immutable reference through admission and fetch the bytes only for an authorized consumer. Compaction of a retained inline value solves a separate storage problem.

## From upload to output

| Boundary | What crosses it |
|---|---|
| Transfer | An authorized producer sends bytes. The catalog tracks an opaque reference, content type, display name, length and integrity digest. A provider stores the body. |
| Seal and commit | Verify completeness and content, reconcile prior receipts and confirm readback. A conflicting retry cannot replace committed content. |
| Prepare | Bind an inline value or immutable input references to the execution intent. Automatic input can move a large document to the artifact path. |
| Publish and submit | The client selects a pinned DAG and submits the prepared input over MCP. The server checks actor, tenant, publication and admission rights. |
| Dispatch | The assigned receiver establishes the first owner. A native root can resolve the input directly. In the dedicated child workflow, the parent selects which inputs the child may read. |
| Retrieve | Read terminal status and output descriptors. Authorize the download separately and verify length and digest before using it. |

> [!IMPORTANT]
> An upload receipt confirms storage. An admission receipt confirms accepted work. Only the execution result tells the caller how the DAG ended.

## Resume a bounded transfer

The versioned transfer contract uses 128 KiB chunks and at most 8,192 chunks, a 1 GiB protocol ceiling subject to lower provider and deployment limits. Retained chunk receipts allow a sender to check progress after a disconnect. Reconcile unknown writes before continuing. The tested storage path includes a local filesystem provider. The 1 GiB figure describes the transfer contract. Observed file sizes appear below.

## Direct root or delegated input?

A direct-root DAG binds the document to its own immutable preparation. An ordinary submission can then enter the native queue without a wrapper child. In the separately qualified parent and child path, a child receives a selected set of inputs tied to its own execution. Parent ownership alone cannot grant a worker access to unrelated attachments.

## Dedicated host results

Across two isolated cross-tenant scenarios, .NET and TypeScript each produced one successful and one failed root. All three SDKs compared root and child identity, terminal status, result hash and descriptor across twelve readbacks. Six successful downloads each verified 1,048,579 bytes. Failed roots exposed no binary output. Four refused cross-tenant downloads left the destination bytes unchanged. Repeating an admission or changing the prepared input was also refused.

A separate automatic input exercise used .NET, TypeScript and Python producers. Each bound a 379,204-byte JSON document plus two three-byte attachments. The recorded logical input was 379,210 bytes. Changed input failed the immutable binding check.

## Local process pool

Four separate exercises used the local Docker ProcessHostPool.

- **Inline baseline.** Each SDK completed an inline execution and read the terminal result and Watch snapshot.
- **Transfer.** Python uploaded for TypeScript, TypeScript for .NET and .NET for Python. All three readers verified the 379,204-byte test content.
- **Native document DAG.** Each SDK completed its own 15-step execution with a 379,204-byte document and retained a terminal Watch snapshot. Each input held **379,003 bytes** of packet content plus JSON structure. Fourteen Python stages processed the packets. The final step published the count, byte total and digest, which the client checked against an independently computed result.
- **Live input.** Each client followed a separate inline wait through input acceptance and completion. This is the live Watch witness. The document receipts establish terminal snapshots.

## After result acceptance

A dedicated Release run exercised automatic dispatch to an external Python worker and projected success onto the shared run. Separate terminal checks covered a business refusal with an applied failure receipt and cancellation after ownership but before the first Python call.

In a disposable loopback restart scenario, the receiver stopped after accepting a Python result and before waking the DAG. The reported recovery retained one execution and one claim, with 14 dispatches and 14 applied receipts. This scenario measures the continuation boundary independently of physical pool loss.

## What an operator can see

Console contract and fixture checks cover original input size and an on-demand Artifact Explorer with scoped descriptors and owner-verified download. The metadata view can show input slots for an authorized root without exposing their content. A download requires separate owner authorization. The gateway checks access during transfer. A terminal result digest covers the JSON result, while a binary digest covers the file. A failed root with a confirmed absence of binary output is distinct from an unavailable read.

These Console checks used contracts and fixtures. The [Console gallery](live-control-center.md) shows execution evidence and step retention. The diagram above illustrates the artifact path.

---

Related reading · [SDKs and MCP](sdk-and-mcp.md) · [Live Control Center](live-control-center.md)

← [Hosted functions](hosted-multilanguage-execution.md) · [All guides](index.md) · [Governance and tenant isolation](governance-and-tenant-isolation.md) →
