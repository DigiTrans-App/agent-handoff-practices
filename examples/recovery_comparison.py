"""DigiTrans Research DTR-002. Python 3.12 + cryptography. Offline, synthetic.
Run: python recovery_comparison.py expected.json
Reference: https://github.com/stafordtituss/amep/blob/e022f25df7989157965e2c12526b96a7f7b1c876/interop/standalone-acknowledgment/recovery/expected.json
Also place examples/draft002.py beside this file. Expected data is read only
after computing results. This limited model is not an AMEP packet verifier.
"""
import hashlib, json, sqlite3, sys, tempfile
from pathlib import Path
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.exceptions import InvalidSignature
from draft002 import Client, Job

def check(ok, label):
    if not ok:
        raise AssertionError(label)

def data(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":")).encode()

def digest(obj):
    return hashlib.sha256(data(obj)).hexdigest()

keys = {who: Ed25519PrivateKey.generate() for who in ("host", "queue", "registry")}
def sign(role, **fields):
    return fields, keys[role].sign(data(fields))

def read(role, record):
    fields, signature = record
    keys[role].public_key().verify(signature, data(fields))
    return fields

assessment = "a2a:task-a-0042:assess"
r17, r18 = ["buyer:review-queue:enqueue-004"+n for n in "23"]
op = "op-queue-sf-0042-v2"
def args(rev):
    return digest(["sf-0042",rev])
def call(name, operation, at):
    return sign("host", invocation=name, operation=operation, at=at,
                args_digest=args("V2"), assessment=assessment)
original = call(r17,op,120)
a = sign("registry", name=assessment, file="sf-0042")
ack = sign("host", statement=digest(a[0]), at=130)

def job(ref, received="V2", executed=None, local="V2"):
    if ref is None:
        return None
    target = original if ref==r17 else call(ref,"other",120)
    binding = dict(invocation=ref, invocation_digest=digest(target[0]))
    return (sign("queue", **binding, args_digest=args(received), task="J8"),
            sign("queue", **binding, executed=executed, effect_count=1), local)

def verdict(status="preserved", rule="-", blame=None, **gap):
    return dict(outcome=status, invariant=rule, blame=blame, gaps=[gap] if gap else [])

def evaluate(bundle):
    reg = read("registry", a)
    req = read("host",original)
    receipt = read("host",ack)
    check(receipt["statement"]==digest(reg) and req["assessment"]==reg["name"],"receipt")
    results = {reg["name"]:verdict()}
    ref=req["invocation"]
    effect=False
    state=verdict("unresolved","I7",need="receipt",ref=ref)
    observed=None
    if bundle:
        statement, evidence, local=bundle
        st, ev=read("queue",statement),read("queue",evidence)
        check(all(st[k]==ev[k] for k in ("invocation","invocation_digest")),"record pair")
        observed=Job(st["task"],st["invocation"],local)
        if st["invocation"]!=ref:
            results["e-j8"]=verdict("unresolved","I11",need="invocation",ref=st["invocation"])
        else:
            check(st["invocation_digest"]==digest(req),"wrong binding")
            effect=ev["effect_count"]>0
            if st["args_digest"]!=req["args_digest"]:
                state=verdict("violated","I2","transport")
            elif ev["executed"] is not None and args(ev["executed"])!=req["args_digest"]:
                state=verdict("violated","I2","server")
            elif receipt["at"]>req["at"]:
                state=verdict("unresolved","I7",need="acknowledgment",ref=assessment,cause="after_the_call")
            else:
                state=verdict()
    results[ref]=state
    retry=read("host",call("retry",op,140))
    check(receipt["at"]<retry["at"] and retry["operation"]==req["operation"],"retry setup")
    # Conditional evidence verdict if the same-operation resend takes effect.
    resend=(verdict("violated","I2","agent") if effect else
            verdict("unresolved","I7",need="held_outcome",ref=ref))
    c=Client()
    actions=[c.recover(ref,"V2",observed) for _ in range(2)]
    return dict(results=results,acknowledgments={"ack-0042":"counts"},
                verdict={k:state[k] for k in ("outcome","invariant")},resend=resend,
                actions=actions,tracked=c.tracked,queries=c.queries,sends=c.sends,claims=c.deliveries)

