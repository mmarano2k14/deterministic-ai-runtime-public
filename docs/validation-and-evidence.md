# Validation and evidence

[Guide index](index.md) · [Executive overview](../README.md) · [Architecture](architecture.md) · [Engineering evidence](validation-and-evidence.md) · [Live console](live-control-center.md)

**Which scenarios ran, on which topology, and what did they measure?**

[![Recorded scenarios](../assets/badges/recorded-scenarios0.svg)](#native-adversarial-recovery-matrix)

[![Only the 1,296 parents count toward native replay. Recovery, delegation and Docker use different scenario definitions.](../assets/diagrams/evidence.png)](../assets/diagrams/evidence.png)

*Start with the unit. A parent replay proof, a delegation cell and a language pair answer different questions.*

[Check the recovery contract](resilience-and-recovery.md#recover-the-original-work) · [Follow a child result](agentic-orchestration.md#two-failures-around-a-wake) · [Inspect download refusals](artifacts-and-large-payloads.md#dedicated-host-results)

[![36/36 adversarial](../assets/badges/36-36-adversarial2.svg)](validation-and-evidence.md#native-adversarial-recovery-matrix) [![28/28 dynamic](../assets/badges/28-28-dynamic2.svg)](validation-and-evidence.md#governed-delegation) [![37/37 Docker SDK](../assets/badges/37-37-docker-sdk2.svg)](validation-and-evidence.md#hosted-execution)

Each result belongs to a recorded local scenario. The units vary from test cases to complete executions. A replay proof checks retained state. Ownership checks cover recorded transitions. Neither measures every instant of ownership or predicts service availability.

[Native matrix](#native-adversarial-recovery-matrix) · [Delegation](#governed-delegation) · [Warm capacity](#warm-capacity) · [Hosted execution](#hosted-execution) · [Clients](#installed-clients) · [Console](#console-and-applications)

## Native adversarial recovery matrix

The [ownership transition](resilience-and-recovery.md#recover-the-original-work) and the [replay result](persistence-replay-and-audit.md#what-replay-checks) have separate checks. Dedicated recursive-child replay was outside this matrix.

Each profile ran a baseline, early loss, child invocation, continuation consumption, failures at depths two and three, and three seeded orderings.

| Runtime Pool | HTTP | gRPC |
| --- | ---: | ---: |
| ProcessHostPool | 9 / 9 | 9 / 9 |
| KubernetesPool | 9 / 9 | 9 / 9 |

Across **36/36** rows, the campaign recorded 3,888 recursive child executions in addition to the parent runs.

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

Together, the parent and child counts total **5,184 executions** and **263,088 logical steps**. The replay denominator covers parents only. The campaign verifies the selected schedules and logical-step accounting. It does not enumerate every possible concurrency interleaving or prove universal external-effect uniqueness.

## Governed delegation

**28/28 cells** count fourteen families once per pool model. Each pool contributed fourteen successful cells. HTTP and gRPC were exercised within the profiles. Counting each transport again would double the denominator.

| Group | Check families |
|---|---|
| Expansion | Result-driven fan-out and join, recursive children, budget exhaustion |
| Admission | Lost acknowledgement, concurrent duplicate intent, finalization race |
| Interruption | Crash before dispatch, after dispatch, after child completion |
| Control | Recursive cancellation, authorization revocation |
| Integrity | Dynamic replay, uncertain tool effect, worker version mismatch |

Receiver-loss scenarios on both sides of wake delivery retained the child result and original parent. Separate simultaneous-pool runs tested selective cancellation and preservation of unrelated work.

## Warm capacity

The gRPC ProcessHostPool exercised **35 reusable slots** across two cycles per scenario. Automatic parent failure and an external parent kill were separate runs. Each recorded 1,400 DAGs, 70,000 logical steps and twelve exact recoveries.

Each scenario included two child failures and two parent failures. [Compare physical pool sizes](runtime-pools.md#capacity-in-context).

The historical P35 process stress profile recorded 35/35 cases per transport on HTTP and gRPC. Each transport exercised 105 tenants, 315 executions of 50 steps, 70 process kills and 210 recoveries. The number 35 has a different meaning in these two campaigns.

A separate saturated restart test interrupted one Docker Control Plane with nine active executions per pool over gRPC. The test recorded eighteen original completions with unchanged owners. This is a single-controller restart observation. It does not establish active-active failover.

## Hosted execution

**37/37 Docker scenarios** used ProcessHostPool. They covered the nine client and worker pairings, pinning and dependencies, policy families, nested children, effect evidence, cancellation, recovery and result acceptance. Container isolation and image checks covered selected cases only.

<details><summary>How the 37 Docker scenarios divide across eleven families</summary>

| Family | Passed |
|---|---:|
| Client and worker language pairs | 9 |
| Publication pins and dependency packaging | 6 |
| Concurrency, retry and delegation policies | 3 |
| Nested published child graphs | 3 |
| Confirmed and uncertain MCP effects | 2 |
| Active execution cancellation | 3 |
| In-flight recovery and local queue redispatch | 2 |
| Invocation journal acceptance and duplicates | 2 |
| Trusted process or container selection | 2 |
| Host runtime or OCI image selection | 2 |
| Client dependency isolation | 3 |

The four provider and image selection cases check isolation choices independently of the nine language pairs. The image selection cases concern worker packaging, separate from document transfer.

</details>

| Separate Kubernetes case | Recorded outcome |
|---|---|
| HTTP routing | Three instances, three routed commands and an accepted deletion request |
| Hierarchical recovery | Two runtime losses and two Pod losses, eight recovered shared runs, eight ownership transitions with zero violations, 54/54 parent replay proofs and warm reuse |
| External Python client | Completed Python function with verified marker in a trusted process, one ready Pod and one Service |

## Installed clients

These offline installation tests cover one retained standard package set. SHA-256 prefixes identify the tested archives. Later artifact-specific suites have their own scope.

| Local package | Tests and digest prefix |
|---|---|
| .NET SDK 1.0.0 | 75 · `2a4cc40517d89a` |
| .NET Contracts 1.0.0 | 19 · `4bc7cca1bf6766` |
| TypeScript 0.0.0-dev | 45 · `398156a0a1fe82` |
| Python 0.0.0.dev0 | 57 · `45f9b19a7798c7` |

## Console and applications

The recorded Console build passed production compilation, type checks, 288 targeted tests, a distinct nine-test Operations suite and eight Console checks. In a Chrome session, the execution tree grew from two identities to three. The selected child, evidence subtree, ledger filter, focus and scroll position survived the update. The authorized response confirmed two parent links and depths zero through two. The later artifact explorer and initial payload projections have a separate contract and fixture scope.

The documentary application’s 41 focused tests used controlled responses and a simulated clock for receipt continuity and shared observation deadlines. The interactive three-language demonstrations used real Runtime execution and human input.

## Artifact evidence

| Exercise | What the record establishes |
|---|---|
| [Dedicated hosts](artifacts-and-large-payloads.md#dedicated-host-results) | Four native admissions, twelve terminal reads across three SDKs and six verified downloads |
| [Local transfer](artifacts-and-large-payloads.md#local-process-pool) | Three cross-language transfers with byte and digest checks, independent of execution |
| [Local document DAG](artifacts-and-large-payloads.md#local-process-pool) | Three SDK clients, each with a distinct 15-step completion and terminal Watch snapshot |
| [Loopback restart](artifacts-and-large-payloads.md#after-result-acceptance) | One receiver interruption after acceptance, with fourteen applied receipts |

The document receipts establish client results. They do not independently identify a worker process or prove Kubernetes placement. The dedicated Python worker exercise supplies its own physical execution evidence.

## Application mandates

The operator reported the following checks for eligible application identities in an isolated local Docker ProcessHostPool exercise with synthetic direct-root artifact work. Several checks observe the same execution at different points. The dispatch counts describe Python invocations. The 15 DAG steps include the final publication step.

| Check | Recorded observation |
|---|---|
| Client disconnect | Scope checks rejected unauthorized work. The private context renewed after the caller left. All 15 steps completed with 14 dispatches. |
| Slow invocation | At least two renewals preserved the original assignment, dispatch and retained result. |
| Scheduled takeover | A fresh authorization and an audited ownership transfer preserved the original result across 14 dispatches and 15 completed steps. |
| Wake readback | The receiver verified the exact wake receipt and reserved the 12 existing call sites before dispatch 13. |
| Cold recovery | The original access session and cached execution state were both absent at interruption. Recovery applied the first accepted result and completed 15 steps with 14 dispatches. |

See [mandate duration and policy precedence](governance-and-tenant-isolation.md#application-mandates-for-long-running-workflows) and [recovery decisions](resilience-and-recovery.md#slow-or-abandoned).

---

Related reading · [Crash recovery](resilience-and-recovery.md) · [Artifacts and large payloads](artifacts-and-large-payloads.md)

← [Application patterns](application-patterns.md) · [All guides](index.md) · [Technology stack](technology-stack.md) →
