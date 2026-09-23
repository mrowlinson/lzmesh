#!/usr/bin/env python3
"""probe_za_probe — multiblock relabel + base/mutant output compare + S3.3.d + litc/ds + n258+ (oracle-only)."""
import sys, json, hashlib, random, struct
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe')
from oq import verdict, encode, parse_comp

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

def walk_blocks(m):
    """Walk COMP/RAW blocks. Returns list of (off, kind, ds/rd, end)."""
    out = []
    o = 0
    n = len(m)
    while o < n:
        t = m[o]
        if t == 0x01 and o + 9 <= n:
            ds, bo, fo = struct.unpack_from("<IHH", m, o + 1)
            pend = o + fo + 10
            end = pend + 1 if pend < n and m[pend] == 0xFF else pend
            out.append((o, 'COMP', ds, bo, fo, min(end, n)))
            o = min(end, n) if end > o else n
        elif t == 0x00 and o + 5 <= n:
            (rd,) = struct.unpack_from("<I", m, o + 1)
            end = min(o + 5 + rd, n)
            out.append((o, 'RAW', rd, None, None, end))
            o = end if end > o else n
        else:
            out.append((o, f'TAG{t:#x}', None, None, None, n))
            break
    return out

za = []
for sh in range(8):
    for line in open(f"{R8}shard{sh:02d}/findings.jsonl"):
        r = json.loads(line)
        if r.get("bucket") == "DEC_ZERO_ASYM":
            za.append((sh, r))

print("== multiblock check on 8 trailer-site rows (relabel?)")
shown = 0
for sh, r in za:
    if shown >= 8:
        break
    m = open(f"{R8}shard{sh:02d}/vectors/{r['vector']}", 'rb').read()
    if r["mut"] not in ("bit1", "swap2", "bit3"):
        continue
    b, sites, op = unmutate(r, m)
    ds0, bo0, fo0 = struct.unpack_from("<IHH", m, 1)
    if max(sites) < fo0 + 10:
        continue
    blks = walk_blocks(m)
    print(f"{r['input']} {r['selector']} {op} sites={sites} len={len(m)} blocks={[(k, o, e) for o, k, *_ , e in [(x[0], x[1], x[5]) for x in blks]]}")
    shown += 1

print("\n== base-vs-mutant output compare (invertible ops, small sites first)")
cands = []
for sh, r in za:
    if r["mut"] not in ("bit1", "swap2"):
        continue
    m = open(f"{R8}shard{sh:02d}/vectors/{r['vector']}", 'rb').read()
    b, sites, op = unmutate(r, m)
    cands.append((max(sites), len(m), sh, r, b, m, sites, op))
cands.sort()
same = diff = 0
for _, ln, sh, r, b, m, sites, op in cands[:16]:
    alg = ALG[r["selector"]]
    stb, retb, outb = verdict(b, alg, r["raw_len"])
    stm, retm, outm = verdict(m, alg, r["raw_len"])
    rel = "SAME" if outm == outb else ("DIFF" if stm == "ok" else "mut-refused?!")
    if rel == "SAME":
        same += 1
    else:
        diff += 1
    # lane locus of first site (from base parse if COMP single)
    loc = "?"
    if m[0] == 1 and len(m) >= 9:
        ds, bo, fo = struct.unpack_from("<IHH", m, 1)
        s = sites[0]
        if fo > bo and len(m) > fo - 1:
            ib = m[fo - 1] >> 3
            idxs = max(4, (7 * ib + 12) >> 3) if 1 <= ib <= 31 else 0
            if bo <= s < fo - idxs:
                loc = f"payload[{s}]-bo{bo}-fo{fo}-ib{ib}"
            elif fo - idxs <= s < fo:
                loc = f"INDEX[{s}]-ib{ib}"
            elif 9 <= s < bo:
                loc = f"rep-pre[{s}]"
            elif fo <= s < fo + 10:
                loc = f"footer[{s - fo}]"
            else:
                loc = f"past[{s}]"
        else:
            loc = f"bo==fo[{s}]"
    nd = '' if rel != 'DIFF' else f" ndiff={sum(1 for i in range(min(len(outb), len(outm))) if outb[i] != outm[i])}"
    print(f"{r['input']} {r['selector']} {op} sites={sites} len={ln} base={stb}/{retb} mut={stm}/{retm} {rel}{nd} :: {loc}")
print(f"SAME={same} DIFF={diff}")

print("\n== litc-vs-ds: n=33 base litc 33->34, re-sweep byte11")
e33 = encode(b'A' * 33, 0xe00)
m = bytearray(e33); m[18] = 34
stb, retb, outb = verdict(bytes(m), 0xe00, 33)
print(f"litc34 mutant: {stb} ret={retb} out==A*33?{outb == b'A' * 33}")
if stb == "ok":
    acc = []
    for v in range(256):
        m2 = bytearray(m); m2[11] = v
        st, _, _ = verdict(bytes(m2), 0xe00, 33)
        if st == "ok":
            acc.append(v)
    print(f"  byte11 range with litc=34: [{min(acc)},{max(acc)}] n={len(acc)} (ds-rule predicts [29,60])")

print("\n== n=258..262 shapes (0xFF reserved test)")
for n in (258, 259, 260, 261, 262):
    e = encode(b'A' * n, 0xe00)
    p = parse_comp(e)
    print(f"n={n}: {p if isinstance(p, str) else {k: (hex(v) if isinstance(v, int) else v) for k, v in p.items()}}")
    if not isinstance(p, str) and p['bo'] == p['fo']:
        print(f"   repbytes: {list(e[9:p['bo']])}")
