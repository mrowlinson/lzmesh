#!/usr/bin/env python3
"""R5 worst-case re-hunt: W1-equiv 16M fill + L0cap + maxlen/all-L0/deep-nest probes.
Black-box. Logs to logs/worst.tsv.
"""
import subprocess, os, time, hashlib, struct
sys_path = os.path.dirname(__file__)
import sys
sys.path.insert(0, sys_path)
from bench_enc import gen

BIN = os.path.join(sys_path, "bin", "port_cli.r5")
LOG = os.path.join(sys_path, "logs", "worst.tsv")

def enc(data, lvl):
    p = subprocess.run([BIN, "enc", lvl], input=data, capture_output=True)
    return p.returncode, p.stdout

def dec_t(comp, lvl="e05", reps=15):
    dts = []
    for _ in range(reps):
        t0 = time.perf_counter()
        p = subprocess.run([BIN, "dec", lvl], input=comp, capture_output=True)
        dts.append((time.perf_counter()-t0)*1000)
    dts.sort()
    return dts[0], dts[len(dts)//2], p.returncode, p.stdout

def main():
    with open(LOG, "w") as fo:
        fo.write("case\tdetail\tmin_ms\tmed_ms\trc\toutlen\tsha12\tresult\n")
        # W1-equiv: zeros-16M 27B->16M fill (port-COMP, linear fill, no cliff expected)
        data16 = b"\x00" * 16777216
        erc, comp16 = enc(data16, "e05")
        mn, md, drc, out = dec_t(comp16, reps=15)
        sha = hashlib.sha256(out).hexdigest()[:12] if out else "-"
        mbs = (len(out)/1e6)/(mn/1000) if out and mn>0 else 0
        res = "PASS" if drc==0 and out==data16 else "FAIL"
        fo.write(f"W1-equiv\tzeros-16M {len(comp16)}B->16M {mbs:.0f}MB/s\t{mn:.1f}\t{md:.1f}\t{drc}\t{len(out)}\t{sha}\t{res}\n")
        print(f"W1-equiv 27B->16M min={mn:.1f}ms {mbs:.0f}MB/s rc={drc} {res}", flush=True)

        # L0cap: 62880/62881 e00 (ceiling proxy; T62912/13 need packer, GAP)
        for n in [62880, 62881]:
            erc, comp = enc(b"\x00"*n, "e00")
            mn, md, drc, out = dec_t(comp, reps=11)
            res = "PASS" if drc==0 and len(out)==n else "FAIL"
            fo.write(f"L0cap\tn={n} {len(comp)}B\t{mn:.1f}\t{md:.1f}\t{drc}\t{len(out)}\t-\t{res}\n")
            print(f"L0cap n={n} {len(comp)}B min={mn:.1f}ms rc={drc} {res}", flush=True)

        # W4 re-run (already in T3, pin here): 4000xRAW250
        compw4 = open(os.path.join(sys_path, "w", "w4.bin"), "rb").read()
        mn, md, drc, out = dec_t(compw4, reps=11)
        perblk = (mn-5)/4000*1000 if mn>5 else 0
        res = "PASS" if drc==0 and len(out)==1000000 else "FAIL"
        fo.write(f"W4\t4000blk 1MB {perblk:.1f}us/blk\t{mn:.1f}\t{md:.1f}\t{drc}\t{len(out)}\t-\t{res}\n")
        print(f"W4 4000blk min={mn:.1f}ms {perblk:.1f}us/blk rc={drc} {res}", flush=True)

        # MAXLEN probe: longest-run COMP (5B len chain, max match len) — port's max len shape
        # zeros-16M uses 5B len (ff + u32); time enc+dec (already have dec above; add enc time)
        t0 = time.perf_counter()
        p = subprocess.run([BIN, "enc", "e05"], input=data16, capture_output=True)
        encms = (time.perf_counter()-t0)*1000
        fo.write(f"MAXLEN\tzeros-16M enc {len(p.stdout)}B\t{encms:.1f}\t-\t{p.returncode}\t{len(p.stdout)}\t-\tINFO\n")
        print(f"MAXLEN zeros-16M enc {encms:.1f}ms outlen={len(p.stdout)}", flush=True)

        # ALL-L0 probe: concat 3x L0-79B blocks (minus ENDs) + END -> multi-L0 container?
        # Each 79B = multi-block COMP + FF. Strip FF, concat, add FF. Walk: sum(ds)==n?
        c79 = enc(b"\x00"*62880, "e00")[1]
        # c79 is 79B with trailing FF; strip last byte, concat 3x, add FF
        multi = c79[:-1] + c79[:-1] + c79[:-1] + b"\xff"
        mn, md, drc, out = dec_t(multi, reps=7)
        # expect 3*62880=188640 if walk accepts (sum ds)
        res = "INFO"
        fo.write(f"ALL-L0\t3x79B concat {len(multi)}B\t{mn:.1f}\t{md:.1f}\t{drc}\t{len(out)}\t-\t{res}-rc{drc}-len{len(out)}\n")
        print(f"ALL-L0 3x79B min={mn:.1f}ms rc={drc} outlen={len(out)}", flush=True)

        # DEEP-NEST probe: long rep-chain input (u27 R12CD-like: wide-gap reps)
        # Black-box: alternating runs with gaps (should hit rep-chain scan, then COMP or RAW)
        deep = (b"A"*100 + b"B"*10 + b"A"*100 + b"C"*10) * 200  # ~88K, rep-chain candidate
        erc, compd = enc(deep, "e05")
        t0 = time.perf_counter()
        p = subprocess.run([BIN, "enc", "e05"], input=deep, capture_output=True)
        encms2 = (time.perf_counter()-t0)*1000
        if erc == 0:
            mn, md, drc, out = dec_t(compd, reps=7)
            ok = (drc==0 and out==deep)
            res = "PASS" if ok else "FAIL"
            fo.write(f"DEEP-NEST\trep-chain {len(deep)}B-> {len(compd)}B enc {encms2:.1f}ms\t{mn:.1f}\t{md:.1f}\t{drc}\t{len(out)}\t-\t{res}\n")
            print(f"DEEP-NEST {len(deep)}B->{len(compd)}B enc={encms2:.1f}ms dec={mn:.1f}ms {res}", flush=True)
        else:
            fo.write(f"DEEP-NEST\tenc rc={erc}\t-\t-\t{erc}\t0\t-\tFAIL\n")

if __name__ == "__main__":
    main()
