#!/usr/bin/env python3
"""ENC-BATT-R3: minimal oCOMP/pRAW repro per selector + byte-level diff."""
import json, glob, os, re, sys, subprocess

PR = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo"
sys.path.insert(0, os.path.join(PR, "tests/battery"))
from battery import corpus_for_seed  # noqa: E402
R2 = os.path.join(PR, "results/encbatt-r2")
OUT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt"

def enc(cli, sel, data):
    p = subprocess.run([os.path.join(PR, cli), "enc", format(sel, "x")],
                       input=data, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE, timeout=180)
    return p.returncode, p.stdout

def first_diff(a, b):
    for i in range(min(len(a), len(b))):
        if a[i] != b[i]:
            return i
    return min(len(a), len(b)) if len(a) != len(b) else -1

def parse_comp(h):
    if len(h) < 9 or h[0] != 1:
        return "not-COMP"
    ds = int.from_bytes(h[1:5], "little"); bo = int.from_bytes(h[5:7], "little")
    fo = int.from_bytes(h[7:9], "little")
    s = f"tag=01 ds={ds} bo={bo} fo={fo} blklen={fo+10}"
    if len(h) >= fo + 10:
        f = h[fo:fo+10]
        modes = int.from_bytes(f[0:2], "little")
        tc, lc, litc, dc = (int.from_bytes(f[2*i:2*i+2], "little") for i in range(1, 5))
        s += f" modes=0x{modes:04x} tc={tc} lc={lc} litc={litc} dc={dc}"
    return s

def parse_raw(h):
    if len(h) < 5 or h[0] != 0:
        return "not-RAW"
    ds = int.from_bytes(h[1:5], "little")
    return f"tag=00 ds={ds} total={len(h)}"

def main():
    diffs = []
    for f in sorted(glob.glob(os.path.join(R2, "shard*", "findings.jsonl"))):
        for line in open(f):
            d = json.loads(line)
            if d.get("bucket") == "ENC_DIFF":
                diffs.append(d)
    cache = {}
    for selname in ("0xe00", "0xe01", "0xe05", "0xe09"):
        sel = int(selname, 16)
        cands = sorted([d for d in diffs if d["selector"] == selname],
                       key=lambda d: (d["size"], d["input"]))
        found = None
        tried = 0
        for d in cands:
            if tried >= 4000:
                break
            m = re.match(r"s(\d+)-n(\d+)-(\w+)", d["input"])
            seed = int(m.group(1))
            if seed not in cache:
                cache[seed] = {i: b for i, b in corpus_for_seed(seed, "full")}
            data = cache[seed][d["input"]]
            tried += 1
            rc1, o = enc("oracle_probe", sel, data)
            rc2, p = enc("port_cli", sel, data)
            if rc1 != 0 or rc2 != 0 or o == p:
                continue
            if o[:1] == b"\x01" and p[:1] == b"\x00":
                found = (d, data, o, p)
                break
        if not found:
            print(f"{selname}: NO oCOMP/pRAW in first {tried} candidates")
            continue
        d, data, o, p = found
        fn = os.path.join(OUT, f"r3-min-{selname[2:]}.bin")
        open(fn, "wb").write(data)
        print(f"=== {selname} MIN oCOMP/pRAW: {d['input']} size={d['size']} "
              f"o_len={len(o)} p_len={len(p)} (tried={tried}) file={fn}")
        print(f"  input-hex: {data.hex()}")
        print(f"  oracle: {parse_comp(o)}")
        print(f"  port:   {parse_raw(p)}")
        print(f"  first-diff byte: {first_diff(o, p)}")
        print(f"  oracle-bytes: {o.hex()}")
        print(f"  port-bytes:   {p.hex()}")

if __name__ == "__main__":
    main()