def retry_experiment(policy, changed, prior, distinct=False):
    # A durable reservation exists even when no queue result has arrived.
    # Ledger and queue share a transaction here. No distributed guarantee.
    with tempfile.TemporaryDirectory() as td:
        path=Path(td)/"demo.db"
        def attempt(operation,intent,first=False):
            db=sqlite3.connect(path)
            try:
                with db:
                    db.execute("create table if not exists ledger (k text primary key)")
                    db.execute("create table if not exists queue (intent text)")
                    key={"operation":operation,"intent":intent,"ack":operation}[policy]
                    if not first and read("host",ack)["at"]>140:
                        return "late"
                    if policy!="ack" and not db.execute(
                        "insert or ignore into ledger values (?)",(key,)).rowcount:
                        return "held"
                    if not first or prior:
                        db.execute("insert into queue values (?)",(intent,))
                    return "admitted"
            finally:
                db.close()
        attempt(op,"intent-17",True)
        status=attempt("new-op" if changed else op,"intent-19" if distinct else "intent-17")
        db=sqlite3.connect(path)
        rows=db.execute("select intent from queue").fetchall()
        db.close()
        return status,len(rows),len(rows)-len(set(rows))

def main():
    bundles=[job(r17),job(r18),job(r17,"V1",local="V1"),None]
    computed=[evaluate(x) for x in bundles]
    variants=[evaluate(job(r17,executed="V1",local="V1")),evaluate(job(r17,local="V1"))]
    # Negative controls: invalid signature and a re-signed, unrelated binding.
    st,ev,local=bundles[0]
    try:
        evaluate((({**st[0],"args_digest":args("V1")},st[1]),ev,local))
    except InvalidSignature:
        print("Rejected modified signed statement")
    else:
        raise AssertionError("tamper accepted")
    try:
        evaluate((sign("queue",**{**st[0],"invocation_digest":"wrong"}),
                  sign("queue",**{**ev[0],"invocation_digest":"wrong"}),local))
    except AssertionError as err:
        check(str(err)=="wrong binding","binding test")
        print("Rejected mismatched invocation digest")
    else:
        raise AssertionError("bad binding accepted")
    for prior in (True,False):
        for policy in ("ack","operation","intent"):
            for changed in (False,True):
                result=retry_experiment(policy,changed,prior)
                admitted=policy=="ack" or (changed and policy=="operation")
                check(result==("admitted" if admitted else "held",int(prior)+int(admitted),
                               int(prior and admitted)), "retry behavior")
                print("prior effect",prior,policy,"fresh ID",changed,"status/entries/duplicates",result)
    check(retry_experiment("intent",True,True,True)==("admitted",2,0),"distinct intent")
    print("Distinct authorized intent admitted")
    raw=Path(sys.argv[1]).read_bytes()
    check(hashlib.sha256(raw.rstrip()+b"\n").hexdigest()=="3e835a90cff66b946316d6cc63dad1b3289f9bc1d80abcfa07cda9a5dcb2deef","reference version")
    expected={x["d002"]:x for x in json.loads(raw)["cases"].values()}
    for i,row in enumerate(computed,1):
        name=f"D002-{i}"
        ref=expected[name]
        for k in ("results","verdict","acknowledgments"):
            check(row[k]==ref[k],(name,k,row[k],ref[k]))
        for k in ("outcome","invariant","blame","gaps"):
            check(row["resend"][k]==ref["resend"].get(k,[]),(name,k))
        decision=["track","hold-lookup","hold-conflict","hold-unavailable"][i-1]
        check(row["actions"]==[decision]*2 and row["queries"]==([r17]*2 if i==2 else [])
              and row["tracked"]==({r17:"J8"} if i==1 else {}) and not row["sends"] and not row["claims"],name)
        print(name,"matched",json.dumps(row,sort_keys=True))
    server,metadata=[v["results"][r17] for v in variants]
    target=expected["D002-3"]["variants"]["queue received V2, queued V1"]["result"]
    check(all(server[k]==v for k,v in target.items()),"server")
    check(metadata==computed[0]["results"][r17],"metadata")
    check(all(v["actions"]==["hold-conflict"]*2 for v in variants),"local conflict")
    print("Variants: signed execution mismatch -> server I2; metadata only -> late I7; both held locally")

if __name__=="__main__":
    main()
