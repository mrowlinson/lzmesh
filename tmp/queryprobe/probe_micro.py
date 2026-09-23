#!/usr/bin/env python3
"""probe_micro — ib=1 skip-vs-symmetric + n=513 byte13 sweep (oracle-only, last probes)."""
import sys, json, hashlib, random, struct
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe')
from oq import verdict, encode

R8 = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec/round8/'
ALG = {'0xe00': 0xe00, '0xe01': 0xe01, '0xe05': 0xe05, '0xe09': 0xe09}

def seed_rng(i, s, x):
    h = hashlib.sha256(("%s|%s|%d" % (i, s, x)).encode()).digest()
    return random.Random(int.from_bytes(h[:8], "big"))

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
                ib = b[fo - 1] >> 3
                idxs = max(4, (7 * ib + 12) >> 3)
                modes, tc, lc, litc, dc = struct.unpack_from("<HHHHH", b, fo)
                print(f"\n{want} swap@{i} ds={ds} bo={bo} fo={fo} ib={ib} idxs={idxs} "
                      f"modes={modes:#x} tc={tc} lc={lc} litc={litc} dc={dc}")
                print(f"  idx bytes base: {b[fo - idxs:fo].hex()}")
                _, _, outb = verdict(b, alg, r["raw_len"])
                for pos in range(fo - idxs, fo):
                    for v in (0x00, 0xFF, b[pos] ^ 0x01):
                        if v == b[pos]:
                            continue
                        m2 = bytearray(b); m2[pos] = v
                        st, ret, out = verdict(bytes(m2), alg, r["raw_len"])
                        rel = '' if st == 'refused' else (' SAME' if out == outb else ' DIFF')
                        print(f"  idx[{pos}]=0x{v:02x} (was 0x{b[pos]:02x}): {st}/{ret}{rel}")
                break

print("\n== n=513 byte13 sweep (ext-len-hi)")
e = encode(b'A' * 513, 0xe00)
stb, retb, outb = verdict(e, 0xe00, 513)
acc = []
for v in range(256):
    m = bytearray(e); m[13] = v
    st, ret, out = verdict(bytes(m), 0xe00, 513)
    if st == "ok":
        acc.append((v, ret, out == outb))
print(f"  base13=0x01 n={len(acc)}")
for v, ret, s in acc[:20]:
    print(f"    0x{v:02x}: ret={ret} {'SAME' if s else 'DIFF'}")
