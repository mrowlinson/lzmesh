#!/usr/bin/env python3
"""p20-memo1 oracle-side output census (bytes only, NO timing).
Mirrors census.py beds on Apple oracle via local oracle_probe.
Answers QUESTION-p20ratio-1 (boundary-n + splice tags, oracle e09)
+ resolves G2-196k anomaly (port 60872/59492 vs memo-claimed 59667).
"""
import os, random, struct, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OPROBE = os.path.join(HERE, "oracle_probe")
CLI = os.path.join(HERE, "../../port/port_cli")
CORPUS = os.path.join(HERE, "../../port/bench/corpus/text-256k.bin")

def walk(buf):
    tags = []
    pos = 0
    n = len(buf)
    while True:
        if pos >= n:
            return tags, False
        t = buf[pos]
        if t == 0xFF:
            return tags, (pos + 1 == n)
        if t == 0x00:
            ds = struct.unpack("<I", buf[pos+1:pos+5])[0]
            tags.append("R"); pos += 5 + ds
        elif t == 0x01:
            ds, bo, fo = struct.unpack("<IHH", buf[pos+1:pos+9])
            tags.append("C"); pos += fo + 10
        else:
            return tags, False

def oenc(data, sel="e09"):
    p = subprocess.run([OPROBE, "enc", sel], input=data,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if p.returncode != 0:
        raise RuntimeError(f"oracle enc rc={p.returncode} n={len(data)}: {p.stderr[:200]}")
    return p.stdout

def penc(data, sel="e09"):
    p = subprocess.run([CLI, "enc", sel], input=data,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    assert p.returncode == 0
    return p.stdout

def show(name, data, sel="e09"):
    o = oenc(data, sel)
    t, ok = walk(o)
    po = penc(data, sel)
    same = (o == po)
    print(f"{name} oracle/{sel} n={len(data)} out={len(o)} tags={''.join(t)} ok={ok} port_ident={same}" + ("" if same else f" PORT={len(po)}"), flush=True)
    return o, t, same

def main():
    text = open(CORPUS, "rb").read()
    rng = random.Random(12345)
    randblk = bytes(rng.randrange(256) for _ in range(262144))
    zeros = bytes(262144)
    period64 = (bytes(range(64)) * 4096)[:262144]

    print("== Q1a: oracle 4-class shape e09 ==", flush=True)
    for nm, d in [("text", text), ("zeros", zeros), ("rand", randblk), ("period64", period64)]:
        show(f"shape-{nm}", d)

    print("== Q1a: oracle boundary-n (smallest n multi-block) e09 ==", flush=True)
    def onblocks(d):
        return len(walk(oenc(d))[0])
    for nm, full in [("text", text), ("zeros", zeros), ("rand", randblk), ("period64", period64)]:
        if onblocks(full[:1]) > 1:
            print(f"bound-{nm}: multi already at n=1", flush=True); continue
        if onblocks(full) == 1:
            print(f"bound-{nm}: single at 262144", flush=True); continue
        lo, hi = 1, 262144
        while lo + 1 < hi:
            mid = (lo + hi) // 2
            if onblocks(full[:mid]) > 1: hi = mid
            else: lo = mid
        o, t, same = show(f"bound-{nm}-at{hi}", full[:hi])
        print(f"bound-{nm}: first multi n={hi} port_ident_at_cut={same}", flush=True)

    print("== Q1b: oracle splice 64k-rand window e09 ==", flush=True)
    for off in [0, 98304, 196608]:
        sp = text[:off] + randblk[off:off+65536] + text[off+65536:]
        show(f"splice-{off}", sp)

    print("== G2-196k anomaly: oracle vs port around n=196000..200704 ==", flush=True)
    for nn in [196000, 197000, 198000, 199000, 200000, 200704]:
        show(f"prefix-{nn}", text[:nn])
    # scan for any n with oracle out == 59667 (memo claim)
    print("== scan n for oracle-out==59667 ==", flush=True)
    hits = []
    nn = 195000
    while nn <= 202000:
        o = oenc(text[:nn])
        if len(o) == 59667:
            t, ok = walk(o)
            hits.append((nn, "".join(t)))
        nn += 500
    print(f"coarse hits: {hits if hits else 'NONE in 195000..202000 step 500'}", flush=True)

if __name__ == "__main__":
    sys.exit(main())
