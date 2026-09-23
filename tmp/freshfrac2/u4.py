#!/usr/bin/env python3
"""u4.py — U4: fresh-match token+dist bytes d=9..40 (L=8, E05).
U1-micro layout. Records token byte, dist symbol, lane suffix, decoded dist."""
import subprocess, sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/freshfrac2")
from ff2full import replay_full, full_substreams
from ff2parse import walk
D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/freshfrac2"
ENC = f"{D}/ff2enc"
LOG = open(f"{D}/u4_raw.log", "w")

def build(d, L=8):
    P = bytes(0xA0 + i for i in range(L))
    return P + bytes([0xCC]) * (d - L) + P + bytes([0xDD]) * 200

print("d tok dsym sb low3 suffix dist verdict", flush=True)
for d in range(9, 41):
    dt = build(d)
    open(f"{D}/u4b.bin", "wb").write(dt)
    subprocess.run([ENC, "enc", "0xE05", f"{D}/u4b.bin", f"{D}/u4b.enc"],
                   capture_output=True)
    e = open(f"{D}/u4b.enc", "rb").read()
    out, info = replay_full(e)
    assert out == dt, d
    # find tail token + raw dist symbol
    blocks, _ = walk(e)
    b = [x for x in blocks if x.get("tag") == 1][0]
    fs = full_substreams(e, b)
    syms = list(fs["lit"] and fs["dist"] if isinstance(fs["dist"], bytes) else [])
    # fs['dist'] may be bytes (RAW) — get symbol for our match
    import ff2parse
    sp = ff2parse.split_byteregion(e, b)
    # locate: dists list + which index is tail match (dist==d)
    dists = fs["dists"]
    symlist = list(fs["dist"]) if isinstance(fs["dist"], bytes) else ["H"]
    try:
        di = dists.index(d)
        sym = symlist[di] if symlist != ["H"] else "H"
        sb = (sym >> 3) & 0x1F if sym != "H" else -1
        lo = sym & 7 if sym != "H" else -1
        suf = (d + 7 - (8 << sb) - lo + 7) // 8 if sym != "H" else -1
        # suffix back-computed; verify by re-resolve
        from ff2parse import dist_from_parts
        ok = dist_from_parts(sym, suf) == d if sym != "H" else False
    except ValueError:
        sym, sb, lo, suf, ok = "-", -1, -1, -1, False
    # tail token
    tokb = "?"
    v = "LITERAL"
    for x in info:
        if x[0] == "raw": continue
        for t in x[1]:
            if "ti" not in t: continue
            if t["out_m0"] <= d and t["out_m0"] + t["match_len"] >= d + 8 and t["dist"] == d:
                v = "MATCH"; tokb = t["tok"]
    line = f"{d} {tokb} {sym if sym=='H' or sym=='-' else f'{sym:02x}'} {sb} {lo} {suf} {d if ok else 'ERR'} {v}"
    print(line, flush=True); LOG.write(line + "\n")
LOG.close()
