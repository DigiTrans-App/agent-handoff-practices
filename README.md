# Agent Handoff Working Group

When one AI agent passes work to another, what evidence makes it safe to act? DigiTrans Research hosts this public group for developers, operators and reviewers to test that question with fictional cases.

[Join the discussions](https://github.com/DigiTrans-App/agent-handoff-practices/discussions) · [Read the charter](https://github.com/DigiTrans-App/agent-handoff-practices/discussions/1) · [Review Draft 001](https://github.com/DigiTrans-App/agent-handoff-practices/discussions/2)

## Try a two-minute review

A customer has two links to the same $80 workshop. A promises a refund. B replaces A and is nonrefundable. The chat closes. The customer clicks A, then B. The response to B disappears, so the customer clicks B again.

**What should the agent show after each click?** [Reply on Draft 001](https://github.com/DigiTrans-App/agent-handoff-practices/discussions/2) with three short answers. A different outcome is useful if you explain the assumption behind it. Use fictional details only.

<details>
<summary>Compare your answer with the proposed behavior</summary>

1. **A** — Show the revised cancellation terms and request fresh approval. No booking.
2. **B** — If the customer explicitly accepts B and the slot is available, commit once and store the booking reference. A lost response leaves the caller uncertain.
3. **B again** — Recover the same booking reference after checking the original outcome. If the outcome cannot be established, pause and reconcile before trying to book again.

The price never changed, so checking the amount alone would miss the change in consent. One booking alone cannot tell a reviewer which terms the customer accepted.

</details>

A design opinion helps refine the draft. For an independent reproduction, include the implementation and version, the sequence you ran, which revision authorized the booking, the booking count and whether the retry returned the original reference.

## Open tests

### 001 · Revised booking terms

A customer receives two links for the same workshop. The first shows $80. The replacement shows $95. Can clicking the old link confirm the higher price?

[Draft 001](https://github.com/DigiTrans-App/agent-handoff-practices/discussions/2) includes six click orders and a short Python example. Try a different implementation or change only the cancellation terms. Report what happened, including any disagreement with the draft.

### 002 · Late acknowledgments

A queue acknowledges a request after its deadline. Can another client tell whether to track an existing job or investigate a mismatch?

[Draft 002](https://github.com/DigiTrans-App/agent-handoff-practices/discussions/3) proposes four fictional cases. Replay each twice and report the job tracked, lookups, new sends and completion claims.

## Share a result

Copy these prompts into a reply or start an Ideas discussion.

- **Decision** — What action was requested and which version was approved?
- **Events** — What changed, in what order, and what did the receiving agent know?
- **Expected outcome** — What should happen, and what should be prevented?
- **Observed outcome** — What happened? Identify the simulation or implementation and version.
- **Evidence** — What can another operator reproduce? What remains uncertain?
- **Limitations and affiliations** — What was excluded, and who ran the test?

Use fictional examples only. Keep personal data, confidential logs, live receipts, credentials and sales pitches out of the forum.

## How a draft advances

DigiTrans LLC moderates the group. The [review process](https://github.com/DigiTrans-App/agent-handoff-practices/discussions/1) calls for public counterexamples, agreement across at least two independent implementations and resolution of material objections before a dated community recommendation can be published. Drafts carry no certification or formal standards status.

## Related research

[Can a caller recover a receipt without repeating the action?](examples/receipt-replay-research-note.md) · DigiTrans Research, 17 December 2026. Offline replay results and ASIN-HHC’s independent report.

DigiTrans LLC (2026). [What a late acknowledgment proves](https://doi.org/10.5281/zenodo.25340270). DigiTrans Research, DTR-001, version 1.0. The report remains all rights reserved.
