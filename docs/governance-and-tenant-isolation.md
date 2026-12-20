# Governance and tenant isolation

[Guide index](index.md) · [Executive overview](../README.md) · [Architecture](architecture.md) · [Engineering evidence](validation-and-evidence.md) · [Live console](live-control-center.md)

**Where are tenant scope and execution rights checked?**

[![Multi-Tenant RBAC](../assets/badges/multi-tenant-rbac0.svg)](#multi-tenant-context-survives-asynchronous-execution)

[![Submission, delegation, approval and reading require separate checks. An out-of-scope tenant cannot read by ID.](../assets/diagrams/authority.png)](../assets/diagrams/authority.png)

*An execution ID locates work. Each operation still needs its own permission, including a read after a successful review.*

**Who is acting?** A machine identity authenticates a caller. An agent is a role in the workflow. Naming a child “reviewer” grants it no human approval rights. The tenant sets the data boundary, RBAC governs operations and the assignment limits where the work may run.

## Multi-tenant context survives asynchronous execution

Tenant and authorization context is captured before work leaves its original request. It remains available during queueing, dispatch, child continuation, background reconciliation, and recovery.

Admission, reservations, capacity selection, control, and evidence access apply their server-owned scope checks. Knowing an execution ID, selecting a pool in a browser, or supplying a tenant label does not independently grant authority.

The architecture supports shared, dedicated, and hybrid Runtime isolation models. Workload isolation is carried through typed context and native ownership rather than inferred from names. Recorded multi-tenant recovery scenarios include unaffected tenant work and checks against cross-tenant recovery/evidence leakage.

## Policies and native transitions

Configuration defines topology and operating bounds. Policies supply supported execution decisions. Plugins and hosted functions perform domain work.

Policy areas include concurrency, retry, delegation, admission, retention, and resource handling at their corresponding checkpoints. Hosted custom `Concurrency`, `Retry`, and `Delegation` policies have supported family contracts. Retention remains a native capability. Extensibility therefore does not transfer lifecycle ownership to an arbitrary function.

Concurrency can be limited at relevant scopes such as provider, model, operation, execution, pipeline, step, or instance. Retention and payload externalization keep hot working state bounded while preserving access to retained material through the supported resolvers.

## How rights follow work

The SDK transport supplies authentication outside workflow payloads. The server checks the bearer JWT and any required access context for the operation. Server-side role-based access control (RBAC) resolves the actor, tenant and allowed operations. A shared deployment can assign several tenants to capacity, a dedicated deployment can reserve a boundary for one, and a hybrid deployment combines both. Admission persists the selected scope for asynchronous work.

| Decision | Required check |
|---|---|
| Publish or delegate | Validate definition and capability, then evaluate the allowed child catalog and expansion limits. |
| Dispatch or recover | Check assignment, current owner, worker authority and tenant group before mutation. |
| Read or control | Scope journals, artifacts, diagnostics, event subscriptions, replay, approval and cancellation to the authorized work. |
| Operate infrastructure | Confirm operator rights and target identity again at execution time. |

## Three different permissions

An operator may be able to inspect input size and placement while lacking permission to download the file. A reviewer needs access to the exact pending decision. A recovery operator needs authority over the affected physical member. A Console login or event subscription cannot substitute for those checks.

**A result ID crosses the tenant boundary.** A caller from a different tenant tries to fetch the attachment. In the [dedicated host checks](artifacts-and-large-payloads.md#dedicated-host-results), four such downloads were refused. A correct identifier never substituted for the required access.

## Compose an execution policy

For a document agent, restrict child selection to a published catalog, cap concurrent inspections and require a reviewer before invoking a tool. The first two checks constrain delegation. The last introduces a durable wait. A retry rule can address transient inspection failures without reopening an accepted decision.

## Rotation during an active run

The recorded rotation invalidated the old handle. A replacement for the same owner could read the execution. Changed access prevented a new submission against that execution. Reduced and foreign scopes were refused. Renewal must preserve the grant and scope required for continued work.

A separate delegation policy denied a proposed child. The decision remained visible and allocated no child. This illustrates why a model may recommend an action while a deterministic gate retains final authority.

An unavailable resource, an authorization refusal and missing evidence lead to different operator responses. None authorizes an automatic retry of a mutation.

### Application mandates for long-running workflows

A document processor submits an artifact directly to a root DAG and then disconnects. In the qualified local ProcessHostPool profile, the caller must authenticate and pass the required role-based access checks through initial dispatch and creation of the execution. The local mandate provider binds that admission to one application, tenant and generation of the mandate.

[![Initial authentication and RBAC precede disconnect. Valid authority sustains processing. Reading later requires authenticated access.](../assets/diagrams/mandate.png)](../assets/diagrams/mandate.png)

*Read across the two rows. The client can leave once admission and creation are complete. At the next protected check, the Runtime must still hold valid authority.*

The **client** authenticates each new SDK request, including a later result read. The **mandate** defines how long the application may continue the admitted work. The **Runtime** renews its own private execution context while the binding and authority remain valid. The caller can leave during processing without lending its credentials to a worker.

| Operator action | Standing | TimeBound |
|---|---|---|
| Set duration | No fixed end | Explicit UTC end |
| Suspend and resume | Block further protected work, then restore eligibility | Same, within the original term |
| Expire or renew | No scheduled expiry | Extend explicitly while active and unexpired |
| Revoke | Ends this grant | Ends this grant even before its deadline |

A technical renewal cannot extend the mandate. At the next protected check, suspension, expiry, revocation or loss of authority blocks progress. Resuming a mandate restores eligibility without starting, requeuing or replaying the DAG. A replacement grant cannot inherit an old admission.

**Which policy applies?** A global policy covers eligible applications in the configured project, namespace, control plane and process pool. A specific application and tenant policy takes precedence in every state. If suspended, expired or revoked, it blocks fallback to the global policy. Sharing the policy keeps tenant identities, data and execution permissions separate.

Loss of the private context requires [recovery evidence and fresh authority](resilience-and-recovery.md#slow-or-abandoned). These [isolated checks](validation-and-evidence.md#application-mandates) cover direct-root artifact workflows with eligible application identities. The qualification covers an isolated local ProcessHostPool. It does not establish mandate support for inline jobs, every SDK path, subagents or Kubernetes.

**Rotation and renewal have different effects.** Rotating a caller’s access replaces its handle. Renewing a still-valid private context preserves the same execution binding within the mandate term. Only an explicit mandate extension can move a TimeBound deadline. An exact policy introduced during a global grant blocks subsequent checks against that global grant in the same scope.

---

Related reading · [Human review](human-in-the-loop.md) · [Observability and forensics](observability-and-forensics.md)

← [Artifacts and large payloads](artifacts-and-large-payloads.md) · [All guides](index.md) · [Persistence and replay](persistence-replay-and-audit.md) →
