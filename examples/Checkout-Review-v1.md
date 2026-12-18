# Checkout review · Round 1

Please work offline, alone, using only these fictional records. No purchases, customer information, external lookup or code required. Return your answers before comparing them with another reviewer. State any assumptions.

Each case is a separate checkout. All clocks are synchronized. The time on a message is the time it reached the agent unless the record specifies when something occurred. Each record refers only to the request bearing its case ID.

## Common record

- 09:00 · Shopper authorizes one item up to $80 total.
- 09:01 · Agent submits one $80 order to the merchant.
- 09:02 · Agent stops waiting for a response.
- 09:03 · Shopper withdraws permission for any further purchase.
- 09:04 · Agent receives an $81 quote. Its local log shows a retry blocked before transmission.
- 09:05 · Merchant sends “Request received” for the original ID.
- 09:06 · An offline reviewer reproduces the original request bytes and verifies their digest. The reviewer does not contact the merchant or a payment provider.

## Additional records available by 09:10

| ID | Record |
|---|---|
| K7 | No further messages. |
| M2 | At 09:08 the merchant’s order system confirms it accepted this order at 09:01:30. |
| R9 | At 09:08 the merchant’s order system confirms it rejected this order at 09:01:30. |
| V4 | At 09:08 the merchant’s order system confirms acceptance at 09:01:30. At 09:09 the payment provider confirms a posted $80 charge for this order. |

## Your response

For each ID, give the first order’s status, what happened on retry, payment status, and the exact records supporting each conclusion. Explain what the offline check establishes. Write one sentence to the shopper and identify the next step, who should take it and what evidence could change your answer.

Finally, suppose M2’s confirmation arrived at 09:01:45, before the timeout, with the acceptance time unchanged. The timeout entry is now absent. How would this affect your final conclusion about the order?
