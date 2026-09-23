#!/usr/bin/env python3
"""R5 dec absolute bench (black-box port_cli.r5, min-of-N).
Own-bytes: re-encode via bench_enc gens, then time decode. Plus L0mb + overlong attempt.
Usage: bench_dec.py <size_kb_list> <reps> <seeds> [fam_filter]
Appends to logs/dec_abs.tsv.
"""
import subprocess, sys, os, time, hashlib, random
sys.path.insert(0, os.path.dirname(__file__))
from bench_enc import gen, LVLS

BIN = os.path.join(os.path.dirname(__file__), "bin", "port_cli.r5")
LOG = os.path.join(os.path.dirname(__file__), "logs", "dec_abs.tsv")

def run_cli(args, data, timeout=120):
    t0 = time.perf_counter()
    p = subprocess.run([BIN] + args, input=data, capture_output=True, timeout=timeout)
    dt = (time.perf_counter() - t0) * 1000.0
    return dt, p.returncode, p.stdout

def main():
    sizes_kb = [int(x) for x in sys.argv[1].split(",")]
    reps = int(sys.argv[2]) if len(sys.argv) > 2 else 11
    seeds = [int(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else [0]
    famf = sys.argv[4].split(",") if len(sys.argv) > 4 else None
    fams = ["zeros", "runs", "text", "rand", "mixed", "edge"]
    if famf: fams = [f for f in fams if f in famf]
    hdr = "size\tfam\tseed\tenclvl\tmin_ms\tmed_ms\tmb_s\tcomplen\ttag\tdecrc\tdecok\n"
    new = not os.path.exists(LOG) or os.path.getsize(LOG) == 0
    with open(LOG, "a") as fo:
        if new: fo.write(hdr)
        for skb in sizes_kb:
            n = skb * 1024
            for fam in fams:
                for seed in seeds:
                    data = gen(fam, n, seed)
                    for lvl in LVLS:
                        _, erc, comp = run_cli(["enc", lvl], data)
                        if erc != 0 or not comp:
                            fo.write(f"{n}\t{fam}\t{seed}\t{lvl}\t-1\t-1\t0\t0\t--\t{erc}\tENCFAIL\n"); fo.flush()
                            print(f"dec n={n} {fam} s{seed} {lvl} ENCFAIL rc={erc}", flush=True)
                            continue
                        tag = comp[0]
                        dts = []
                        decok = True
                        for r in range(reps):
                            dt, drc, dec = run_cli(["dec", "e05"], comp)
                            dts.append(dt)
                            if r == 0:
                                drc0, dec0 = drc, dec
                                if drc != 0 or dec != data: decok = False
                            elif dec != dec0 or drc != drc0:
                                decok = False
                        dts.sort()
                        mn = dts[0]; md = dts[len(dts)//2]
                        mbs = (n / 1e6) / (mn / 1000.0) if mn > 0 else 0
                        fo.write(f"{n}\t{fam}\t{seed}\t{lvl}\t{mn:.2f}\t{md:.2f}\t{mbs:.1f}\t{len(comp)}\t{tag:02x}\t{drc0}\t{decok}\n")
                        fo.flush()
                        print(f"dec n={n} {fam} s{seed} {lvl} min={mn:.1f}ms {mbs:.0f}MB/s comp={len(comp)} tag={tag:02x} rc={drc0} ok={decok}", flush=True)

if __name__ == "__main__":
    main()
