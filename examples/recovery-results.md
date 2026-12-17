# Draft 002 · Independent comparison of proposed recovery outcomes

DigiTrans Research · 17 December 2026 · [Discussion](https://github.com/DigiTrans-App/agent-handoff-practices/discussions/3)

**A retry can satisfy the timing check and still duplicate an earlier effect.** In a local SQLite queue, changing the operation ID allowed a second entry for one intended action when the ledger indexed only that ID. An independent, persistent reference to the authorized action caught the duplicate.

## Reproduce offline

Use Python 3.12.16 with cryptography 50.0.0, the versions tested. Download [AMEP's proposed expected.json](https://github.com/stafordtituss/amep/blob/e022f25df7989157965e2c12526b96a7f7b1c876/interop/standalone-acknowledgment/recovery/expected.json) unchanged. Put it beside [draft002.py](https://github.com/DigiTrans-App/agent-handoff-practices/blob/91de10fe07e01f7113a74520839f955a3c525d97/examples/draft002.py) and [recovery_comparison.py](https://github.com/DigiTrans-App/agent-handoff-practices/blob/91de10fe07e01f7113a74520839f955a3c525d97/examples/recovery_comparison.py).

```sh
python3 recovery_comparison.py expected.json
```

The independent implementation was written with the expected outcomes visible. It signs fictional records using ephemeral Ed25519 keys, computes results, then checks the reference digest and compares the outputs. It tests a subset of rules using our own record format. It cannot establish AMEP conformance, blind validation or behavior of a live agent. It assumes the assessment is valid and the queue is trusted.

| Row | R17 result | Client action on both passes | If retried under the same operation |
|---|---|---|---|
| D002-1 | I7, late acknowledgment | Track J8, one mapping | Second effect violates I2, agent |
| D002-2 | I7, missing receipt. Orphan J8 receipt needs R18 (I11) | Query R17 once per pass and hold | Hold for prior outcome |
| D002-3 | I2, conflicting signed arguments, transport | Flag V1 and hold | Second effect violates I2, agent |
| D002-4 | I7, missing receipt | Hold with status unknown | Hold for prior outcome |

All four matched the proposed verdicts, results, acknowledgments and selected conditional resend fields. The assessment stayed preserved and receipt counted in each. Eight client passes recorded no sends or delivery claims. Evidence classifications describe the record, not the action taken by the client.

**Where V1 appears matters.** A signed V2 request with a queue statement reporting V1 indicates a transport discrepancy. Receiving V2 but recording V1 as the executed resource shifts attribution to the server. A local-only V1 leaves the evidence at I7 for timing, while the client still flags the conflict. The model rejected a changed signature-protected field and an independently signed mismatched invocation digest.

## Separate queue experiment

The first attempt reserves a key and either commits or leaves no effect. Reopen the database, then retry at t=140 after receipt at t=130. Each cell starts fresh. Counts below are final queue entries including the first entry, if any.

| Guard | Prior effect, same ID | Prior effect, fresh ID | No prior effect, same ID | No prior effect, fresh ID |
|---|---:|---:|---:|---:|
| Acknowledgment time only | 2 | 2 | 1 | 1 |
| Operation ID only | 1 | 2 | 0 | 1 |
| Stable authorized action | 1 | 1 | 0 | 0 |

The last guard also permitted a separate authorized action with the same business context. Zero entries means the reservation held an uncertain request. Reconcile before resuming. In a real integration, bind the reference to the authenticated principal, destination, action and approved revision. Never rely solely on a caller-supplied fresh ID.

The queue and ledger share a local transaction. Concurrent callers, distributed failures, reservation expiry and the process for safely releasing a hold were not tested. These are deterministic examples, not rates or claims about AMEP implementations.
