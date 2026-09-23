#!/usr/bin/env python3
"""R21 PAIR-PROV-REPLAY step 3: re-redrive 469+8+10+3 vs FRESH pair.

Fresh pair = scratch-built port_cli (step 2, sha 8fcc95b8) + R11 frozen
oracle_probe (step 1, bit-identical R10->R11, sha 5bd4fef5).
Recipe: audit-R28 T5 + redrive_closure/rev8/char/drain_r11.py logic, inlined.
Data: fuzzdec pools + R10/R11 findings/vectors/repros (record-named only).
Pins: closure/rev8/char/drain_r11.log + R10 manifest + added_r10.txt.
"""
import base64, hashlib, json, os, random, subprocess, sys
from collections import Counter

CR = '/Users/mrowlinson/Projects/LZMESH-cleanroom'
R1 = CR + '/tmp/fuzzdec'
R10 = R1 + '/round10'; R11 = R1 + '/round11'
HERE = CR + '/tmp/compverify/round21'
O = [R11 + '/bin/oracle_probe.frozen']
P = [HERE + '/scratch-tree/port_cli']

OPS = ["append_garbage", "bit1", "bit3", "byte1", "byte4", "dup_concat",
       "empty", "ff_fill", "head_cut", "onebyte", "prepend_garbage",
       "splice_del", "splice_ins", "swap2", "trunc1", "truncN",
       "trunc_half", "zeros"]

def seed_rng(input_id, sel, idx):
    h = hashlib.sha256(("%s|%s|%d" % (input_id, sel, idx)).encode()).digest()
    return random.Random(int.from_bytes(h[:8], "big"))

