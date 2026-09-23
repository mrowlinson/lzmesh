"""V2 follow-up: L9 bisection 48-64M + E05/E01 horizons + hard-seeds. Appends v2.log"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from run_v2 import cell, log, M, E09, E05, E01
import os as _o

RES = _o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "v2_results.txt")

def main():
    cells = [
        # L9 bisection (pred TBD: expect HIT up to ?/MISS beyond; use MISS as null, record meas)
        ("V2-B52", 52*M, 1, E09, "HIT"),
        ("V2-B56", 56*M, 1, E09, "HIT"),
        ("V2-B60", 60*M, 1, E09, "MISS"),
        ("V2-B62", 62*M, 1, E09, "MISS"),
        ("V2-48s2", 48*M, 2, E09, "HIT"),
        ("V2-48s3", 48*M, 3, E09, "HIT"),
        ("V2-64s2", 64*M, 2, E09, "MISS"),
        ("V2-64s3", 64*M, 3, E09, "MISS"),
        # E05 horizon ladder
        ("V2-E05-8M", 8*M, 1, E05, "HIT"),
        ("V2-E05-16M", 16*M, 1, E05, "HIT"),
        ("V2-E05-24M", 24*M, 1, E05, "HIT"),
        ("V2-E05-28M", 28*M, 1, E05, "HIT"),
        # E01 horizon ladder
        ("V2-E01-8M", 8*M, 1, E01, "HIT"),
        ("V2-E01-16M", 16*M, 1, E01, "HIT"),
        ("V2-E01-24M", 24*M, 1, E01, "HIT"),
        # L9 small controls
        ("V2-L9-8M", 8*M, 1, E09, "HIT"),
        ("V2-L9-16M", 16*M, 1, E09, "HIT"),
    ]
    filt = sys.argv[1:]
    rows = []
    for c in cells:
        if filt and not any(s in c[0] for s in filt):
            continue
        r = cell(*c)
        rows.append(r)
        with open(RES, "a") as f:
            f.write(f"{r[0]} pred={r[1]} meas={r[2]} gain={r[3]} e_hit={r[4]} e_miss={r[5]} {r[6]}\n")
    npass = sum(1 for r in rows if r[6]=="PASS")
    nfail = sum(1 for r in rows if r[6]=="FAIL")
    log(f"V2FOLLOW SUMMARY: pass={npass} fail={nfail} total={len(rows)}")

if __name__ == "__main__":
    main()
