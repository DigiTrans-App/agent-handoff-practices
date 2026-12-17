"""Offline reference check. Requires Python 3 and cryptography. No network or payments."""
import json
import sqlite3
import tempfile
from hashlib import sha256
from pathlib import Path
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

data = json.loads(Path(__file__).with_name('receipt-replay-v1.json').read_text())
r = data['receipt']
raw = r['signed_utf8'].encode()
key = Ed25519PublicKey.from_public_bytes(bytes.fromhex(r['public_key_hex']))
if not __debug__:
    raise RuntimeError("Run with assertions enabled")
assert sha256(raw).hexdigest() == r['receipt_sha256']
assert [row['context'] for row in data['presentations']] == ['T1', 'T1', 'T2']
print('receipt SHA-256', r['receipt_sha256'])
with tempfile.TemporaryDirectory() as folder:
    for step, row in enumerate(data['presentations'], 1):
        task = row['context']
        expected = dict(task_id=task, nonce='N-' + task,
                        request_hash=sha256(task.encode()).hexdigest(),
                        result_hash=sha256(b'identical result').hexdigest())
        assert expected == data['contexts'][task]
        key.verify(bytes.fromhex(r['signature_hex']), raw)
        bound = json.loads(raw) == expected
        assert bound == row['binding_matches'] == (step != 3)
        db = sqlite3.connect(Path(folder) / 'test.sqlite')
        with db:
            db.execute('CREATE TABLE IF NOT EXISTS ledger (id INTEGER PRIMARY KEY, nonce TEXT UNIQUE, receipt TEXT UNIQUE)')
            added, ref, verdict = 0, None, 'task mismatch'
            if bound:
                added = db.execute('INSERT OR IGNORE INTO ledger(nonce,receipt) VALUES (?,?)',
                                   (expected['nonce'], r['receipt_sha256'])).rowcount
                verdict = 'recorded' if added else 'replay'
                ref = db.execute('SELECT id FROM ledger WHERE receipt=?', (r['receipt_sha256'],)).fetchone()[0]
            total = db.execute('SELECT COUNT(*) FROM ledger').fetchone()[0]
            assert not db.execute("SELECT id FROM ledger WHERE nonce='N-T2'").fetchall()
        db.close()
        assert total == row['cumulative_settlements'] == 1
        assert added == row['new_settlements'] == int(step == 1)
        assert ref == (None if step == 3 else 1)
        print(step, task, verdict, 'new', added, 'total', total, 'test reference', ref)
