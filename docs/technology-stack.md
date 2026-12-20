# Technology stack

[Guide index](index.md) · [Executive overview](../README.md) · [Architecture](architecture.md) · [Engineering evidence](validation-and-evidence.md) · [Live console](live-control-center.md)

**Which components coordinate, execute and retain the work?**

[![.NET + C#](../assets/badges/net-c0.svg)](#trace-a-call-across-the-stack)

[![The SDK submits work, the engine controls transitions, Redis coordinates active claims and MongoDB retains the evidence.](../assets/diagrams/stack.png)](../assets/diagrams/stack.png)

*During a reconnect, the notification tells the browser to refresh. A scoped REST read supplies the state it may display.*

For a concrete example, [trace a Python call](#trace-a-call-across-the-stack) and compare it with [the Console refresh path](live-control-center.md#real-time-updates-with-source-context).

| Layer | Technologies and mechanisms |
| --- | --- |
| **Engine** | C#, .NET, ASP.NET Core, dependency-driven DAG execution. |
| **Hot state** | Redis, Lua atomic transitions, claims, leases, reservations, and durable shared queues. |
| **History** | MongoDB, immutable publication material, invocation journals, snapshots, Ledger, lifecycle, and Forensics. |
| **Routing** | Local dispatch, HTTP, and gRPC. |
| **Clients** | MCP Streamable HTTP. Independent .NET, TypeScript and JavaScript, and Python SDKs. |
| **Workers** | Python, TypeScript, and .NET with supported pinned dependency bundles. |
| **Hosting** | Real process hosts, Docker-based environments, Kubernetes, process host pools and Pod-based pools. |
| **Console** | Next.js, React, TypeScript, SignalR, and authorized Admin REST reads. |
| **Access** | Generic Identity integration, JWT/access context, RBAC, durable tenant context, and server-owned scope mappings. |
| **Validation** | Contract and integration tests, physical failure scenarios, installed-package checks, browser evidence, and replay verification. |

Local inference and external model providers can participate through configured application or Runtime step integrations. Provider selection, semantic quality, and long-term knowledge remain application concerns.

## Trace a call across the stack

A Python caller can use MCP over HTTP to reach an ASP.NET Core service. The controller might select a gRPC receiver inside a process pool. A pinned worker runs the function. The operator’s React view refreshes from a scoped API read after a SignalR notification. These are four independent interfaces with different authentication and failure behavior.

The [Docker matrix](validation-and-evidence.md#hosted-execution) checks interoperability. The [pool guide](runtime-pools.md) explains how the same worker language can run behind different physical boundaries.

---

Related reading · [Architecture](architecture.md) · [Validation and evidence](validation-and-evidence.md)

← [Validation and evidence](validation-and-evidence.md) · [All guides](index.md) · [Executive overview](../README.md) →
