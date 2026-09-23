#!/usr/bin/env python3
"""Parent-side symwidth3: sb28-31 small-container crafts. Predictions disk-first.
Dist formula (from sw2_parse.py): dist = (8<<sb) + l3 + 8*suf - 7.
Min-d(sb) at l3=suf=0: sb28=2147483641, sb29=4294967289,
sb30=8589934585, sb31=17179869177. All predict C13-REJECT (d>>written)."""
import os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SW2 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/symwidth2"
DEC = os.path.join(SW2, "sw2_dec")

CELLS = [(28, 0xE0, 2147483641), (29, 0xE8, 4294967289),
         (30, 0xF0, 8589934585), (31, 0xF8, 17179869177)]


def block(dsym):
    hdr = bytes([0x01]) + (100).to_bytes(4, 'little') \
        + (13).to_bytes(2, 'little') + (21).to_bytes(2, 'little')
    bytereg = bytes([0x41, 0x3F, 0x42, dsym])
    bitstream = bytes(4) + bytes([0x04, 0x00, 0x00, 0x18])
    footer = (0).to_bytes(2, 'little') + (1).to_bytes(2, 'little') \
        + (1).to_bytes(2, 'little') + (1).to_bytes(2, 'little') \
        + (1).to_bytes(2, 'little')
    return hdr + bytereg + bitstream + footer + bytes([0xFF])


def main():
    with open(os.path.join(HERE, "PREDICTED.md"), "w") as f:
        f.write("# PREDICTED (disk-first, pre-run)\n")
        for sb, dsym, mind in CELLS:
            f.write(f"sb={sb} dsym=0x{dsym:02x} min-d={mind} pred=C13-REJECT\n")
    print("PREDICTED.md committed.", flush=True)
    rows = []
    for sb, dsym, mind in CELLS:
        p = os.path.join(HERE, f"craft_sb{sb}.bin")
        with open(p, "wb") as f:
            f.write(block(dsym))
        outs = []
        for cap in (100, 1000):
            r = subprocess.run([DEC, p, str(cap)], capture_output=True,
                               text=True, timeout=120)
            outs.append(r.stdout.strip().replace("\n", " "))
        dec0 = all("dec=0" in o for o in outs)
        rows.append((sb, dsym, mind, outs, dec0))
        print(f"sb={sb} dsym=0x{dsym:02x} min-d={mind}: "
              f"{outs} -> {'C13-REJECT' if dec0 else 'UNEXPECTED'}", flush=True)
    ok = sum(1 for r in rows if r[4])
    with open(os.path.join(HERE, "SYMWIDTH3_P.md"), "w") as f:
        f.write("# SYMWIDTH3_P — parent-measured sb28-31 small-container "
                "(4 cells)\n\n")
        f.write("Formula: dist=(8<<sb)+l3+8*suf-7; control sb0 d=1 "
                "checks (8+0+0-7=1).\n\n")
        for sb, dsym, mind, outs, dec0 in rows:
            f.write(f"- sb={sb} dsym=0x{dsym:02x} min-d={mind}: {outs} "
                    f"{'HIT' if dec0 else 'MISS'}\n")
        f.write(f"\nScore {ok}/4. Verdict: "
                f"{'C13-ONLY (no width gate; satisfiable-d in sb28+ '
                f'UNCONSTRUCTIBLE: min-d(sb28)=2^31-7 needs ds>2.1G)'} "
                f"if {ok}==4 else 'MIXED'.\n")
    print(f"Score {ok}/4", flush=True)


if __name__ == "__main__":
    main()
