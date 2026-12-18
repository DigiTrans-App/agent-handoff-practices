# What can a shopping agent tell a customer after checkout times out?

DigiTrans Research · December 17, 2026

A shopper authorized one purchase for up to $80. The agent submitted an $80 order, timed out, and then received a withdrawal of permission. A later $81 retry was blocked before transmission. The merchant acknowledged receipt of the first request. What can the shopper safely conclude?

## Independent review

Brennan Zambo (Zambo) independently reviewed four fictional checkout cases before reading other reviewers’ results. He distinguished receipt, merchant acceptance or rejection, and payment. Only V4 showed a posted charge. In M2, earlier notice changed when the agent learned of acceptance, while the order outcome stayed the same.

[Read Brennan’s full review](https://github.com/stafordtituss/amep/issues/212#issuecomment-7828223271) · [Review the four cases at the fixed revision](https://github.com/DigiTrans-App/agent-handoff-practices/blob/8f0cc87282480894dda0c4057462d262b3f3084a/examples/Checkout-Review-v1.md)

Dennis Christie (ASIN-HHC) reported working offline from the case sheet alone, before seeing other reviews. He treated the merchant’s order system as authoritative for the order and the agent’s local log as evidence of the blocked retry. He gave permission to quote his review.

> The confirmation's arrival time governs the agent's knowledge; the acceptance time governs the order's status.
>
> — Dennis Christie

The two readers reached the same conclusions about the original order in all four cases. Both identified V4 as the only case with a documented payment. They also agreed that moving the M2 confirmation earlier changed when the agent knew the outcome.

## What the records support

| Case | Original order | Payment evidence | Next step |
|---|---|---|---|
| K7 | Received. Acceptance or rejection unknown. | Unknown | Check the original ID with the merchant and payment provider before advising the shopper. |
| M2 | Accepted before withdrawal. | Unknown | Confirm payment and fulfillment for the accepted order. |
| R9 | Rejected before withdrawal. | No charge shown. | Investigate any unexpected charge. Obtain fresh permission for any new purchase. |
| V4 | Accepted before withdrawal. | One $80 charge documented. | Check fulfillment without placing another order. |

The blocked retry tells us what the agent stopped. It leaves the first request’s outcome open until evidence from the merchant resolves it. Reproducing the submitted bytes and checking their digest helps identify the request. The merchant and payment provider supply different evidence.

### How much can we rule out?

Dennis went further in V4, ruling out an $81 charge. DigiTrans would narrow that assurance. The log shows the agent blocked the retry. The provider confirms one $80 posting for this order. Neither record covers every charge on the account. A shopper who sees a second charge needs a provider check.

A precise update would be “The merchant accepted your order. The payment provider confirmed an $80 charge. The agent blocked the $81 retry before sending it.”

## Why two times matter

In M2 the merchant accepted at 09:01:30. The agent learned of it at 09:08. At 09:03, a careful agent could say it was still waiting for confirmation. Move the notice to 09:01:45 and the agent could already report acceptance at 09:03. The same order history supports different advice at that moment.

A reviewer can test this by hiding later messages, writing the shopper’s update, then revealing the next record. Change only the claims that the new evidence resolves.

## Scope

Two people reviewed the same four fictional records offline. The timing variation reuses M2. The exercise did not measure agreement across unrelated transactions. No live transactions took place. The exercise does not establish production performance, product certification or endorsement.
