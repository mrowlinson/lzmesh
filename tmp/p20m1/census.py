#!/usr/bin/env python3
"""p20-memo1 timing-free output-shape census (port side only).
-arg-free; writes TSV + stdout summary. No timing, load-robust.
Framing from own port/src/lzmesh_dec.c lzmesh_decoded_size:
  0x00 RAW:  1 + u32le ds, blklen = 5 + ds
  0x01 COMP: 1 + u32le ds + u16le bo + u16le fo, blklen = fo + 10
  0xFF END:  must be exact last byte.
"""
import os, random, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CLI = os.path.join(HERE, "../../port/port_cli")
CORPUS = os.path.join(HERE, "../../port/bench/corpus/text-256k.bin")
OUT = os.path.join(HERE, "census.tsv")

def walk(buf):
    tags = []
    pos = 0
    n = len(buf)
    while True:
        if pos >= n:
            return tags, False, "trunc"
        t = buf[pos]
        if t == 0xFF:
            return tags, (pos + 1 == n), ("ok" if pos + 1 == n else "trailing")
        if t == 0x00:
            if n - pos < 5:
                return tags, False, "raw-trunc"
            ds = int.from_bytes(buf[pos+1:pos+5], "little")
            if ds == 0:
                return tags, False, "raw-ds0"
            tags.append(("R", ds, 5 + ds))
            pos += 5 + ds
        elif t == 0x01:
            if n - pos < 9:
                return tags, False, "comp-trunc"
            ds = int.from_bytes(buf[pos+1:pos+5], "little")
            bo = int.from_bytes(buf[pos+5:pos+7], "little")
            fo = int.from_bytes(buf[pos+7:pos+9], "little")
            if ds == 0 or bo < 9 or bo > fo or fo >= ds:
                return tags, False, "comp-gate"
            tags.append(("C", ds, fo + 10))
            pos += fo + 10
        else:
            return tags, False, f"badtag-{t:02x}"

def enc(data, sel):
    p = subprocess.run([CLI, "enc", sel], input=data,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if p.returncode != 0:
        raise RuntimeError(f"enc {sel} rc={p.returncode} n={len(data)}")
    return p.stdout

def dec(data, want):
    p = subprocess.run([CLI, "dec", "e09"], input=data,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    assert p.returncode == 0 and p.stdout == want, "roundtrip FAIL"

def row(fh, name, sel, data, rt=True):
    out = enc(data, sel)
    tags, ok, why = walk(out)
    assert ok, f"{name}/{sel}: walk {why}"
    if rt:
        dec(out, data)
    tstr = "".join(t for t, _, _ in tags)
    ds = sum(d for _, d, _ in tags)
    assert ds == len(data), f"{name}/{sel}: ds {ds} != n {len(data)}"
    fh.write(f"{name}\t{sel}\t{len(data)}\t{len(out)}\t{len(tags)}\t{tstr}\t{why}\n")
    fh.flush()
    print(f"{name} {sel} n={len(data)} out={len(out)} blocks={len(tags)} tags={tstr}", flush=True)
    return out, tags

def main():
    text = open(CORPUS, "rb").read()
    assert len(text) == 262144, len(text)
    rng = random.Random(12345)
    randblk = bytes(rng.randrange(256) for _ in range(262144))
    zeros = bytes(262144)
    period64 = (bytes(range(64)) * 4096)[:262144]
    fh = open(OUT, "w")
    fh.write("input\tsel\tn\tout\tblocks\ttags\twalk\n")

    # Bed 1: content-shape x e09 + e05
    for nm, d in [("text", text), ("zeros", zeros), ("rand-r12345", randblk), ("period64-range", period64)]:
        for sel in ["e09", "e05"]:
            row(fh, f"shape-{nm}", sel, d)

    # Bed 2: entropy ramp (pos i takes rand iff (i*pct)%100 < pct), e09
    for pct in [0, 5, 10, 25, 50, 75, 90, 100]:
        mix = bytes(randblk[i] if (i * pct) % 100 < pct else text[i] for i in range(262144))
        row(fh, f"ramp-{pct}", "e09", mix)

    # Bed 3: splice 64k rand window into text at 3 offsets, e09
    for off in [0, 98304, 196608]:
        sp = text[:off] + randblk[off:off+65536] + text[off+65536:]
        row(fh, f"splice-{off}", "e09", sp)

    # Bed 4: boundary-n bisect per class (smallest n with >1 block), e09
    def nblocks(d, sel="e09"):
        return len(walk(enc(d, sel))[0])
    for nm, full in [("text", text), ("zeros", zeros), ("rand", randblk), ("period64", period64)]:
        lo, hi = 1, 262144
        if nblocks(full[:1]) > 1:
            print(f"bound-{nm}: n=1 already multi", flush=True)
            fh.write(f"bound-{nm}\te09\t1\t-\t-\t-\tmulti-at-1\n")
            continue
        if nblocks(full) == 1:
            print(f"bound-{nm}: still single at 262144", flush=True)
            fh.write(f"bound-{nm}\te09\t262144\t-\t1\t-\tsingle-at-max\n")
            continue
        while lo + 1 < hi:
            mid = (lo + hi) // 2
            if nblocks(full[:mid]) > 1:
                hi = mid
            else:
                lo = mid
        o, t = row(fh, f"bound-{nm}-at{hi}", "e09", full[:hi])
        print(f"bound-{nm}: first multi at n={hi}", flush=True)
        fh.write(f"bound-{nm}\te09\t{hi}\t-\t-\t-\tfirst-multi\n")

    # Bed 5: period-p sweep outputs, e09 (period body = range(p) tiled)
    for p in [8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096]:
        body = (bytes(i & 0xFF for i in range(p)) * ((262144 // p) + 1))[:262144]
        row(fh, f"period-p{p}", "e09", body)

    # Bed 6: tiny-input outputs x 4 selectors (zeros; timing owed to ratio lane)
    for nn in [0, 1, 22, 1000]:
        for sel in ["e00", "e01", "e05", "e09"]:
            row(fh, f"tiny-n{nn}", sel, zeros[:nn], rt=(nn > 0))

    # Bed 7: G2 port arm — e09 text prefixes
    for nn in [4096, 16384, 65536, 131072, 200704, 262144]:
        row(fh, f"prefix-{nn}", "e09", text[:nn])
    fh.close()
    print("WROTE " + OUT, flush=True)

if __name__ == "__main__":
    sys.exit(main())
