#!/usr/bin/env python3
"""bench_pair.py R4 — interleaved paired A/B: r9/r4 back-to-back per rep.
Kills rig-drift bias that invalidated sequential batches. Reports per-pair
ratio r4ns/r9ns (median + p25/p75) and FNV of both outputs (identical-byteiston).
TSV: size fam seed level blobB9 blobB4 fnv9 fnv4 prat_med prat_p25 prat_p75 r9min_ms r4min_ms reps
"""
import argparse, os, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bench_ab import gen_input

def fnv(d):
    h = 0xcbf29ce484222325
    for b in d: h = ((h ^ b) * 0x100000001b3) & 0xFFFFFFFFFFFFFFFF
    return h

def run_cli(cli, args, data, env=None):
    e = dict(os.environ); e.pop("DECODE_SIZE", None)
    if env: e.update(env)
    t0 = time.perf_counter_ns()
    p = subprocess.run([cli] + args, input=data, capture_output=True, env=e)
    return p.returncode, p.stdout, time.perf_counter_ns() - t0

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--a", required=True); ap.add_argument("--b", required=True)
    ap.add_argument("--sizes", default="262144,1048576,4194304")
    ap.add_argument("--fams", default="text,random,zeros,runs,mixed,edge")
    ap.add_argument("--seeds", default="0,38,76")
    ap.add_argument("--levels", default="e00,e01,e05,e09")
    ap.add_argument("--op", default="enc")
    ap.add_argument("--reps", type=int, default=15)
    ap.add_argument("--out", required=True)
    x = ap.parse_args()
    new = not os.path.exists(x.out)
    f = open(x.out, "a", buffering=1)
    if new: f.write("size\tfam\tseed\tlevel\tblobB9\tblobB4\tfnv9\tfnv4\tprat_med\tprat_p25\tprat_p75\tr9min_ms\tr4min_ms\treps\n")
    n = 0
    for size in [int(s) for s in x.sizes.split(",")]:
        for fam in x.fams.split(","):
            for seed in [int(s) for s in x.seeds.split(",")]:
                data = gen_input(size, fam, seed)
                for level in x.levels.split(","):
                    if x.op == "enc":
                        pa, pb = data, data
                        aa, ab = ["enc", level], ["enc", level]
                        ea = eb = None
                    else:
                        rca, ba, _ = run_cli(x.a, ["enc", level], data)
                        rcb, bb, _ = run_cli(x.b, ["enc", level], data)
                        if rca != 0 or rcb != 0:
                            f.write(f"{size}\t{fam}\t{seed}\t{level}\t0\t0\t0\t0\t0\t0\t0\t0\t0\trc{rca}/{rcb}\n"); n += 1; continue
                        pa, pb = ba, bb
                        aa = ab = ["dec", level]
                        ea = {"DECODE_SIZE": str(len(data)+1024)}; eb = dict(ea)
                    # warmup both
                    run_cli(x.a, aa, pa, ea); run_cli(x.b, ab, pb, eb)
                    ratios = []; t9 = []; t4 = []; o9 = o4 = None
                    for i in range(x.reps):
                        if i % 2 == 0:
                            r9, o9, d9 = run_cli(x.a, aa, pa, ea)
                            r4, o4, d4 = run_cli(x.b, ab, pb, eb)
                        else:
                            r4, o4, d4 = run_cli(x.b, ab, pb, eb)
                            r9, o9, d9 = run_cli(x.a, aa, pa, ea)
                        if r9 != 0 or r4 != 0: continue
                        ratios.append(d4 / d9); t9.append(d9); t4.append(d4)
                    ratios.sort()
                    m = len(ratios)
                    if m == 0:
                        f.write(f"{size}\t{fam}\t{seed}\t{level}\t0\t0\t0\t0\t0\t0\t0\t0\t0\tALLRC\n"); n += 1; continue
                    f.write(f"{size}\t{fam}\t{seed}\t{level}\t{len(o9)}\t{len(o4)}\t{fnv(o9):016x}\t{fnv(o4):016x}\t"
                            f"{ratios[m//2]:.3f}\t{ratios[m//4]:.3f}\t{ratios[3*m//4]:.3f}\t"
                            f"{min(t9)/1e6:.2f}\t{min(t4)/1e6:.2f}\t{m}\n")
                    n += 1
    f.close(); print(f"wrote {n} rows -> {x.out}")

if __name__ == "__main__":
    main()
