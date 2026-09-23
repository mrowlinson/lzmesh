#!/usr/bin/env python3
"""divsearch2.py — R2 rep1+ hunter. Tries alt-D chunk geometries, reports E01!=E05.
Writes SEARCH2.txt. Own code, no prior reads.
"""
import os
import random
import subprocess
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/lvldiv")
from divrun2 import fnv_hex, rnd_full, copy_from, HARNESS, ROOT
import divparse2

TMP = os.path.join(ROOT, "search2")
os.makedirs(TMP, exist_ok=True)

def enc_bytes(data, level_hex):
    ip = os.path.join(TMP, "s.in")
    ep = os.path.join(TMP, f"s.{level_hex}.enc")
    dp = os.path.join(TMP, f"s.{level_hex}.dec")
    open(ip, 'wb').write(data)
    p = subprocess.run([HARNESS, "enc", level_hex, ip, ep, dp], capture_output=True, text=True)
    if p.returncode != 0:
        return None, None, p.stderr
    parts = dict(kv.split('=') for kv in p.stdout.strip().split())
    e = int(parts['enc'])
    enc = open(ep, 'rb').read() if e > 0 else b''
    return enc, parts, None

def trial(base_n, chunk_n, nchunks, dpair, seed):
    total = base_n + chunk_n * nchunks
    buf = bytearray(total)
    buf[0:base_n] = rnd_full(base_n, seed)
    pos = base_n
    for i in range(nchunks):
        d = dpair[i % len(dpair)]
        assert d <= pos, f"d{d}>pos{pos}"
        copy_from(buf, pos, d, chunk_n)
        pos += chunk_n
    data = bytes(buf)
    e01, _, _ = enc_bytes(data, "e01")
    e05, _, _ = enc_bytes(data, "e05")
    if e01 is None or e05 is None:
        return None
    same = (e01 == e05)
    # quick parse for tc/dc if CMP single block
    info = ""
    try:
        t1, _ = divparse2.parse_stream(os.path.join(TMP, "s.e01.enc"))
        t5, _ = divparse2.parse_stream(os.path.join(TMP, "s.e05.enc"))
        # extract first CMP counts line
        for line in t1.splitlines():
            if 'counts tc=' in line:
                info += f" E01[{line.strip()}]"
                break
        for line in t5.splitlines():
            if 'counts tc=' in line:
                info += f" E05[{line.strip()}]"
                break
    except Exception as ex:
        info = f" parse-err {ex}"
    return (same, len(e01), len(e05), fnv_hex(e01)[:8], fnv_hex(e05)[:8], info, data)

def main():
    out = []
    out.append("# base chunk nchunks dpair seed | same E01len E05len fnv8 + counts")
    # grid: base 128/256, chunk 16/32/64, nchunks 6-12, dpairs (16,32),(32,64),(64,128),(16,64),(32,128), seeds 1..3
    dpairs = [(16, 32), (32, 64), (64, 128), (16, 64), (32, 128), (48, 96)]
    hits = []
    n = 0
    for base in (128, 256):
        for chunk in (16, 32, 64):
            for nch in (8, 12):
                for dp in dpairs:
                    for seed in (1, 2, 3):
                        # skip if d > base (first pos=base, need d<=base)
                        if max(dp) > base:
                            continue
                        n += 1
                        try:
                            r = trial(base, chunk, nch, dp, seed)
                        except AssertionError:
                            continue
                        if r is None:
                            continue
                        same, l1, l5, f1, f5, info, _ = r
                        flag = "SAME" if same else "DIFF"
                        out.append(f"{base} {chunk} {nch} {dp} s{seed} {flag} {l1} {f1} {l5} {f5}{info}")
                        if not same:
                            hits.append((base, chunk, nch, dp, seed, l1, l5, f1, f5, info))
                            # save hitting input
                            open(os.path.join(TMP, f"HIT-b{base}-c{chunk}-n{nch}-d{dp[0]}x{dp[1]}-s{seed}.bin"), 'wb').write(r[6])
    out.append(f"# trials {n} hits {len(hits)}")
    for h in hits[:20]:
        out.append(f"HIT {h}")
    open(os.path.join(ROOT, "SEARCH2.txt"), 'w').write("\n".join(out) + "\n")
    print(f"trials {n} hits {len(hits)}")
    for h in hits[:10]:
        print("HIT", h)

if __name__ == '__main__':
    main()
