#!/usr/bin/env python3
# u34 index-only lane scan over ALL Q11 COMP goldens (S3.3 allowed).
# Q: any lane with L in {7,9,10} (B-TAB-listed under lane-bytes lastL)?
import re, struct

Q11 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/q11/Q11-ANSWERS.md"
txt = open(Q11).read()
pats = re.finditer(r"### (\w+) tag=(\d+) out=(\d+) n=(\d+) u=(\d+)\n"
                   r"(?:modes=(0x[0-9a-f]+) m=(\d+) tc=(\d+) lc=(\d+) "
                   r"litc=(\d+) dc=(\d+) bo=(\d+) fo=(\d+) ib=(\d+) "
                   r"ds=(\d+) body=(\d+)B\n)?FULL: ([0-9a-f]+)", txt)
for m in pats:
    name, tag = m.group(1), int(m.group(2))
    full = bytes.fromhex(m.group(17))
    if tag != 1:
        print(f"{name}: RAW skip")
        continue
    ds, bo, fo = struct.unpack_from("<IHH", full, 1)
    region = full[bo:fo]
    ib = region[-1] >> 3
    size = max(4, (7 * ib + 12) >> 3)
    idx = region[len(region) - size:]
    raw = int.from_bytes(idx, "little")
    lanes = [(raw >> (f * ib)) & ((1 << ib) - 1) for f in range(7)]
    lanes.append(len(region) - size - sum(lanes))
    assert ((raw >> (size * 8 - 5)) & 31) == ib, name
    flag = [L for L in lanes if L in (7, 9, 10)]
    print(f"{name}: n={m.group(4)} tc={m.group(8)} dc={m.group(11)} "
          f"ib={ib} lanes={lanes} LISTED={flag if flag else '-'}")
