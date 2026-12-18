# What can a shopping agent tell a customer after checkout times out?

DigiTrans Research · December 17, 2026

A shopper authorized one purchase for up to $80. The agent submitted an $80 order, timed out, and then received a withdrawal of permission. A later $81 retry was blocked before transmission. The merchant acknowledged receipt of the first request. What can the shopper safely conclude?

## Independent review

Brennan Zambo (Zambo) independently reviewed four fictional checkout cases before reading other reviewers’ results. He distinguished receipt, merchant acceptance or rejection, and payment. Only V4 showed a posted charge. In M2, earlier notice changed when the agent learned of acceptance, while the order outcome stayed the same.

[Read Brennan’s full review](https://github.com/stafordtituss/amep/issues/212#issuecomment-7828223271) · [Review the four cases at the fixed revision](https://github.com/DigiTrans-App/agent-handoff-practices/blob/8f0cc87282480894dda0c4057462d262b3f3084a/examples/Checkout-Review-v1.md)

## What the records support

| Case | Original order | Payment evidence | Next step |
|---|---|---|---|
| K7 | Received. Acceptance or rejection unknown. | Unknown | Check the original ID with the merchant and payment provider before advising the shopper. |
| M2 | Accepted before withdrawal. | Unknown | Confirm payment and fulfillment for the accepted order. |
| R9 | Rejected before withdrawal. | No charge shown. | Investigate any unexpected charge. Obtain fresh permission for any new purchase. |
| V4 | Accepted before withdrawal. | One $80 charge documented. | Check fulfillment without placing another order. |

The blocked retry tells us what the agent stopped. It leaves the first request’s outcome open until evidence from the merchant resolves it. Reproducing the submitted bytes and checking their digest helps identify the request. The merchant and payment provider supply different evidence.

## Why two times matter

In M2 the merchant accepted at 09:01:30. The agent learned of it at 09:08. At 09:03, a careful agent could say it was still waiting for confirmation. Move the notice to 09:01:45 and the agent could already report acceptance at 09:03. The same order history supports different advice at that moment.

A reviewer can test this by hiding later messages, writing the shopper’s update, then revealing the next record. Change only the claims that the new evidence resolves.

## Scope

This was an offline review of fictional records. No live transactions took place. The exercise does not establish production performance, product certification or endorsement.