def mutate(op, rng, stream):
    n = len(stream)
    if op == "append_garbage":
        return stream + bytes(rng.randrange(256) for _ in range(1 + rng.randrange(64)))
    if op == "prepend_garbage":
        return bytes(rng.randrange(256) for _ in range(1 + rng.randrange(64))) + stream
    if op == "dup_concat":
        return stream + stream
    if op == "empty":
        return b""
    if op == "onebyte":
        return bytes([rng.randrange(256)])
    if op == "zeros":
        return b"\x00" * n
    if op == "ff_fill":
        return b"\xff" * n
    if op == "trunc1":
        return stream[:-1] if n else b""
    if op == "trunc_half":
        return stream[:n // 2]
    if op == "truncN":
        return stream[:rng.randrange(n)] if n else b""
    if op == "head_cut":
        return b"" if not n else stream[1 + rng.randrange(n):]
    if op == "splice_del":
        if not n:
            return b""
        a = rng.randrange(n); b = a + 1 + rng.randrange(n - a)
        return stream[:a] + stream[b:]
    if op == "splice_ins":
        ins = bytes(rng.randrange(256) for _ in range(1 + rng.randrange(64)))
        at = rng.randrange(n + 1)
        return stream[:at] + ins + stream[at:]
    if op in ("bit1", "bit3"):
        if not n:
            return stream
        b = bytearray(stream)
        for pos in rng.sample(range(n * 8), min(n * 8, 1 if op == "bit1" else 3)):
            b[pos // 8] ^= (1 << (pos % 8))
        return bytes(b)
    if op in ("byte1", "byte4"):
        if not n:
            return stream
        b = bytearray(stream)
        for i in rng.sample(range(n), min(n, 1 if op == "byte1" else 4)):
            b[i] = rng.randrange(256)
        return bytes(b)
    if op == "swap2":
        if n < 2:
            return stream
        b = bytearray(stream)
        i = rng.randrange(n - 1)
        b[i], b[i + 1] = b[i + 1], b[i]
        return bytes(b)
    raise ValueError(op)

def run(argv, sel, data, ds, timeout=60):
    e = dict(os.environ, DECODE_SIZE=str(ds))
    p = subprocess.run(argv + ['dec', sel], input=data,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                       timeout=timeout, env=e)
    return (p.returncode, p.stdout)

def sha16(b):
    return hashlib.sha256(b).hexdigest()[:16]

pool = {}
for s in ['%02d' % i for i in range(8)]:
    for line in open('%s/shard%s.pool.jsonl' % (R1, s)):
        r = json.loads(line)
        pool[(s, r['input'], r['selector'])] = r

def load(rounddir):
    out = {}
    for s in ['%02d' % i for i in range(8)]:
        for line in open('%s/shard%s/findings.jsonl' % (rounddir, s)):
            r = json.loads(line)
            out[(s, r['input'], r['selector'], r.get('mut_idx', 'valid'))] = r
    return out

r10 = load(R10); r11 = load(R11)
print('R10 findings: %d  R11 findings: %d' % (len(r10), len(r11)))
sys.stdout.flush()

# ---- Pool A: 469 closure (R10-only rows) ----
todo = sorted(set(r10) - set(r11), key=lambda k: (k[0], k[1], k[2], str(k[3])))
print('POOL-A todo: %d (pin 469)' % len(todo))
ca = Counter(); exa = []
regen_ident = 0; regen_div = []
for (s, i, sel, m) in todo:
    r = r10[(s, i, sel, m)]
    pr = pool[(s, i, sel)]; ds = pr['raw_len'] + 1024
    stream = base64.b64decode(pr['stream_b64'])
    if m == 'valid':
        data = stream
    else:
        data = open('%s/shard%s/vectors/%s' % (R10, s, r['vector']), 'rb').read()
        fresh = mutate(OPS[m % 18], seed_rng(i, sel, m), stream)
        if fresh == data:
            regen_ident += 1
        else:
            regen_div.append((s, i, sel, m, len(fresh), len(data)))
    cs = sel.split('x')[-1]
    orc, oo = run(O, cs, data, ds); prc, po = run(P, cs, data, ds)
    was = '%s/%s' % (r['bucket'], r['check'])
    if orc == 0 and prc == 0 and oo == po:
        ca['was-%s/now-both-ok-equal' % was] += 1
    elif orc == 10 and prc == 10:
        ca['was-%s/now-both-refused' % was] += 1
    else:
        ca['was-%s/now-o%d/p%d%s' % (was, orc, prc,
            '-DIFF' if (orc == 0 and prc == 0) else '')] += 1
        exa.append(((s, i, sel, m), orc, prc, len(oo), len(po)))
print('POOL-A verdicts:', dict(ca))
print('POOL-A regen-ident: %d  regen-diverge: %d' % (regen_ident, len(regen_div)))
for e in exa[:15]:
    print('POOL-A EX', e)
for e in regen_div[:10]:
    print('POOL-A REGENDIV', e)
only11 = set(r11) - set(r10)
print('R11-only rows: %d (pin 0)' % len(only11))
sys.stdout.flush()

# ---- Pool B: REV-8 regen + redrive ----
REV8 = [('00', 's01-n100-sparse', '0xe00', 13),
        ('01', 's02-n65-sparse', '0xe00', 31),
        ('02', 's04-n63-sparse', '0xe00', 31),
        ('03', 's07-n100-sparse', '0xe00', 39),
        ('03', 's07-n128-period', '0xe00', 13),
        ('04', 's09-n64-sparse', '0xe00', 31),
        ('05', 's11-n256-alphabet', '0xe00', 38),
        ('07', 's15-n64-sparse', '0xe00', 38)]
cb = Counter()
for (s, i, sel, m) in REV8:
    pr = pool[(s, i, sel)]
    data = mutate(OPS[m % 18], seed_rng(i, sel, m), base64.b64decode(pr['stream_b64']))
    ds = pr['raw_len'] + 1024
    cs = sel.split('x')[-1]
    orc, oo = run(O, cs, data, ds); prc, po = run(P, cs, data, ds)
    ok = (orc == 10 and prc == 10)
    cb['both-refused' if ok else 'DIVERGE-o%d/p%d' % (orc, prc)] += 1
    print('POOL-B %s %s %s m=%d op=%s raw=%d len=%d sha=%s o=%d p=%d %s' % (
        s, i, sel, m, OPS[m % 18], pr['raw_len'], len(data), sha16(data),
        orc, prc, 'CLOSED-both-refused' if ok else 'NOT-CLOSED?!!'))
print('POOL-B verdicts:', dict(cb))
sys.stdout.flush()

# ---- Pool C: 10 smallest ZA ----
zas = sorted([k for k, r in r11.items() if r['bucket'] == 'DEC_ZERO_ASYM'],
             key=lambda k: r11[k].get('mut_len', 9**9))[:10]
cc = Counter()
for (s, i, sel, m) in zas:
    r = r11[(s, i, sel, m)]
    pr = pool[(s, i, sel)]; ds = pr['raw_len'] + 1024
    data = open('%s/shard%s/vectors/%s' % (R11, s, r['vector']), 'rb').read()
    cs = sel.split('x')[-1]
    o11, oo11 = run(O, cs, data, ds); p11, po11 = run(P, cs, data, ds)
    ok = (o11 == 0 and p11 == 10)
    cc['ZA' if ok else 'DIVERGE-o%d/p%d' % (o11, p11)] += 1
    print('POOL-C %s %s %s m=%s op=%s raw=%d o=%d/%dB p=%d %s' % (
        s, i, sel, m, r['mut'], pr['raw_len'], o11, len(oo11), p11,
        'ZA-CONFIRMED' if ok else 'MOVED?!!'))
print('POOL-C verdicts:', dict(cc))
sys.stdout.flush()

# ---- Pool D: 3 R10-lineage repros ----
mani10 = json.load(open(R10 + '/repros/manifest.json'))
cd = Counter()
for m in mani10:
    data = open(R10 + '/repros/' + m['file'], 'rb').read()
    sha_ok = (sha16(data) == m['sha16'])
    head_ok = (data[:23].hex() == m['head'])
    ds = m['raw_len'] + 1024
    cs = m['selector'].split('x')[-1]
    orc, oo = run(O, cs, data, ds); prc, po = run(P, cs, data, ds)
    now = 'o=%s/p=%s' % ({0: 'ok', 10: 'ref'}.get(orc, orc),
                         {0: 'ok', 10: 'ref'}.get(prc, prc))
    if orc == 0 and prc == 0:
        now += ('-EQUAL%dB' % len(oo) if oo == po else '-DIFF')
    exp = (orc == 0 and prc == 0 and oo == po and len(oo) == m['raw_len'])
    cd['lineage-equal' if exp else 'DIVERGE-' + now] += 1
    print('POOL-D %s sha=%s head=%s was=%s now=%s %s' % (
        m['name'], 'OK' if sha_ok else 'MISMATCH',
        'OK' if head_ok else 'MISMATCH', m['bucket'], now,
        'LINEAGE-EQUAL' if exp else 'DIVERGE?!!'))
print('POOL-D verdicts:', dict(cd))
print('R21-REPLAY-DONE')
