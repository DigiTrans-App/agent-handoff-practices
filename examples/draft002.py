"""Draft 002 v0.1. Run with Python 3.10+ using fictional in-memory records only.

This checks a proposed recovery policy. No network, live queue, AMEP verifier,
payment or delivery system is involved. Evidence verdicts are left to AMEP.
"""
from collections import Counter
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Job:
    key: str
    request: str
    revision: str


@dataclass
class Client:
    tracked: dict = field(default_factory=dict)
    queries: list = field(default_factory=list)
    sends: list = field(default_factory=list)
    deliveries: list = field(default_factory=list)

    def recover(self, request, revision, job):
        # The input is a trusted snapshot, not a query by this client.
        if job is None:
            return "hold-unavailable"
        if job.request != request:
            self.queries.append(request)  # simulated lookup with no answer
            return "hold-lookup"
        if job.revision != revision:
            return "hold-conflict"
        self.tracked[request] = job.key
        return "track"


cases = [
    ("D002-1", Job("J8", "R17", "V2"), "track", {"R17": "J8"}, []),
    ("D002-2", Job("J8", "R18", "V2"), "hold-lookup", {}, ["R17"]),
    ("D002-3", Job("J8", "R17", "V1"), "hold-conflict", {}, []),
    ("D002-4", None, "hold-unavailable", {}, []),
]


def run(client_type=Client):
    counts = Counter()
    for case, job, decision, tracked, queries in cases:
        client = client_type()
        for attempt in (1, 2):
            actual = client.recover("R17", "V2", job)
            observed = (actual, client.tracked, client.queries, client.sends, client.deliveries)
            expected = (decision, tracked, queries * attempt, [], [])
            if observed != expected:
                raise AssertionError((case, attempt, observed, expected))
            counts[actual] += 1
            print(case, attempt, actual, "jobs", client.tracked, "cumulative queries",
                  client.queries, "sends", len(client.sends), "delivery claims", len(client.deliveries))
    return dict(counts)


if __name__ == "__main__":
    print(run())
