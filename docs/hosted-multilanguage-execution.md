# Hosted functions

[Guide index](index.md) · [Executive overview](../README.md) · [Architecture](architecture.md) · [Engineering evidence](validation-and-evidence.md) · [Live console](live-control-center.md)

**Can a TypeScript client run a pinned Python function?**

[![Pinned functions](../assets/badges/pinned-functions0.svg)](#a-client-selects-work-the-receiver-selects-a-compatible-worker)

[![A client submits a graph. The Runtime checks the worker binding and accepts the returned result. An interpreter mismatch fails compatibility.](../assets/diagrams/workers.png)](../assets/diagrams/workers.png)

*A compatible worker invokes the function. The receiver can record its answer before applying it to the graph.*

**What if the receiver fails between those actions?** The [restart exercise](artifacts-and-large-payloads.md#after-result-acceptance) follows a retained Python result through that gap. The [Docker suite](validation-and-evidence.md#hosted-execution) tests the client and worker combinations separately.

Python and TypeScript sources and compiled .NET assemblies execute against immutable publication and dependency material. Supported packaging includes Python wheel bundles, locked Node bundles, and managed .NET assembly closures. Runtime execution does not dynamically resolve packages from a public registry.

The invocation journal separates function launch, result acceptance, and result application. This matters when a function finishes near a failure or while its parent is transitioning into a durable wait.

Trusted-process execution and container isolation have different contracts. The selected container path applies explicit platform and resource restrictions. It is not a universal claim that every Runtime hosting mode provides hostile-code isolation.

## A client selects work, the receiver selects a compatible worker

The publisher supplies a versioned function and its dependency closure. The compiler validates references and pins the binding. A receiver checks compatibility before admitting a worker response. A mismatch in Python version or interpreter bytes was refused in the governed matrix, even when a changed interpreter reported the expected version.

| SDK client | Docker worker languages |
|---|---|
| .NET | .NET, TypeScript, Python |
| TypeScript | .NET, TypeScript, Python |
| Python | .NET, TypeScript, Python |

For example, a TypeScript service can submit a graph that extracts data in Python and verifies a result with managed code. Client transport, Control Plane routing and the hosted worker protocol are independent. A successful HTTP call to the SDK says nothing about which worker accepted the invocation.

## Choose an isolation boundary

A trusted process separates worker execution from the client. Selected container cases exercise a separate provider with explicit image and resource constraints. The Kubernetes SDK witness used a trusted Python process inside the runtime host. The host image packages the runtime and workers together.

[Compare the 37 Docker cases and three Kubernetes witnesses](validation-and-evidence.md#hosted-execution).

---

Related reading · [SDKs and MCP](sdk-and-mcp.md) · [Validation and evidence](validation-and-evidence.md)

← [SDKs and MCP](sdk-and-mcp.md) · [All guides](index.md) · [Artifacts and large payloads](artifacts-and-large-payloads.md) →
