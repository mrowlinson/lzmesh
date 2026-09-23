#!/usr/bin/env python3
"""probe_s33d — hunt dist0+noHuff+fo>bo base, ib=1 byte0 roles, n=520 ext-ALIGN (oracle-only)."""
import sys, json, hashlib, random, struct
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe')
from oq import verdict, encode, parse_comp

R8 = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec/round8/'
ALG = {'0xe00': 0xe00, '0xe01': 0xe01, '0xe05': 0xe05, '0xe09': 0xe09}

print("== scan self-encodes for fo>bo + dc==0 + m1 in {0,1}")
cands = []
tests = []
for n in (33, 64, 100, 255, 300, 1000):
    tests.append((f"zeros{n}", bytes(n)))
    tests.append((f"sparse{n}", bytes((i * 37 + 11) % 251 == 0 and (i % 7 + 1) or 0 for i in range(n))))
    tests.append((f"text{n}", bytes(65 + (i * 13 + i // 7) % 26 for i in range(n))))
for nm, data in tests:
    for alg in (0xe00, 0xe01, 0xe05, 0xe09):
        e = encode(data, alg)
        if not e or e[0] != 1:
            continue
        p = parse_comp(e)
        if isinstance(p, str):
            continue
        if p['fo'] > p['bo'] and p['dc'] == 0 and p['m1'] in (0, 1):
            print(f"  CAND {nm} alg={alg:#x} len={len(e)} ds={p['ds']} bo={p['bo']} fo={p['fo']} "
                  f"modes={p['modes']:#x} m={p['m1']}{p['m2']}{p['m3']}{p['m4']} tc={p['tc']} lc={p['lc']} litc={p['litc']}")
            cands.append((nm, alg, e, p, len(data)))

def seed_rng(i, s, x):
    h = hashlib.sha256(("%s|%s|%d" % (i, s, x)).encode()).digest()
    return random.Random(int.from_bytes(h[:8], "big"))

print("\n== ib=1 byte0 roles {02,7F,80}")
for want in (('s02-n4095-period', '0xe01'), ('s03-n257-period', '0xe09')):
    for sh in range(8):
        for line in open(f"{R8}shard{sh:02d}/findings.jsonl"):
            r = json.loads(line)
            if r.get("bucket") == "DEC_ZERO_ASYM" and (r["input"], r["selector"]) == want and r["mut"] == "swap2":
                m = open(f"{R8}shard{sh:02d}/vectors/{r['vector']}", 'rb').read()
                rng = seed_rng(r["input"], r["selector"], r["mut_idx"])
                i = rng.randrange(len(m) - 1)
                b = bytearray(m); b[i], b[i + 1] = b[i + 1], b[i]; b = bytes(b)
                alg = ALG[r["selector"]]
                ds, bo, fo = struct.unpack_from("<IHH", b, 1)
                _, _, outb = verdict(b, alg, r["raw_len"])
                ip = fo - 4
                print(f"  {want}:")
                for v in (0x02, 0x7F, 0x80):
                    m2 = bytearray(b); m2[ip] = v
                    st, ret, out = verdict(bytes(m2), alg, r["raw_len"])
                    rel = '' if st == 'refused' else (' SAME' if out == outb else ' DIFF')
                    print(f"    idx[{ip}]=0x{v:02x}: {st}/{ret}{rel}")
                break

print("\n== n=520 ext-ALIGN discriminator (lo-range [04,FF] vs [04,1C])")
e = encode(b'A' * 520, 0xe00)
ds, bo, fo = struct.unpack_from("<IHH", e, 1)
print(f"  ds={ds} bo={bo} fo={fo} rep={list(e[9:bo])}")
acc = []
for v in range(256):
    m = bytearray(e); m[12] = v
    st, _, _ = verdict(bytes(m), 0xe00, 520)
    if st == "ok":
        acc.append(v)
print(f"  byte12 n={len(acc)} [{min(acc)},{max(acc)}]" if acc else "  NONE?!")
