#!/usr/bin/env python3
"""R5 enc absolute bench (black-box port_cli.r5, min-of-N).
Gens best-effort R4-faithful (xorshift/runs/words/mixed/edge). No R4 code read.
Usage: bench_enc.py <size_kb_list> <reps> <seeds> [fam_filter]
Appends to logs/enc_abs.tsv. Each cell: min-of-reps wall ms + MB/s + outlen + tag.
"""
import subprocess, sys, os, time, hashlib

BIN = os.path.join(os.path.dirname(__file__), "bin", "port_cli.r5")
LOG = os.path.join(os.path.dirname(__file__), "logs", "enc_abs.tsv")
LVLS = ["e00", "e01", "e05", "e09"]

def xorshift(n, seed):
    # fast deterministic PRNG (random.Random randbytes, C-speed); R4-faithful enough
    import random
    return random.Random(seed + 0x51ED).randbytes(n)

WORDS = [b"the", b"quick", b"brown", b"fox", b"jumps", b"over", b"lazy", b"dog",
         b"lorem", b"ipsum", b"dolor", b"packet", b"encode", b"decode", b"block"]

def gen_text(n, seed):
    out = bytearray()
    i = seed
    while len(out) < n:
        out += WORDS[i % len(WORDS)] + b" "
        i = (i * 31 + 7) % 1000003
    return bytes(out[:n])

def gen(fam, n, seed):
    if fam == "zeros": return b"\x00" * n
    if fam == "runs":
        # 8A/8B alternating runs (reject-path candidate: rep-chain scan then RAW)
        pat = b"A" * 8 + b"B" * 8
        return (pat * (n // 16 + 1))[:n]
    if fam == "text": return gen_text(n, seed)
    if fam == "rand": return xorshift(n, seed)
    if fam == "mixed":
        h = n // 2
        return gen_text(h, seed) + xorshift(n - h, seed + 1)
    if fam == "edge":
        # full 0..255 cycle (high-entropy, incompressible)
        return bytes((i + seed) % 256 for i in range(n))
    raise ValueError(fam)

def enc_once(data, lvl):
    t0 = time.perf_counter()
    p = subprocess.run([BIN, "enc", lvl], input=data, capture_output=True, timeout=120)
    dt = (time.perf_counter() - t0) * 1000.0
    return dt, p.returncode, p.stdout

def main():
    sizes_kb = [int(x) for x in sys.argv[1].split(",")]
    reps = int(sys.argv[2]) if len(sys.argv) > 2 else 11
    seeds = [int(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else [0]
    famf = sys.argv[4].split(",") if len(sys.argv) > 4 else None
    fams = ["zeros", "runs", "text", "rand", "mixed", "edge"]
    if famf: fams = [f for f in fams if f in famf]
    hdr = "size\tfam\tseed\tlvl\tmin_ms\tmed_ms\tmb_s\toutlen\ttag\tfnv\n"
    new = not os.path.exists(LOG) or os.path.getsize(LOG) == 0
    with open(LOG, "a") as fo:
        if new: fo.write(hdr)
        for skb in sizes_kb:
            n = skb * 1024
            for fam in fams:
                for seed in seeds:
                    data = gen(fam, n, seed)
                    for lvl in LVLS:
                        dts = []
                        rc0 = None; out0 = None
                        ok = True
                        for r in range(reps):
                            try:
                                dt, rc, out = enc_once(data, lvl)
                            except subprocess.TimeoutExpired:
                                ok = False; break
                            dts.append(dt)
                            if r == 0: rc0, out0 = rc, out
                            elif out != out0:
                                ok = False  # nondet (should not happen)
                        dts.sort()
                        mn = dts[0]; md = dts[len(dts)//2]
                        mbs = (n / 1e6) / (mn / 1000.0) if mn > 0 else 0
                        tag = out0[0] if out0 and len(out0) else -1
                        fnv = hashlib.sha256(out0).hexdigest()[:12] if out0 is not None else "none"
                        fo.write(f"{n}\t{fam}\t{seed}\t{lvl}\t{mn:.2f}\t{md:.2f}\t{mbs:.1f}\t{len(out0) if out0 else 0}\t{tag:02x}rc{rc0}\t{fnv}\n")
                        fo.flush()
                        print(f"enc n={n} {fam} s{seed} {lvl} min={mn:.1f}ms med={md:.1f}ms {mbs:.0f}MB/s out={len(out0) if out0 else 0} tag={tag:02x} rc={rc0} nondet={not ok}", flush=True)

if __name__ == "__main__":
    main()
