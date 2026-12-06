# Deterministic AI Runtime

## Durable AI workflows. Governed agent delegation. Recoverable distributed execution.

**An AI execution platform combining Dynamic Child DAGs, Human Approval, independent SDKs, reusable Runtime Pools, Kubernetes hosting, crash recovery, deterministic replay, and a live Administration Console.**

Deterministic AI Runtime provides the execution infrastructure for applications that need to coordinate models, tools, code, and people over time. It gives work a durable identity, manages its dependencies and ownership, preserves accepted results, and supports continuation when a client disconnects or physical execution capacity is replaced.

An agent can propose additional work after receiving a result. A workflow can wait for a human decision. A Runtime instance can fail while other instances continue. An operator can follow the original execution through its descendants, placement history, recovery, and retained evidence.

The application supplies its reasoning and business decisions. The Runtime makes those decisions part of a controlled, observable execution lifecycle.

**Deterministic** describes execution identity, ownership, state transitions, and validation of retained results. Model responses can remain probabilistic; the system records the decisions and outputs that actually participated in the execution.

---

### Explore the platform

[Architecture](#architecture) · [Dynamic Child DAGs](#dynamic-child-dags) · [Human Approval](#human-approval) · [SDKs](#independent-sdks) · [Runtime Pools and Kubernetes](#runtime-pools-and-kubernetes) · [Crash Recovery](#crash-recovery) · [Replay](#replay-and-audit) · [Live Console](#live-administration-console) · [Examples](#application-examples) · [Engineering Evidence](#recorded-engineering-evidence)

## Platform at a glance

| Capability | What it enables |
| --- | --- |
| **Durable DAG execution** | Coordinate dependent and parallel operations while retaining their state, outputs, and logical identity. |
| **Dynamic Child DAGs** | Discover and admit additional child workflows in bounded waves, using results from earlier work. |
| **Human Approval** | Pause at a durable decision point, accept an authorized response for that exact wait, and continue the same execution. |
| **Three independent SDKs** | Publish and consume workflows from .NET, TypeScript/JavaScript, and Python through one portable boundary. |
| **Multilanguage workers** | Execute pinned Python, TypeScript, and .NET functions independently of the language used by the client. |
| **Runtime Pools** | Share bounded, reusable capacity across independently registered Runtime instances. |
| **Kubernetes execution** | Host Runtime Pools inside Pods while preserving exact instance routing, hierarchical failure scope, and warm reuse. |
| **Crash recovery** | Recover the affected work under current authority while preserving durable execution identity. |
| **Replay and audit** | Validate retained execution state and causality without repeating recorded business actions in the qualified audit paths. |
| **Live Administration Console** | Inspect Runs, descendants, DAGs, waits, infrastructure, placement, recovery, and retained scenario evidence. |
| **Multi-tenant governance** | Carry tenant context through admission, execution, observation, control, and recovery. |
| **Policy and retention controls** | Govern concurrency, retry, delegation, resource usage, and the lifetime of retained execution material. |

## Why an AI Runtime?

An AI workflow becomes a distributed system as soon as its work spans processes, services, execution hosts, or human decisions. A model response is only one event in that system. The application also needs to know whether the request was accepted, which version of a function is running, whether a child completed, who may resume the parent, and what survives an interruption.

Consider a research agent that examines several sources, delegates contradictory findings to another worker, and asks a person to approve its conclusion. The submitting browser might close while the children are running. A worker might finish just before its receiver disappears. The human response might be committed even though its acknowledgement never reaches the client.

The Runtime represents these situations through durable work identities, explicit state, receipts, and native continuation. It keeps the lifecycle connected across submission, execution, waiting, recovery, and final inspection.

This is useful for agentic applications, document processing, evidence-driven investigations, governed tool use, and other workflows that combine AI with ordinary application code. Models, retrieval systems, business services, and agent libraries can participate through the supported execution and integration boundaries.

The application's intelligence remains its own: planning, model selection, domain knowledge, memory, evaluation, and interpretation of results. The Runtime supplies the execution foundation on which those decisions operate.

## Architecture

The platform separates application interaction, shared orchestration, physical capacity, step execution, persistence, and observation.

```mermaid
flowchart TB
    APP["Applications and agents"] --> SDK[".NET, TypeScript and Python SDKs"]
    SDK --> API["Identity and public execution boundary"]
    API --> CP["Shared Control Plane"]
    CP --> PH["ProcessHostPool"]
    CP --> KP["KubernetesPool"]
    PH --> RT["Registered Runtime instances"]
    KP --> RT
    RT --> DAG["DAG engine"]
    DAG --> WORK["Native steps and pinned functions"]
    WORK -->|"Results and child proposals"| DAG
    CP <--> REDIS["Redis coordination"]
    DAG <--> REDIS
    DAG <--> MONGO["MongoDB records and evidence"]
    DAG --> OBS["Canonical events and authorized reads"]
    OBS --> UI["Live Administration Console"]
    OBS --> SDK
```

This diagram shows responsibilities. It does not require a separate service for every box.

### Shared orchestration, exact execution

The **Control Plane** manages shared submissions, admission, queueing, capacity reservations, Runtime selection, and configured reconciliation. Providers connect it to the chosen execution capacity over the supported local, HTTP, or gRPC paths.

A **Runtime instance** executes the DAG. It evaluates dependencies, acquires claims, applies control gates and policies, invokes work, records transitions, and finalizes the execution. A hosted function is a worker invoked by that lifecycle; it does not become a trusted Runtime instance merely because it executes application code.

The **SDK** publishes, submits, controls, and observes. The **Admin API and Console** expose authorized operational information and supported administration actions. Neither a browser subscription nor an SDK watcher owns the execution.

### State and evidence have different roles

| Component | Responsibility |
| --- | --- |
| **Redis** | Active DAG coordination, shared queues, claims, reservations, registry/capacity state, and atomic conditional transitions. |
| **MongoDB** | Retained execution material, publications, payloads, snapshots, durable invocation records, and evidence stores. |
| **Invocation journal** | Frozen invocation input, assignment and lease authority, accepted results, and continuation obligations. |
| **Failure and recovery records** | Exact incidents, affected work, recovery ownership, and observed transitions. |
| **Ledger, lifecycle, and trace** | Correlated evidence explaining execution decisions, physical history, and causal progression. |

Redis is part of execution authority, not a disposable application cache. MongoDB supplies durable records that remain useful after the original process disappears. Conditional transitions and reconciliation connect these boundaries; a single global transaction across the stores is not assumed.

## Durable execution and identity

A DAG is a graph of operations connected by dependencies. Independent steps can progress concurrently; dependent steps wait for the required state and results. The engine coordinates durable step state, atomic claims, retry, waiting, cancellation, retention, and terminal convergence.

A published run is tied to an immutable publication. Publishing a new function version does not change an existing execution's pinned code or dependencies. Required missing material produces an explicit failure rather than an implicit switch to another implementation.

The identity model separates logical work from the capacity running it:

| Identity | What it identifies |
| --- | --- |
| `TenantId` | The durable tenant boundary. |
| `SharedRunId` | Work accepted by shared orchestration, including work awaiting dispatch. |
| `ExecutionId` | The durable DAG execution. |
| `LocalRunId` | A Runtime-local physical execution attempt. |
| `RuntimeInstanceId` | An independently selectable unit of trusted Runtime capacity. |
| Pool, host, and Pod identities | The physical placement and failure boundaries around that capacity. |
| Child relation and invocation identities | The precise delegated work, function invocation, and continuation. |
| `WaitId` | The exact versioned decision point awaiting external input. |

**A physical attempt can change while the logical execution remains the same.** This is the basis for following work through a replacement receiver without confusing it with a new business request.

Admission also has its own evidence. Applications preserve the original submission key and receipt. If an acknowledgement is lost, they can reconcile that submission instead of blindly creating a second mission. A terminal result, a queue receipt, and an accepted input each answer a different question.

## Dynamic Child DAGs

Dynamic Child DAGs let an execution discover additional work from earlier results while keeping delegation within published rules.

A parent might inspect one document, find a contradiction, request another source, and then delegate a focused verification. A reviewer might ask a specialist child to resolve a remaining issue. The next useful step can become known during execution instead of being fully enumerated at submission time.

### From results to the next wave

A governed publication contains a catalogue of permitted child publications and their immutable references. A discovery function evaluates the available results and proposes a wave of children. The Runtime validates and records the proposal before admitting native child executions.

```mermaid
flowchart TB
    ROOT["Published root, catalogue and limits"] --> DISC["Discovery function examines results"]
    DISC --> INTENT["Proposed child wave"]
    INTENT --> ADMIT["Native admission and identity checks"]
    ADMIT -->|"Accepted"| CHILD["Pinned child executions"]
    ADMIT -->|"Refused"| REFUSAL["Observable admission disposition"]
    CHILD --> RESULTS["Retained child outcomes"]
    RESULTS --> DISC
    DISC -->|"Objective satisfied"| JOIN["Parent continuation and result"]
```

A wave has a call site, generation, and logical child identities. Reconciliation refers to that original intent. A repeated or interrupted request must not silently manufacture an unrelated child or select a different publication version.

The discovery function decides what work would be useful. The Runtime owns the authority to create the children, associate them with the parent, join their results, and schedule continuation.

### Delegation has explicit limits

| Limit or contract | Purpose |
| --- | --- |
| **Maximum depth** | Bound the nesting of descendants. |
| **Maximum waves** | Bound how many rounds of result-driven expansion are allowed. |
| **Children per wave and per root** | Limit local fan-out and the total work attributable to a mission. |
| **Concurrent children** | Control how much delegated work may run at once. |
| **Timeout and inherited deadline** | Keep descendants within the root's execution window. |
| **Input and result contracts** | Constrain the shape and size of exchanged data. |
| **Failure policy** | Select the supported behavior for a failed wave or collected child outcomes. |

These are execution and expansion budgets. Applications can add their own cost or token policies around model use; a child limit is not itself a monetary accounting system.

### Durable waiting, nesting, and continuation

A parent can park while its children execute. Its wait is durable, and it releases the execution capacity that would otherwise be held solely to wait. Child results are retained before the parent's continuation is consumed.

The parent and child reuse the same native queue, claim, control, recovery, and evidence mechanisms as other work. Nested delegation therefore remains part of the original execution hierarchy. A completed child and an unconsumed parent continuation are represented separately, which matters if a failure occurs between them.

The governed qualification includes a **root, child, and grandchild**, with result-driven progression, inherited limits, exact waits, cancellation, receiver replacement, and retained recursive replay across both Runtime Pool models over HTTP and gRPC.

Dynamic expansion is implemented and demonstrated through an explicitly configured, guarded server composition. Its current activation path is qualified in Debug/Test environments; installing a client SDK does not enable it in an arbitrary deployment.

## Human Approval

Human Approval is an execution capability. An application can require a person to review a proposed action, resolve an ambiguity, accept a conclusion, or provide missing information before the workflow proceeds.

The Runtime retains the wait and its identity. The application supplies the review experience and the meaning of the response. After an authorized input is accepted, native wake delivery and control gates determine continuation of the same execution.

```mermaid
sequenceDiagram
    participant R as Runtime
    participant A as Application and SDK
    participant H as Human reviewer
    R->>R: Persist the versioned wait
    A->>R: Read the authorized wait
    R-->>A: Execution identity and WaitId
    A->>H: Present the proposal for this wait
    H-->>A: Approve, reject or clarify
    A->>R: Submit input for the same WaitId
    R-->>A: Input disposition and wake disposition
    R->>R: Continue when native wake is delivered
    A->>R: Observe the same execution
```

### A decision stays attached to the work that was reviewed

The caller submits input for the exact observed `WaitId`. A compatible repeat can confirm the previously accepted input; a conflicting response is refused. A stale response does not become approval of a newer decision point.

If an acknowledgement disappears, the application rereads the retained wait and input state. It keeps uncertainty visible instead of assuming that the decision never arrived. Recovery witnesses include preservation of the original wait and accepted input across an authorized receiver transfer.

Input acceptance, wake handoff, and final completion remain distinct. This lets the application explain whether a decision was recorded, whether continuation was delivered, and whether the mission actually finished.

Pause, resume, and cancellation complement this interaction. Pause is cooperative and can allow already-running work to drain. Durable cancellation is an explicit command. Closing the review browser or timing out an SDK observer does not automatically cancel the workflow.

The Administration Console exposes observed waits, their execution context, and retained evidence. The qualified submission path for a general human decision is the application/SDK interface; the Console's closed scope does not include a general-purpose approval-submission UI.

## Independent SDKs

Applications consume the Runtime through independently packaged clients:

| Client language | Package identity | Role |
| --- | --- | --- |
| **.NET** | `Multiplexed.AI.Sdk` | Typed publication, execution, control, and observation contracts. |
| **TypeScript / JavaScript** | `@multiplexed/ai-sdk` | Typed clients for Node.js application services and integrations. |
| **Python** | `multiplexed-ai-sdk` | Python application, automation, and agent consumers. |

The clients communicate through **MCP Streamable HTTP**. Their portable contracts do not depend directly or transitively on Runtime engine assemblies or private persistence implementations.

**Client language and hosted-function language are independent.** A Python application can publish supported .NET work, and a .NET application can consume Python functions. The recorded Docker matrix exercises all nine client/worker language combinations; Kubernetes evidence has its separately stated scope.

### Publication, control, and observation

The shared protocol contains **18 wire operations**, organized around the application lifecycle:

| Capability | Operations |
| --- | --- |
| Publish and submit | Publish an immutable pipeline; submit a durable execution. |
| Observe and retrieve | Read current observations; consume Watch; retrieve the result. |
| Control | Cancel, pause, resume, and submit input through the supported legacy control path. |
| Reconcile admission | Read the original root submission; read an exact child intent's admission. |
| Propose child work | Submit a compatible external child intent to an enabled host. |
| Handle versioned waits | Read the current wait; submit input for its exact identity. |
| Inspect hierarchy | Read the original tree schema or the expansion-aware tree schema. |
| Validate retained work | Read replay readiness; request audit replay of the authorized published root. |

The two tree schemas share a client method selected by the request schema. The .NET client exposes additional capabilities through explicit interfaces beside its base interface.

### The watcher observes; the Runtime executes

`observe` reads a point-in-time projection. `watch` provides an ordered public observation stream with cursor, resume, and resynchronization behavior. A new authorized client can reconnect to an existing execution rather than resubmitting its work.

An observer's timeout or cancellation ends that client's observation. An already issued request can still finish asynchronous cleanup. Durable cancellation remains a separate operation under server authority.

Nine protocol operations are eligible for bounded automatic safe-read retries. The other nine commands are not automatically retried. Server-side idempotency and transport retries remain distinct, particularly after an unknown acknowledgement.

### Example: submit the human decision that was actually reviewed

The following TypeScript function uses an already authenticated client and a `WaitId` previously shown to the reviewer. The application-defined input must match the workflow's published contract.

```typescript
import type { AiSdkClient } from "@multiplexed/ai-sdk";

export async function submitReview(
  client: AiSdkClient,
  executionId: string,
  reviewedWaitId: string,
  approved: boolean,
) {
  const currentWait = await client.getExecutionWait(executionId);

  if (currentWait.waitId !== reviewedWaitId) {
    throw new Error("The reviewed wait is no longer current.");
  }

  const response = await client.submitExecutionWaitInput(executionId, {
    waitId: reviewedWaitId,
    input: { approved },
  });

  return {
    inputDisposition: response.disposition,
    wakeDisposition: response.wakeDisposition,
  };
}
```

The caller examines both dispositions and continues observing the original execution. It does not report completion merely because the input was accepted. The Runtime still checks authorization, wait state, repeated input, and conflicts.

Standard NuGet, npm, and wheel archives have been installed and tested locally. Their package identities are shown here for clarity; public registry distribution is a separate release decision.

## Runtime Pools and Kubernetes

The Runtime separates the execution contract from the physical hosting model. The same logical work can be managed through local instances, real processes, or Kubernetes-hosted capacity using the corresponding configured providers.

| Hosting model | Physical structure | Transport and reuse |
| --- | --- | --- |
| **Local** | Runtime inside the hosting process. | Local dispatch. |
| **Process** | Standalone external Runtime process. | HTTP or gRPC. |
| **Kubernetes** | Standalone Runtime hosted in a Pod/Service topology. | HTTP or gRPC. |
| **ProcessHostPool** | Parent ProcessHosts containing multiple independently registered Runtime processes. | HTTP or gRPC; bounded, reusable capacity. |
| **KubernetesPool** | Pods containing multiple independently registered Runtime processes. | HTTP or gRPC; bounded Pod and per-Pod capacity, with warm reuse. |

### ProcessHostPool

A ProcessHost is a parent hosting boundary. Each child Runtime has its own identity, registration, capacity, and exact route. The Control Plane can select one child without treating the entire host as a single interchangeable worker.

This creates two different failure scopes. If one child Runtime disappears, its healthy siblings and parent host can remain in service. If the ProcessHost disappears, the exact membership under that host defines the affected work. Replacement capacity is registered through the existing native path.

Healthy capacity can stay warm between execution cycles. Work does not require rebuilding the entire pool for every mission, and replacement is tied to the failed boundary rather than unrelated arrivals.

### KubernetesPool

KubernetesPool applies this hierarchy inside Kubernetes. A Pod is the physical infrastructure boundary; the Runtime instances inside it remain independently selectable execution capacity.

The implementation and retained scenarios cover:

- bounded numbers of Pods and Runtime instances per Pod;
- Pod/Service readiness and registration before use;
- HTTP and gRPC dispatch to the intended Runtime instance;
- loss and replacement of one in-Pod Runtime while its siblings survive;
- full Pod loss and recovery of the exact failed membership;
- external Pod deletion in the recorded qualification scenarios;
- warm reuse of healthy Pod capacity;
- retained placement, failure, recovery, and replay evidence.

The transport preserves the selected `RuntimeInstanceId`. It must not silently redirect an exact-runtime command to a healthy sibling. The Pod identity, route incarnation, and execution identity answer separate questions.

### Simultaneous pools and shared admission

One Control Plane can operate ProcessHostPool and KubernetesPool concurrently in the qualified composition. Work assigned to a pool retains that placement boundary. The simultaneous-pool witnesses include both receiver-loss directions and cancellation of Kubernetes work while ProcessHost work remains intact.

Shared admission and durable queueing manage pressure when capacity is unavailable. Registry, reservations, configured bounds, and provider-backed scale-out determine how capacity becomes available. A fulfilled scale-out request returns the original shared work to the native dispatch path.

Runtime hosting, internal transport, and function isolation are separate dimensions. A Kubernetes Runtime Pool does not automatically turn every published function into a sandbox Pod. Broader multi-node scaling and infrastructure failover need their own deployment evidence.

## Crash Recovery

Crash recovery is organized around durable work and exact failure scope. The system must distinguish a failed physical receiver from the execution it was carrying, and identify which other work was never affected.

### Recover the original work

For an in-flight DAG, recovery retains the original `ExecutionId` while physical placement or the local attempt can change. Work that was accepted but lost from a process-local queue is redispatched from its durable shared identity.

A typical recovery path is:

1. Record the failed Runtime or host boundary and remove unsafe capacity from selection.
2. Identify the exact affected membership and work inventory.
3. Acquire the native recovery authority for that inventory.
4. Establish or select authorized replacement capacity.
5. Resume existing execution state or redispatch undispatched shared work.
6. Record the transition and verify the resulting state and retained evidence.

Multiple observers may see the same failure. Mutation remains protected by claims, leases, epochs, and conditional state changes. A late worker result cannot grant an obsolete receiver permission to advance the DAG.

### Different failures require different handling

| Failure boundary | Intended recovery behavior |
| --- | --- |
| **Client or observer disconnect** | Continue admitted work and allow later authorized observation. |
| **One Runtime inside a pool** | Recover its affected work while retaining healthy siblings and their parent boundary. |
| **Entire ProcessHost or Pod** | Recover the exact failed membership and provision replacement capacity as required. |
| **Hosted result retained before interruption** | Reconcile and apply the accepted result through native continuation without treating it as a new logical invocation. |
| **Input accepted before wake delivery** | Preserve the original wait/input and reconcile native handoff under current authority. |
| **Control Plane restart** | Reconcile retained work in the specific single-Control-Plane configurations and interruption boundaries that were qualified. |

Failure detection and successful recovery are separate facts. The Console can show a recorded incident before a completion transition exists. Forensics ties the original work, failed receiver, successor, and outcome together.

The recovery model is deliberately explicit about uncertainty. If an external service may already have performed an action, an expired lease or missing response alone is not permission to repeat it. That outcome must be handled through the supported effect evidence and reconciliation boundary.

## Replay and audit

Recovery continues unfinished work. Replay examines retained execution state and the decisions and results that led to it.

The public replay path validates an existing authorized published root. It does not create another mission. In the qualified audit paths, recorded model outputs and tool results are reused without new discovery, worker dispatch, or repetition of the recorded external action.

### What replay checks

Retained evidence can include the terminal snapshot, deterministic fingerprint, DAG and step state, payload references, publication pins, child relations, invocation outcomes, and causal records. Governed recursive replay additionally checks retained expansion waves, their order, inherited limits, and descendant results.

This makes replay useful after normal completion and after recovery. It can test whether the retained execution is internally consistent without asking the model to reproduce its original answer.

**Replay readiness** reports the observed structural readiness of retained replay evidence. It is a bounded read: it does not verify every external artifact byte, repair missing evidence, or guarantee future readiness. Native snapshot restoration is a separate Runtime control operation.

### Evidence has several complementary views

| View | Question it helps answer |
| --- | --- |
| **Decision Ledger** | Which execution and control decisions were recorded? |
| **Runtime Lifecycle Journal** | Which hosts, Pods, instances, and placements existed over time? |
| **Recovery Forensics** | Which work was affected, how was it transferred, and what completed? |
| **Trace and execution evidence** | How do operations, results, and events relate causally? |
| **Snapshots and fingerprints** | Does retained terminal state satisfy the replay checks? |

Public replay remains addressed to the published root. Descendants can be inspected through their authorized observation, result, and tree surfaces. The richer governed evidence does not imply unrestricted replay of arbitrary native child IDs.

## Live Administration Console

The **Next.js / React Administration Console** is the operational interface to the Runtime. It connects logical work with live observations, retained execution material, physical placement, and recovery evidence within the operator's authorized scope.

It provides more than a final success/failure list. An operator can follow a root Run, see new descendants appear, keep the selected child in focus, open its exact DAG, understand an observed wait, and inspect the receiver involved in recovery.

### Main workspaces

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

### Real-time updates with source context

SignalR notifications invalidate relevant observations; authorized REST reads supply the displayed state and freshness. The browser remains a consumer of server-authorized projections.

The hierarchy supports exact execution selection as child work is appended. Navigation links preserve the chosen execution rather than opening an approximate or similarly named receiver. Browser refresh and return navigation restore supported context through authorized rereads.

An active DAG can be available in Redis before a terminal snapshot is written to MongoDB. The Console can display the authorized graph while identifying missing relation or trace projections separately. A missing optional source and an access denial remain different outcomes.

### From a waiting agent to a recovery investigation

For a dynamic mission, an operator can inspect the root and its descendants, examine available child results, identify a durable wait, and follow the later continuation. If a receiver fails, the same investigation can connect the logical work to its recorded failure and successor evidence.

Partial tree coverage is shown as partial. A retained placement is presented as history rather than proof of current ownership. A recovery record is distinguished from a completed recovery transition. These details help explain what the system actually observed instead of inferring completion from a connected socket or a historical graph.

Application interfaces use the SDK for Human Approval. The Console supplies the operational visibility around that decision and its effect on the execution.

## Governance, isolation, and extensibility

### Multi-tenant context survives asynchronous execution

Tenant and authorization context is captured before work leaves its original request. It remains available during queueing, dispatch, child continuation, background reconciliation, and recovery.

Admission, reservations, capacity selection, control, and evidence access apply their server-owned scope checks. Knowing an execution ID, selecting a pool in a browser, or supplying a tenant label does not independently grant authority.

The architecture supports shared, dedicated, and hybrid Runtime isolation models. Workload isolation is carried through typed context and native ownership rather than inferred from names. Recorded multi-tenant recovery scenarios include unaffected tenant work and checks against cross-tenant recovery/evidence leakage.

### Policies guide decisions; native transitions apply them

Configuration defines topology and operating bounds. Policies supply supported execution decisions. Plugins and hosted functions perform domain work.

Policy areas include concurrency, retry, delegation, admission, retention, and resource handling at their corresponding checkpoints. Hosted custom `Concurrency`, `Retry`, and `Delegation` policies have supported family contracts; retention remains a native capability. Extensibility therefore does not transfer lifecycle ownership to an arbitrary function.

Concurrency can be limited at relevant scopes such as provider, model, operation, execution, pipeline, step, or instance. Retention and payload externalization keep hot working state bounded while preserving access to retained material through the supported resolvers.

### Pinned multilanguage execution

Python and TypeScript sources and compiled .NET assemblies execute against immutable publication and dependency material. Supported packaging includes Python wheel bundles, locked Node bundles, and managed .NET assembly closures. Runtime execution does not dynamically resolve packages from a public registry.

The invocation journal separates function launch, result acceptance, and result application. This matters when a function finishes near a failure or while its parent is transitioning into a durable wait.

Trusted-process execution and container isolation have different contracts. The selected container path applies explicit platform and resource restrictions; it is not a universal claim that every Runtime hosting mode provides hostile-code isolation.

## Application examples

The examples show different ways to compose the Runtime. Their intelligence and business rules belong to their applications; they reuse the common execution lifecycle.

### Interactive AI agent with human review

The interactive SDK demonstration combines a Runtime-native model step, Child DAG delegation, a human review boundary, a final model step, result retrieval, and deterministic replay.

External .NET, TypeScript, and Python consumers use the same public contract. The recorded live paths include ProcessHostPool over HTTP and KubernetesPool over HTTP, with authentication, immutable publication, durable execution, and continuation on the same identity after human input.

This example demonstrates that an AI interaction can include delegated work and a human decision while retaining a durable execution history that remains inspectable afterward.

### Documentary research with Dynamic Child DAGs

The Python documentary application receives a question, a bounded corpus, required topics, child limits, and an optional review requirement. It inspects small structured UTF-8 documents, extracts facts expressed as `topic: value`, and attaches those findings to retained child results.

Missing topics or contradictory facts can lead the parent to request another source. The final report includes the inspected sources, conclusions, unresolved topics, contradictions, and decision history. The submitting client can close and another process can later observe the same mission from its receipt.

The default selection policy is deterministic. An optional local-model witness chooses the initial permitted document; inspection and subsequent continuation follow explicit worker rules. This keeps the role of inference clear while demonstrating result-driven delegation, budget refusal, Human Approval, retained results, and replay.

### Evidence-driven Runtime investigation

A separate analysis application examines bounded execution evidence, proposes an experiment, evaluates it against deterministic policy, and asks for explicit human approval. The approved experiment executes as durable child work and its result is verified.

The investigation can stop when the evidence is conclusive or propose another materially useful experiment subject to the same policy and approval boundaries. It demonstrates how application-level reasoning can guide Runtime execution without changing the engine's authority.

## Recorded engineering evidence

The project has been exercised through automated contract tests, installed-package checks, real process and Pod failures, native state inspection, authenticated browser journeys, and retained replay verification.

The figures below belong to **separate recorded campaigns**. They are not a combined score, a throughput promise, or a claim that every workload was rerun on the latest documentation revision.

### Native adversarial recovery matrix

Nine selected failure schedules were exercised across two Runtime Pool models and two transports:

| Runtime Pool | HTTP | gRPC |
| --- | ---: | ---: |
| ProcessHostPool | 9 / 9 | 9 / 9 |
| KubernetesPool | 9 / 9 | 9 / 9 |

The **36/36** campaign records:

| Measurement | Recorded result |
| --- | ---: |
| Execution cycles | 72 |
| Completed parent runs | 1,296 / 1,296 |
| Parent logical steps | 66,096 |
| Recursive child logical steps | 196,992 |
| Missing or unexpected duplicate child logical steps | 0 |
| Ownership-transition violations | 0 |
| Parent replay proofs | 1,296 / 1,296 |
| Recovered shared runs | 288 |
| Process-kill identity-continuity proofs | 72 / 72 |

The schedules include early failure, child invocation and continuation boundaries, and nested-runtime failure. The campaign verifies the selected schedules and logical-step accounting; it does not enumerate every possible concurrency interleaving or prove universal external-effect uniqueness.

### Later qualification and application evidence

| Campaign | Recorded scope |
| --- | --- |
| **Governed dynamic workflows** | 28/28 matrix cells: fourteen check families across both Runtime Pool models, with HTTP and gRPC coverage. Includes bounded expansion, admission, waits, cancellation, recovery, and retained recursive evidence. |
| **Warm-pool recovery profile** | A separate gRPC ProcessHostPool scenario used 35 reusable Runtime slots for 1,400 DAGs and 70,000 logical steps over two cycles, with 12 exact recoveries. This is a recorded workload, not a throughput guarantee. |
| **Multilanguage SDK execution** | 37/37 Docker scenarios, including all nine client/worker language pairs and explicitly bounded packaging/isolation cases. |
| **Kubernetes routing, recovery, and SDK execution** | A separate three-case record, with external Python SDK execution and retained routing/recovery evidence. |
| **Installed standard packages** | 75 .NET SDK, 19 Contracts, 45 TypeScript, and 57 Python tests for the exact retained archives. |
| **Administration Console** | 288 targeted tests, nine distinct Operations tests, eight controls, production build/type checks, and the recorded browser journeys. |
| **Application observation continuity** | 41 targeted tests for retained-receipt reads and a shared observation deadline, using controlled responses and a simulated clock. |

The older native campaign's parent replay and nested-step accounting are distinct from the later governed recursive replay evidence. Their scopes remain separate, as do live native witnesses and controlled client tests.

Qualification records retain exact builds, environments, test identities, and evidence references with the implementation. A useful proof connects the observed failure, the original work, the replacement authority, and the resulting state; a terminal success message alone is insufficient.

## Technology stack

| Layer | Technologies and mechanisms |
| --- | --- |
| **Runtime and Control Plane** | C#, .NET, ASP.NET Core, dependency-driven DAG execution. |
| **Distributed coordination** | Redis, Lua atomic transitions, claims, leases, reservations, and durable shared queues. |
| **Persistence and evidence** | MongoDB, immutable publication material, invocation journals, snapshots, Ledger, lifecycle, and Forensics. |
| **Runtime transport** | Local dispatch, HTTP, and gRPC. |
| **Application integration** | MCP Streamable HTTP; independent .NET, TypeScript/JavaScript, and Python SDKs. |
| **Hosted functions** | Python, TypeScript, and .NET with supported pinned dependency bundles. |
| **Infrastructure** | Real process hosts, Docker-based environments, Kubernetes, ProcessHostPool, and KubernetesPool. |
| **Administration interface** | Next.js, React, TypeScript, SignalR, and authorized Admin REST reads. |
| **Identity and authorization** | Generic Identity integration, JWT/access context, RBAC, durable tenant context, and server-owned scope mappings. |
| **Validation** | Contract and integration tests, physical failure scenarios, installed-package checks, browser evidence, and replay verification. |

Local inference and external model providers can participate through configured application or Runtime step integrations. Provider selection, semantic quality, and long-term knowledge remain application concerns.

## Availability and operating scope

The Runtime, SDKs, dynamic workflow path, and Console are implemented and have the recorded local qualification described above. This page presents that engineering baseline and its application model.

Target deployment and migration acceptance remain separate and have not been approved by the local qualification. Dynamic expansion uses the explicitly guarded host composition described earlier. Public package-registry releases are also separate from the installed local archives.

Further qualification boundaries include active-active Control Planes, transparent store/Redis Cluster failover, broader multi-node Kubernetes operation, and general repeated recovery across all pool models. A bounded standalone process double-crash witness exists; it is not blanket evidence for every topology.

Native effect evidence supports retained confirmed outcomes and explicit uncertainty handling. A generic public external-effect receipt contract still requires qualification with two real application adapters. The project does not claim universal exactly-once business effects, unlimited recursion, or deterministic model answers.

The implementation is maintained in a private repository under its applicable license terms. This public presentation explains the platform; access to implementation material, package distribution, and deployment use follow their separate arrangements.

**Deterministic AI Runtime brings agent decisions, dynamic delegation, human review, and distributed execution into one durable lifecycle that can be observed, recovered, and examined.**
