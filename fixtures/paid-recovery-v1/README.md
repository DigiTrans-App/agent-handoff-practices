# Does revoking access invalidate an earlier file check?

DigiTrans Research · Replication note · 17 December 2026 · v1.0

**In this two-device example, the revoked device received no bytes and the buyer’s earlier match remained intact.** A reviewer answering “Can this device retrieve the file now?” needs a current permission decision. A reviewer asking “Did the earlier file match?” needs the earlier verification record.

## What was agreed and observed

[Brennan’s team proposed the rule](https://github.com/a2aproject/A2A/discussions/2647#discussioncomment-20498952) before DigiTrans published the [fixture](https://github.com/DigiTrans-App/agent-handoff-practices/blob/2b769b46ccd758dda02e08928c0a2b4c4f7a08f9/fixtures/paid-recovery-v1/recovery.py). One fictional purchase gives two devices the same receipt. The buyer saves a SHA-256 digest separately before settlement, then checks the original quote. The starting verdict is a match. Device C loses permission after settlement.

| Device | Retrieval | New file check | Prior verdict retained |
| --- | --- | --- | --- |
| B, authorized | 43 bytes including the final line feed | One check, match | Match |
| C, revoked | Denied before read, zero bytes | No check | Match |

DigiTrans obtained these observations locally. [@zambodotdev reported](https://github.com/a2aproject/A2A/discussions/2647#discussioncomment-20499409) the same values both by running the example and by implementing the check independently from the exported inputs. The team described its “not checked” label as equivalent to our `not-run`. A skipped check contributes no new evidence about the file.

The external implementation is described by its authors. DigiTrans has not inspected its source. This result covers two offline cases with assumed identity, logically separated records and simulated settlement. It establishes no production performance, live payment, cryptographic access enforcement, AER-1 conformance or endorsement.

## Reproduce independently

Use Python 3.10 or later in this directory. No dependencies or credentials are required. Review [recovery.py](recovery.py) before running it. Its SHA-256 is `0b27b2a3cf4352d352ce0583078356780f9455564330c0a3d9812dd8c56abec1`.

1. Export the inputs with `python3 -I recovery.py --fixture > inputs.json`.
2. In a separate implementation, compute the baseline from the exact UTF-8 bytes and buyer digest. Apply revocation before either retrieval. For each attempt record permission, bytes, number of checks, current outcome, prior verdict and retained verdict.
3. Freeze your observations, then compare with `python3 -I recovery.py --expected`. Run `python3 -I recovery.py` to see DigiTrans’s example.

A useful follow-up would start with a prior mismatch. A denied attempt should preserve that mismatch just as it preserved the earlier match here. This extension is outside the reported replication.
