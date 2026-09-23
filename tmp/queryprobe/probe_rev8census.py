#!/usr/bin/env python3
"""probe_rev8census — parse all 8 REV mutants, locate mutation in lane layout."""
import sys, json, hashlib, random
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe')
from oq import verdict, parse_comp

R8 = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec/round8/'
QP = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/'


def seed_rng(i, s, x):
    h = hashlib.sha256(("%s|%s|%d" % (i, s, x)).encode()).digest()
    return random.Random(int.from_bytes(h[:8], "big"))


rows = []
for sh in range(8):
    for line in open(f"{R8}shard{sh:02d}/findings.jsonl"):
        r = json.loads(line)
        if r.get("bucket") == "REVERSE_ASYM":
            rows.append((sh, r))
print(f"REV rows: {len(rows)}")
for sh, r in rows:
    v = f"{R8}shard{sh:02d}/vectors/{r['vector']}"
    m = open(v, 'rb').read()
    n = len(m)
    rng = seed_rng(r["input"], r["selector"], r["mut_idx"])
    op = r["mut"]
    if op == "swap2":
        sites = [rng.randrange(n - 1)]
    elif op == "byte1":
        sites = rng.sample(range(n), 1)
        val = rng.randrange(256)
    elif op == "bit3":
        sites = sorted(rng.sample(range(n * 8), 3))
    p = parse_comp(m)
    st, ret, _ = verdict(m, 0xe00, r["raw_len"])
    print(f"\n{r['input']} {op} m{r['mut_idx']} raw={r['raw_len']} len={n} oracle={st}")
    print(f"  parse: {p}")
    if isinstance(p, dict) and p.get("bo") != p.get("fo"):
        bo, fo = p["bo"], p["fo"]
        ib = p.get("ib")
        idxs = p.get("idx_size")
        # lane layout from mutant index bytes
        try:
            import struct
            idx = m[fo - idxs:fo]
            u = int.from_bytes((idx + b'\0\0\0')[:4], 'little')
            fs = [(u >> (ib * k)) & ((1 << ib) - 1) for k in range(7)]
            pay = fo - idxs - bo
            l7 = pay - sum(fs)
            print(f"  lanes: ib={ib} idxs={idxs} fields={fs} L7={l7} payload=[{bo},{fo - idxs})")
            cur = bo
            bounds = []
            for k, f in enumerate(fs + [l7]):
                bounds.append((f"L{k}", cur, cur + f))
                cur += f
            print(f"  bounds: {bounds}")
        except Exception as e:
            print("  lanefail", e)
    if op == "swap2":
        i = sites[0]
        print(f"  swap@{i}: mutant[{i},{i + 1}]={m[i]:02x}{m[i + 1]:02x} (base was {m[i + 1]:02x}{m[i]:02x})")
    elif op == "byte1":
        print(f"  byte1@{sites[0]}: mutant=0x{m[sites[0]]:02x} (seed-val 0x{val:02x})")
    elif op == "bit3":
        print(f"  bit3 sites {sites} -> bytes {sorted(set(s // 8 for s in sites))}")
