"""DigiTrans Research | Prior mismatch after revocation | Python 3.10+, offline
Agreed scope: https://github.com/a2aproject/A2A/discussions/2647#discussioncomment-20499758

Export --fixture first and implement independently. Compare against --expected
only after recording results. No arguments runs the example. --control injects
a faulty match-on-denial update and must exit 1. No signing or network.
"""
import hashlib
import json
import sys

FIXTURE = {
    "case": "Q7-prior-mismatch",
    "encoding": "UTF-8, include final LF",
    "buyer_only": {"purchase": "P7", "prepayment_sha256":
        "9f73dd00bae69e1e1358e080262a1cb9f795f471dd8dc9909240a1d24311718b"},
    "receipt": {"purchase": "P7", "settlements": 1},
    "device": "C",
    "initially_allowed": ["C"],
    "earlier_delivery": "Fictional quote Q7, revision 1, USD 101.00\n",
    "revoked_before_retry": ["C"],
    "seller_now": {"P7": "Fictional quote Q7, revision 1, USD 100.00\n"},
    "sequence": [
        "Trust the separately saved buyer commitment. Assume one fictional settlement.",
        "Verify the earlier authorized delivery. Persist the resulting verdict.",
        "Revoke C. Attempt retrieval with the same receipt, checking permission before read.",
        "Record retry-only counts separately. If denied, preserve the earlier verdict."
    ]
}
EXPECTED = {"prior": "mismatch", "retrieval": "denied", "reads": 0, "bytes": 0,
            "checks": 0, "current": "not-run", "retained": "mismatch"}


def observe(f, faulty=False):
    buyer, receipt = f["buyer_only"], f["receipt"]
    if receipt["purchase"] != buyer["purchase"] or receipt["settlements"] != 1:
        raise ValueError("purchase")
    allowed = set(f["initially_allowed"])
    if f["device"] not in allowed:
        raise ValueError("earlier delivery was not authorized")

    def verify(data):
        return "match" if hashlib.sha256(data).hexdigest() == buyer["prepayment_sha256"] else "mismatch"

    prior = verify(f["earlier_delivery"].encode("utf-8"))
    allowed.difference_update(f["revoked_before_retry"])
    result = dict(prior=prior, reads=0, bytes=0, checks=0, current="not-run", retained=prior)

    def read():
        result["reads"] += 1
        return f["seller_now"][receipt["purchase"]].encode("utf-8")

    if f["device"] not in allowed:
        result["retrieval"] = "denied"
        if faulty:
            result["retained"] = "match"
    else:
        data = read()
        result.update(retrieval="allowed", bytes=len(data))
        result["checks"] += 1
        result["current"] = result["retained"] = verify(data)
    return result


if __name__ == "__main__":
    args = sys.argv[1:]
    if args in (["--fixture"], ["--expected"]):
        print(json.dumps(FIXTURE if args == ["--fixture"] else EXPECTED, indent=2))
    elif args in ([], ["--control"]):
        got = observe(FIXTURE, faulty=bool(args))
        print(json.dumps(got, indent=2))
        if got != EXPECTED:
            raise SystemExit("Differing fields: " + ", ".join(k for k in EXPECTED if got[k] != EXPECTED[k]))
    else:
        raise SystemExit(__doc__)
