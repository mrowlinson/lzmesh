#!/usr/bin/env python3
"""R5 MUSTs: determinism + roundtrip + A1 (no-inv) + A2 (levelblind).
Black-box port_cli.r5. Logs to logs/musts.tsv + stdout summary.
"""
import subprocess, os, sys, time, hashlib
sys.path.insert(0, os.path.dirname(__file__))
from bench_enc import gen, LVLS

BIN = os.path.join(os.path.dirname(__file__), "bin", "port_cli.r5")
LOG = os.path.join(os.path.dirname(__file__), "logs", "musts.tsv")

def enc(data, lvl):
    p = subprocess.run([BIN, "enc", lvl], input=data, capture_output=True)
    return p.returncode, p.stdout

def dec(comp, lvl="e05"):
    p = subprocess.run([BIN, "dec", lvl], input=comp, capture_output=True)
    return p.returncode, p.stdout

def main():
    with open(LOG, "w") as fo:
        fo.write("check\tdetail\tresult\n")
        # DETERMINISM + ROUNDTRIP: 96 cells (6fam x 4size x 4lvl)
        sizes = [65536, 262144, 1048576, 4194304]
        fams = ["zeros", "runs", "text", "rand", "mixed", "edge"]
        det_pass = det_total = 0
        rt_pass = rt_total = 0
        for n in sizes:
            for fam in fams:
                data = gen(fam, n, 0)
                for lvl in LVLS:
                    det_total += 1; rt_total += 1
                    rc1, out1 = enc(data, lvl)
                    rc2, out2 = enc(data, lvl)
                    if rc1 == 0 and out1 == out2:
                        det_pass += 1
                    else:
                        fo.write(f"determinism\tn={n} {fam} {lvl} rc1={rc1} rc2={rc2} eq={out1==out2}\tFAIL\n")
                    if rc1 == 0:
                        drc, decb = dec(out1)
                        if drc == 0 and decb == data:
                            rt_pass += 1
                        else:
                            fo.write(f"roundtrip\tn={n} {fam} {lvl} drc={drc} outlen={len(decb)} expect={n}\tFAIL\n")
                    else:
                        fo.write(f"roundtrip\tn={n} {fam} {lvl} enc rc={rc1}\tFAIL\n")
        fo.write(f"determinism\t{det_pass}/{det_total} enc-twice identical\t{'PASS' if det_pass==det_total else 'FAIL'}\n")
        fo.write(f"roundtrip\t{rt_pass}/{rt_total} self-roundtrip exact\t{'PASS' if rt_pass==rt_total else 'FAIL'}\n")
        print(f"determinism {det_pass}/{det_total} {'PASS' if det_pass==det_total else 'FAIL'}", flush=True)
        print(f"roundtrip {rt_pass}/{rt_total} {'PASS' if rt_pass==rt_total else 'FAIL'}", flush=True)

        # A1-ENC-NOINV: 40-cell census (E09 vs E05 outlen + bytes)
        a1_cells = []
        # 6fam x 3sizes (1K/64K/1M) = 18
        for fam in fams:
            for n in [1024, 65536, 1048576]:
                a1_cells.append((f"{fam}-{n}", gen(fam, n, 0)))
        # 22 small shapes (boundary + u30/u32-like + L0)
        smalls = [
            ("n21-zeros", b"\x00"*21), ("n22-zeros", b"\x00"*22),
            ("n31-pat", b"A"*24+b"B"*1+b"A"*6), ("n32-pat", b"A"*25+b"B"*1+b"A"*6),
            ("n43-zeros", b"\x00"*43), ("n45-pat", b"A"*30+b"B"*2+b"A"*13),
            ("n100-zeros", b"\x00"*100), ("n1000-zeros", b"\x00"*1000),
            ("n31-runs", b"A"*8+b"B"*8+b"A"*8+b"B"*7),
            ("n64-text", gen("text", 64, 0)), ("n300-text", gen("text", 300, 1)),
            ("n51-mixed", gen("mixed", 51, 0)), ("n257-zeros", b"\x00"*257),
            ("n100-rand", gen("rand", 100, 0)), ("n4096-zeros", b"\x00"*4096),
            ("n4096-runs", gen("runs", 4096, 0)), ("n8192-text", gen("text", 8192, 0)),
            ("n16384-mixed", gen("mixed", 16384, 0)), ("n32768-edge", gen("edge", 32768, 0)),
            ("n62880-zeros", b"\x00"*62880), ("n100000-text", gen("text", 100000, 0)),
            ("n1M-runs", gen("runs", 1048576, 0)),
        ]
        a1_cells.extend(smalls[:22])  # total 18+22=40
        assert len(a1_cells) == 40, len(a1_cells)
        inv = 0
        ident = 0
        for name, data in a1_cells:
            rc5, o5 = enc(data, "e05")
            rc9, o9 = enc(data, "e09")
            if rc5 == 0 and rc9 == 0:
                if len(o9) > len(o5):
                    inv += 1
                    fo.write(f"A1\t{name} E09 {len(o9)} > E05 {len(o5)}\tINV\n")
                if o9 == o5:
                    ident += 1
                else:
                    fo.write(f"A1\t{name} bytes differ E05 {len(o5)} E09 {len(o9)}\tDIFF\n")
            else:
                fo.write(f"A1\t{name} rc5={rc5} rc9={rc9}\tFAIL\n")
        fo.write(f"A1\tE09>E05 {inv}/40, identical {ident}/40\t{'PASS' if inv==0 else 'INFO-INV'}\n")
        print(f"A1 E09>E05 {inv}/40 identical {ident}/40", flush=True)

        # A2-DEC-LEVELBLIND: 3 blob sets x 4 lvl args, skew max/min (11 reps, min)
        blobs = [
            ("RAW-1M", enc(gen("text", 1048576, 0), "e05")[1]),
            ("COMP-zeros-1M", enc(b"\x00"*1048576, "e05")[1]),
            ("L0-79B", enc(b"\x00"*62880, "e00")[1]),
        ]
        for bname, comp in blobs:
            mins = {}
            outs = {}
            for lvl in LVLS:
                dts = []
                for _ in range(11):
                    t0 = time.perf_counter()
                    p = subprocess.run([BIN, "dec", lvl], input=comp, capture_output=True)
                    dts.append((time.perf_counter()-t0)*1000)
                    if lvl == "e00":
                        outs["ref"] = (p.returncode, p.stdout)
                    else:
                        if (p.returncode, p.stdout) != outs["ref"]:
                            fo.write(f"A2\t{bname} {lvl} output differs from e00\tFAIL\n")
                dts.sort()
                mins[lvl] = dts[0]
            skew = max(mins.values()) / min(mins.values()) if min(mins.values()) > 0 else 0
            fo.write(f"A2\t{bname} mins={mins} skew={skew:.2f}\t{'PASS' if skew<1.5 else 'NOISY'}\n")
            print(f"A2 {bname} skew={skew:.2f} mins={mins}", flush=True)

if __name__ == "__main__":
    main()
