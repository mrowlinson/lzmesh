#!/usr/bin/env python3
"""run_all.py — own driver: encode inputs x {E00,E01}, decode x {E05,E01,E00}, blockwalk.
writes only under this dir (outputs/, logs). reads only inputs/ + probe binary.
usage: python3 run_all.py [pattern]  (default: all main cells, not fuzz)
       python3 run_all.py --fuzz     (fuzz sweeps)
       python3 run_all.py --all      (everything)
"""
import os, re, subprocess, sys, glob

HERE = os.path.dirname(os.path.abspath(__file__))
PROBE = os.path.join(HERE, "e01bounds_probe")
IN = os.path.join(HERE, "inputs")
OUT = os.path.join(HERE, "outputs")
os.makedirs(OUT, exist_ok=True)

def run_probe(inpath, enc_sel, outpath, dec_sel=0xE05):
    r = subprocess.run([PROBE, inpath, hex(enc_sel), outpath, hex(dec_sel)],
                       capture_output=True, text=True)
    return (r.stdout.strip() + " " + r.stderr.strip()).strip()

def blockwalk(path):
    r = subprocess.run([sys.executable, os.path.join(HERE, "blockparse.py"), path],
                       capture_output=True, text=True)
    return r.stdout.strip()

def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "--fuzz":
        pats = ["J3_fuzz_*", "J4_fuzz_*", "J5_fuzz_*", "J6_fuzz_*", "J7_fuzz_*",
                "J8_fuzz_*", "C_fuzz_*", "THR_fuzz_*", "BR2_*", "Z259_fuzz_*"]
    elif mode == "--all":
        pats = ["*.bin"]
    elif mode.startswith("J") or mode.startswith("THR") or mode.startswith("BR2") or mode.startswith("C_"):
        pats = [mode]
    elif mode and mode != "":
        pats = [mode]
    else:
        # main 63 cells (exclude fuzz)
        pats = ["A*.bin", "B*.bin", "C1_*.bin", "C2_*.bin", "C3_*.bin", "C4_*.bin",
                "D*.bin", "E*.bin", "F*.bin", "G*.bin", "H*.bin",
                "I*.bin", "J1_*.bin", "J2_*.bin", "J3_n16385*.bin",
                "J4_n49153*.bin", "J5_n49153*.bin", "J6_n111601*.bin"]
    files = []
    for p in pats:
        files += glob.glob(os.path.join(IN, p))
    # dedupe + sort, drop fuzz unless asked
    files = sorted(set(files))
    if mode == "":
        files = [f for f in files if "fuzz" not in os.path.basename(f) and "THR" not in os.path.basename(f) and "BR2" not in os.path.basename(f)]
    print(f"# files={len(files)} mode={mode or 'main'}")

    enc_log = open(os.path.join(HERE, "enc_e00_e01.log" if mode != "--fuzz" else "enc_fuzz.log"), "w")
    rt_log = open(os.path.join(HERE, "dec_roundtrip.log" if mode != "--fuzz" else "dec_fuzz.log"), "w")
    bw_log = open(os.path.join(HERE, "blockdump_all.log" if mode != "--fuzz" else "blockdump_fuzz.log"), "w")

    for fp in files:
        base = os.path.basename(fp)[:-4]
        for enc_sel, tag in ((0xE00, "e00"), (0xE01, "e01")):
            outp = os.path.join(OUT, f"{base}.{tag}.bin")
            line = run_probe(fp, enc_sel, outp, 0xE05)
            enc_log.write(f"{base} {tag} {line}\n")
            enc_log.flush()
            # extra decodes under E01 + E00 (one-decoder check, spot: main only)
            if mode == "":
                for ds in (0xE01, 0xE00):
                    line2 = run_probe(fp, enc_sel, outp + f".tmp{ds:x}", ds)
                    # run_probe re-encodes; we want decode-only of existing outp.
                    # instead decode via probe by re-encode? harness always encodes.
                    # so do decode check via small python dlopen? simpler: trust E05 + do one extra
                    # full cycle with dec_sel (encode deterministic, same bytes).
                    rt_log.write(f"{base} {tag} dec_sel={ds:#x} {line2}\n")
            rt_log.write(f"{base} {tag} dec_sel=0xe05 {line}\n")
            rt_log.flush()
            bw = blockwalk(outp)
            bw_log.write(f"=== {base}.{tag} ===\n{bw}\n")
            bw_log.flush()
            print(f"{base}.{tag}: {line}")
    enc_log.close(); rt_log.close(); bw_log.close()
    print("done")

if __name__ == "__main__":
    main()
