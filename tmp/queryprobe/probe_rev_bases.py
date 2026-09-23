#!/usr/bin/env python3
"""probe_rev_bases — reconstruct 6 same-shape REV bases, sanity-check oracle-ok, dump lane bytes."""
import sys, json, hashlib, random
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe')
from oq import verdict

R8 = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec/round8/'

def seed_rng(i, s, x):
    h = hashlib.sha256(("%s|%s|%d" % (i, s, x)).encode()).digest()
    return random.Random(int.from_bytes(h[:8], "big"))

rows = []
for sh in range(8):
    for line in open(f"{R8}shard{sh:02d}/findings.jsonl"):
        r = json.loads(line)
        if r.get("bucket") == "REVERSE_ASYM":
            rows.append((sh, r))

for sh, r in rows:
    v = f"{R8}shard{sh:02d}/vectors/{r['vector']}"
    m = bytearray(open(v, 'rb').read())
    n = len(m)
    rng = seed_rng(r["input"], r["selector"], r["mut_idx"])
    op = r["mut"]
    b = bytearray(m)
    if op == "swap2":
        i = rng.randrange(n - 1)
        b[i], b[i + 1] = b[i + 1], b[i]
        site = f"swap@{i}"
    elif op == "byte1":
        j = rng.sample(range(n), 1)[0]
        val = rng.randrange(256)
        site = f"byte1@{j}=0x{m[j]:02x}(seedv=0x{val:02x}) base-UNKNOWN"
    elif op == "bit3":
        sites = sorted(rng.sample(range(n * 8), 3))
        for s in sites:
            b[s // 8] ^= (1 << (s % 8))
        site = f"bit3@{sites}"
    st, ret, out = verdict(bytes(b), 0xe00, r["raw_len"])
    print(f"\n{r['input']} {op} m{r['mut_idx']} raw={r['raw_len']} len={n} {site} base->oracle={st} ret={ret}")
    if op != "byte1":
        # dump L0 + lane heads/tails (layout known per len)
        if n == 51:
            print(f"  L0[11:21]={b[11:21].hex()} L1={b[21:23].hex()} L2={b[23:25].hex()} "
                  f"L3={b[25:27].hex()} L4={b[27:29].hex()} L5={b[29:31].hex()} "
                  f"L6={b[31:33].hex()} L7={b[33:35].hex()} idx={b[35:40].hex()}")
            print(f"  MUTS L0[11:21]={m[11:21].hex()} L1={m[21:23].hex()} L2={m[23:25].hex()} "
                  f"L3={m[25:27].hex()} L4={m[27:29].hex()} L5={m[29:31].hex()} "
                  f"L6={m[31:33].hex()} L7={m[33:35].hex()}")
        else:
            print(f"  base={bytes(b).hex()}")
            print(f"  mut ={bytes(m).hex()}")
