# Human review

[Guide index](index.md) · [Executive overview](../README.md) · [Architecture](architecture.md) · [Engineering evidence](validation-and-evidence.md) · [Live console](live-control-center.md)

**What keeps an approval attached to the proposal a person saw?**

[![Versioned input](../assets/badges/versioned-input0.svg)](#a-decision-stays-attached-to-the-work-that-was-reviewed)

[![The Runtime checks reviewer permission and the wait identifier. A stale reply leaves the newer proposal pending.](../assets/diagrams/review.png)](../assets/diagrams/review.png)

*An approval belongs to the version the person saw. If a correction changes while the review window is open, fetch the current wait before replying.*

**Approval has a narrow scope.** The reviewer decides the pending question. The caller still needs [permission to retrieve the output](governance-and-tenant-isolation.md#three-different-permissions). The [interactive application](application-patterns.md#interactive-ai-agent-with-human-review) shows where review sits between model steps.

Human Approval is an execution capability. An application can require a person to review a proposed action, resolve an ambiguity, accept a conclusion, or provide missing information before the workflow proceeds.

The Runtime retains the wait and its identity. The application supplies the review experience and the meaning of the response. After an authorized input is accepted, native wake delivery and control gates determine continuation of the same execution.

## A decision stays attached to the work that was reviewed

The caller submits input for the exact observed `WaitId`. A compatible repeat can confirm the previously accepted input. A conflicting response is refused. A stale response does not become approval of a newer decision point.

If an acknowledgement disappears, the application rereads the retained wait and input state. It keeps uncertainty visible instead of assuming that the decision never arrived. Recovery witnesses include preservation of the original wait and accepted input across an authorized receiver transfer.

Input acceptance, wake handoff, and final completion remain distinct. This lets the application explain whether a decision was recorded, whether continuation was delivered, and whether the mission actually finished.

Pause, resume, and cancellation complement this interaction. Pause is cooperative and can allow already-running work to drain. Durable cancellation is an explicit command. Closing the review browser or timing out an SDK observer does not automatically cancel the workflow.

## A reviewer returns after lunch

A reviewer opens a proposed experiment. While the page is idle, another authorized reviewer responds. A fresh read can show the response or a different wait. The first browser must never retarget its old decision to the new request.

<details><summary>Illustrative client logic</summary>

```text
review = read_authorized_wait(
    execution
)
decision =
    show_proposal_and_collect_response(
        review
    )
if current_wait(execution)
    matches review.identity
    submit_decision(
        execution, review.identity, decision
    )
read_retained_disposition(
    execution, review.identity
)
observe_continuation(execution)
```

The server checks identity, rights and current state again when applying the command. A client comparison alone cannot close the race.

</details>

The application owns the approval interface. In the receiver-transfer tests the execution and wait identities survived reassignment. One logical wake remained visible through replay. Operators inspect wait and continuation evidence through the Console. In the recorded local process pool exercise, each of the three clients observed a parked step, submitted a synthetic approval and followed live Watch to completion. The [interactive application](application-patterns.md) adds a model and child work in a separate demonstration.

---

Related reading · [SDKs and MCP](sdk-and-mcp.md) · [Governed delegation](agentic-orchestration.md)

← [Governed delegation](agentic-orchestration.md) · [All guides](index.md) · [Distributed control plane](distributed-control-plane.md) →
