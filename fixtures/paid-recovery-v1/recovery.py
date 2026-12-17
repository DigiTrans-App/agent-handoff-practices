"""DigiTrans Research | Two-device recovery v1 | Python 3.10+, offline.

python3 -I recovery.py --fixture   Print JSON inputs for an independent implementation.
python3 -I recovery.py             Run the two cases and compare with the fixed oracle.
python3 -I recovery.py --expected  Print expected observations only.

Rule fixed in https://github.com/a2aproject/A2A/discussions/2647#discussioncomment-20498952
Revocation changes retrieval only. Use the buyer's separate SHA-256 saved
before settlement. On refusal do not invoke file verification or overwrite
the previous verdict. A receipt identifies the purchase and grants no access.

Fictional policy model. Identity is assumed authenticated. Logical stores
share one process. No real settlement, device authentication or AER-1 claim.
"""
import hashlib
import json
import sys

# Fixed before execution. Both devices start with the same earlier buyer verdict.
EXPECTED = {
    "B": dict(retrieval="allowed", bytes=43, checks=1, current="match", prior="match", retained="match"),
    "C": dict(retrieval="denied", bytes=0, checks=0, current="not-run", prior="match", retained="match"),
}
FIXTURE = {
    "version": 1,
    "buyer_only": {
        "purchase": "P7",
        "prepayment_sha256": "9f73dd00bae69e1e1358e080262a1cb9f795f471dd8dc9909240a1d24311718b",
    },
    "seller": {"P7": "Fictional quote Q7, revision 1, USD 100.00\n"},
    "encoding": "UTF-8 including final LF",
    "receipt": {"purchase": "P7", "buyer": "A", "settlements": 1},
    "initial_devices_for_A": ["B", "C"],
    "revoke_after_settlement": ["C"],
    "attempts": ["B", "C"],
    "timeline": [
        "Buyer saves commitment separately before settlement.",
        "Settle P7 once. Buyer verifies original bytes and retains verdict.",
        "Revoke C. Both devices present the same receipt for P7.",
        "Evaluate each retrieval separately against the same prior verdict.",
    ],
}


def verify(data, anchor):
    return "match" if hashlib.sha256(data).hexdigest() == anchor else "mismatch"


def retrieve(store, purchase, permitted, device):
    if device not in permitted:
        return None
    return store[purchase].encode("utf-8")


def observe(data, prior, anchor, checker=verify):
    if data is None:
        return dict(retrieval="denied", bytes=0, checks=0, current="not-run",
                    prior=prior, retained=prior)
    verdict = checker(data, anchor)
    return dict(retrieval="allowed", bytes=len(data), checks=1, current=verdict,
                prior=prior, retained=verdict)


def run(f):
    buyer = f["buyer_only"]
    anchor = buyer["prepayment_sha256"]
    receipt = f["receipt"]
    purchase = receipt["purchase"]
    if purchase != buyer["purchase"] or receipt["settlements"] != 1 or receipt["buyer"] != "A":
        raise ValueError("Unexpected purchase")
    store = f["seller"]
    prior = verify(store[purchase].encode("utf-8"), anchor)
    if prior != "match":
        raise ValueError("Baseline file differs from buyer commitment")
    permitted = set(f["initial_devices_for_A"]) - set(f["revoke_after_settlement"])
    return {d: observe(retrieve(store, purchase, permitted, d), prior, anchor)
            for d in f["attempts"]}


if __name__ == "__main__":
    options = {"--fixture": FIXTURE, "--expected": EXPECTED}
    if not sys.argv[1:]:
        result = run(FIXTURE)
        print(json.dumps(result, indent=2))
        if result != EXPECTED:
            raise SystemExit("FAIL: observations differ from fixed criteria")
    elif len(sys.argv) == 2 and sys.argv[1] in options:
        print(json.dumps(options[sys.argv[1]], indent=2))
    else:
        raise SystemExit(__doc__)
