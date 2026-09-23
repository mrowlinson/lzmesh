#!/usr/bin/env python3
"""probe_za_sets — ZA-base site-byte sweeps + SAME-row locus + index-row S3.3.d (oracle-only)."""
import sys, json, hashlib, random, struct
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe')
from oq import verdict

R8 = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec/round8/'
ALG = {'0xe00': 0xe00, '0xe01': 0xe01, '0xe05': 0xe05, '0xe09': 0xe09}

def seed_rng(i, s, x):
    h = hashlib.sha256(("%s|%s|%d" % (i, s, x)).encode()).digest()
    return random.Random(int.from_bytes(h[:8], "big"))

def unmutate(r, m):
    n = len(m)
    rng = seed_rng(r["input"], r["selector"], r["mut_idx"])
    b = bytearray(m); op = r["mut"]; sites = None
    if op == "swap2":
        i = rng.randrange(n - 1); b[i], b[i + 1] = b[i + 1], b[i]; sites = [i, i + 1]
    elif op == "bit1":
        s = rng.randrange(n * 8); b[s // 8] ^= (1 << (s % 8)); sites = [s // 8]
    elif op == "bit3":
        ss = sorted(rng.sample(range(n * 8), 3))
        for s in ss:
            b[s // 8] ^= (1 << (s % 8))
        sites = sorted(set(s // 8 for s in ss))
    return bytes(b), sites, op

za = []
for sh in range(8):
    for line in open(f"{R8}shard{sh:02d}/findings.jsonl"):
        r = json.loads(line)
        if r.get("bucket") == "DEC_ZERO_ASYM":
            za.append((sh, r))

def find_row(pred):
    for sh, r in za:
        m = open(f"{R8}shard{sh:02d}/vectors/{r['vector']}", 'rb').read()
        if r["mut"] not in ("bit1", "swap2", "bit3"):
            continue
        b, sites, op = unmutate(r, m)
        if pred(r, m, sites):
            return sh, r, b, m, sites, op
    return None

def sweep_site(b, pos, alg, raw):
    acc = []
    for v in range(256):
        m = bytearray(b); m[pos] = v
        st, _, _ = verdict(bytes(m), alg, raw)
        if st == "ok":
            acc.append(v)
    return acc

print("== ZA site-byte sweeps on reconstructed bases (Apple accept set at site)")
targets = [
    ("rep-pre e05", lambda r, m, s: r["selector"] == "0xe05" and len(s) == 1 and 9 <= s[0] <= 30),
    ("rep-pre e09", lambda r, m, s: r["selector"] == "0xe09" and len(s) == 1 and 9 <= s[0] <= 30),
    ("rep-pre e01", lambda r, m, s: r["selector"] == "0xe01" and len(s) == 1 and 9 <= s[0] <= 30),
    ("payload e00", lambda r, m, s: r["selector"] == "0xe00" and len(s) == 1 and 20 <= s[0] <= 60 and len(m) < 500),
]
for name, pred in targets:
    f = find_row(pred)
    if not f:
        print(f"{name}: NO ROW"); continue
    sh, r, b, m, sites, op = f
    alg = ALG[r["selector"]]
    pos = sites[0]
    ds, bo, fo = struct.unpack_from("<IHH", b, 1)
    acc = sweep_site(b, pos, alg, r["raw_len"])
    lo, hi = (min(acc), max(acc)) if acc else (-1, -1)
    contig = acc == list(range(lo, hi + 1)) if acc else False
    print(f"{name}: {r['input']} {r['selector']} {op} pos={pos} len={len(m)} ds={ds} bo={bo} fo={fo} "
          f"baseB=0x{b[pos]:02x} mutB=0x{m[pos]:02x} n={len(acc)} [{lo},{hi}] contig={contig}")
    if len(acc) <= 40:
        print(f"   vals: {' '.join('0x%02x' % v for v in acc)}")

print("\n== SAME-output rows locus detail")
for want in (('s05-n513-run', '0xe00'), ('s02-n65-sparse', '0xe01')):
    for sh, r in za:
        if (r["input"], r["selector"]) == want and r["mut"] in ("bit1", "swap2", "bit3"):
            m = open(f"{R8}shard{sh:02d}/vectors/{r['vector']}", 'rb').read()
            b, sites, op = unmutate(r, m)
            alg = ALG[r["selector"]]
            stb, retb, outb = verdict(b, alg, r["raw_len"])
            stm, retm, outm = verdict(m, alg, r["raw_len"])
            ds, bo, fo = struct.unpack_from("<IHH", b, 1)
            print(f"{want} {op} sites={sites} len={len(m)} ds={ds} bo={bo} fo={fo} "
                  f"baseB={[hex(b[s]) for s in sites]} mutB={[hex(m[s]) for s in sites]} "
                  f"base={stb}/{retb} mut={stm}/{retm} outeq={outb == outm}")
            print(f"   base hex: {b.hex()}")
            print(f"   mut  hex: {m.hex()}")

print("\n== index-site rows: SAME-or-DIFF (S3.3.d skip test)")
count = 0
for sh, r in za:
    if count >= 8:
        break
    if r["mut"] not in ("bit1", "swap2", "bit3"):
        continue
    m = open(f"{R8}shard{sh:02d}/vectors/{r['vector']}", 'rb').read()
    if m[0] != 1 or len(m) < 9:
        continue
    ds, bo, fo = struct.unpack_from("<IHH", m, 1)
    if fo <= bo or len(m) <= fo - 1:
        continue
    ib = m[fo - 1] >> 3
    if not (1 <= ib <= 31):
        continue
    idxs = max(4, (7 * ib + 12) >> 3)
    b, sites, op = unmutate(r, m)
    if not any(fo - idxs <= s < fo for s in sites):
        continue
    alg = ALG[r["selector"]]
    stb, retb, outb = verdict(b, alg, r["raw_len"])
    stm, retm, outm = verdict(m, alg, r["raw_len"])
    rel = "SAME" if outm == outb else ("DIFF" if stm == "ok" else "mut-refused?!")
    print(f"{r['input']} {r['selector']} {op} sites={sites} idxRange=[{fo - idxs},{fo}) ib={ib} "
          f"base={stb}/{retb} mut={stm}/{retm} {rel}")
    count += 1
