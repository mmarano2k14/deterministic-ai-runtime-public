# SDKs and MCP

[Guide index](index.md) · [Executive overview](../README.md) · [Architecture](architecture.md) · [Engineering evidence](validation-and-evidence.md) · [Live console](live-control-center.md)

**How does a client reconnect after losing a submission response?**

[![MCP Streamable HTTP](../assets/badges/mcp-streamable-http0.svg)](#publication-control-and-observation)

[![All nine combinations of .NET, TypeScript and Python clients and workers were exercised within the Docker ProcessHostPool suite.](../assets/diagrams/languages.png)](../assets/diagrams/languages.png)

*Pick the caller by row and the hosted function by column. The nine pairs are part of the [37 Docker scenarios](validation-and-evidence.md#hosted-execution).*

**Lost the response?** Start with the [original submission key](#a-client-loses-its-connection). Once you have an execution receipt, read status and then the terminal result in [.NET](#net), [TypeScript](#typescript) or [Python](#python). A client can observe work written in any of the tested worker languages.

[![.NET SDK](../assets/badges/net-sdk1.svg)](sdk-and-mcp.md#net) [![TypeScript SDK](../assets/badges/typescript-sdk1.svg)](sdk-and-mcp.md#typescript) [![Python SDK](../assets/badges/python-sdk1.svg)](sdk-and-mcp.md#python)

Inbound Model Context Protocol (MCP) over Streamable HTTP exposes authenticated publication, control and observation. Outbound MCP is a different conversation. A step invokes a tool and must reconcile the effect if the response is uncertain.

## From definition to admission

The three SDKs are independent client packages. The application builds a typed graph with versioned functions, declares dependencies and validates static child definitions. The server compiles the publication, resolves the function bindings and checks the caller’s authority. Submission refers to the immutable publication. The admission receipt lets another process resume observation by the original key.

### Check an existing execution

Each example takes an authenticated client with read access and the original submission response containing an execution ID. If you only have a queue acknowledgement, reconcile admission first. Use the snippets inside asynchronous functions. Each function receives the client and receipt described below.

Each snippet observes once. A terminal result can describe success, failure or cancellation. Inspect its status before using any output. A nonterminal observation leaves the result as `null` or `None`. Keep the receipt and check again later. Ending observation leaves the work running or waiting. Cancelling the workflow requires a separate authorized command.

## .NET

The .NET client (`Multiplexed.AI.Sdk`) exposes typed contracts through a base interface and additional capability interfaces. A service can validate a static definition with nested children before sending it to the authoritative compiler.

<details><summary>Read a terminal result with the .NET client</summary>

Use `IAiSdkClient client` and `AiSdkExecutionSubmissionResponse receipt`. Import the SDK execution contracts and alias `AiSdkExecutionStatus` as `Status`.

```csharp
var id = receipt.ExecutionId;
var state = await client
    .ObserveExecutionAsync(id);

var result = state.Status is
    Status.Completed or Status.Failed
    or Status.Cancelled
    ? await client
        .GetExecutionResultAsync(id)
    : null;
```

</details>

## TypeScript

The TypeScript package (`@multiplexed/ai-sdk`) also serves JavaScript consumers. A Node application can retain a submission key and Watch cursor, reconnect from another process and check the terminal result separately.

<details><summary>Read a terminal result with the TypeScript client</summary>

Use `client: AiSdkClientInterface` and `receipt: AiSdkExecutionSubmissionResponse` from the TypeScript SDK.

```typescript
const id = receipt.executionId;
const { status } = await client
  .observeExecution(id);

const terminal = [
  "Completed", "Failed", "Cancelled"
];
const done = terminal.includes(status);
const result = done
  ? await client
      .getExecutionResult(id)
  : null;
```

</details>

## Python

The Python SDK (`multiplexed-ai-sdk`) drives the documentary research example. A new observer can follow the original receipt, inspect descendants and submit an authorized decision for the current wait.

<details><summary>Read a terminal result with the Python client</summary>

Use `client: AiSdkClient` and `receipt: AiSdkExecutionSubmissionResponse` from `multiplexed_ai_sdk`. Import `AiSdkExecutionStatus` as `Status`.

```python
eid = receipt.execution_id
observe = client.observe_execution
read = client.get_execution_result
state = await observe(eid)

result = None
if state.status in (
    Status.COMPLETED,
    Status.FAILED,
    Status.CANCELLED,
):
    result = await read(eid)
```

</details>

## Publication, control, and observation

The shared protocol contains **18 wire operations** in the recorded shared manifest. Artifact transport has its own qualification scope.

| Capability | Operations |
| --- | --- |
| Publish and submit | Publish an immutable pipeline. Submit a durable execution. |
| Observe and retrieve | Read current observations. Consume Watch. Retrieve the result. |
| Control | Cancel, pause, resume, and submit input through the supported legacy control path. |
| Reconcile admission | Read the original root submission. Read an exact child intent's admission. |
| Propose child work | Submit a compatible external child intent to an enabled host. |
| Handle versioned waits | Read the current wait. Submit input for its exact identity. |
| Inspect hierarchy | Read the original tree schema or the expansion-aware tree schema. |
| Validate retained work | Read replay readiness. Request audit replay of the authorized published root. |

The two tree schemas share a client method selected by the request schema. The .NET client (`Multiplexed.AI.Sdk`) exposes additional capabilities through explicit interfaces beside its base interface.

`observe` reads a point-in-time projection. `watch` provides an ordered public observation stream with cursor, resume, and resynchronization behavior. A new authorized client can reconnect to an existing execution rather than resubmitting its work.

An observer's timeout or cancellation ends that client's observation. An already issued request can still finish asynchronous cleanup. Durable cancellation remains a separate operation under server authority.

Nine protocol operations are eligible for bounded automatic safe-read retries. The other nine commands are not automatically retried. Server-side idempotency and transport retries remain distinct, particularly after an unknown acknowledgement.

## Across the three clients

| Operation | Recorded client scope |
|---|---|
| Typed publication, submission, Watch and result | .NET, TypeScript and Python standard clients |
| Pause, resume, cancel and versioned input | Shared control contracts in all three. Each client also completed the separate live approval exercise. |
| Tree, child intent and admission reads | All three on a host with governed delegation enabled |
| Readiness and audit replay | All three address an authorized published root |
| Artifact upload and download | All three in the [local transfer ring](artifacts-and-large-payloads.md#local-process-pool) |

The shared contract describes available calls. Each recorded exercise has its own client, worker and host scope. In the governed profiles, all three reconciled child intent against the native identity and pinned definition. Journal inspection is a separate diagnostic capability. A prepared invocation, a lease, a retained result and an applied continuation each answer a different question.

## A client loses its connection

```text
publish(validated_definition)
prepare(immutable_inputs)
submit_once(
    publication, prepared_inputs, key
)
on_lost_response:
    reconcile_original_admission(key)
watch_authorized_execution(
    receipt, cursor
)
read_result_and_provenance(receipt)
```

This pseudocode describes the client lifecycle. Readiness and audit replay target the published root. Publication, child intent, tree versions and artifact capabilities depend on the selected server contract. A failed read is never sufficient reason to issue a fresh submission.

See [offline package results](validation-and-evidence.md#installed-clients) and the [three-client transfer ring](artifacts-and-large-payloads.md#local-process-pool).

---

Related reading · [Artifacts and large payloads](artifacts-and-large-payloads.md) · [Human review](human-in-the-loop.md)

← [Crash recovery](resilience-and-recovery.md) · [All guides](index.md) · [Hosted functions](hosted-multilanguage-execution.md) →
