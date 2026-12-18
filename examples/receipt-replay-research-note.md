# Can a caller recover a receipt without repeating the action?

DigiTrans Research · 17 December 2026 · Offline interoperability note

A caller loses a response and sends the same receipt again. Rejecting the duplicate answers only half the caller’s question. Can the caller also recover the original record after a restart?

## Independent report

ASIN-HHC reported an independent offline run of DigiTrans’s fictional receipt cases. It used DigiTrans’s verifier for the signature and its own gate and persistent registry for the replay checks. The first presentation created one record, the replay was rejected and the original reference recovered after restart, and a different task was rejected without consuming its nonce.

[ASIN-HHC’s report](https://github.com/a2aproject/A2A/discussions/2668#discussioncomment-20497683) · [Attribution approved by Dennis Christie](https://github.com/a2aproject/A2A/discussions/2668#discussioncomment-20498379)

No live funds were involved. This report implies no endorsement or production certification.

## What a reviewer can check

The fictional receipt belongs to task T1. Task T2 has identical result content but a different request and a different one-use identifier (nonce). A valid signature alone cannot establish which task the caller is entitled to complete.

| Presentation | DigiTrans reference run | New records | Total records | Reference returned |
| --- | --- | ---: | ---: | --- |
| First use for T1 | Recorded | 1 | 1 | 1 |
| Repeat for T1 | Duplicate rejected | 0 | 1 | 1 |
| T1 receipt presented for T2 | Task mismatch rejected | 0 | 1 | None |

The final check also confirms that T2’s nonce remains unused. Returning the first reference on the second attempt matters because a duplicate warning alone leaves the caller unsure which record to inspect.

## Repeat the reference run

Save the [fictional input](https://github.com/DigiTrans-App/agent-handoff-practices/blob/9b304c1b797e6632a6d96ba92688639491af60a0/examples/receipt-replay-v1.json) and [Python verifier](https://github.com/DigiTrans-App/agent-handoff-practices/blob/9b304c1b797e6632a6d96ba92688639491af60a0/examples/verify-receipt-v1.py) together under their original filenames. With Python 3 and the `cryptography` package available, run `python3 verify-receipt-v1.py` with assertions enabled.

The signed receipt’s SHA-256 digest is `1c392178d8b85527e364eaf9d5da50c70dcfb8a64372c280692c659b48373d02`.

DigiTrans reran the reference verifier and observed the table above. It reopens a temporary SQLite database between presentations in one process. ASIN-HHC separately reported its own restart check. The reference run does not reproduce ASIN-HHC’s infrastructure or test concurrent requests, production settlement or network failures.
