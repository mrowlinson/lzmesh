#!/usr/bin/env python3
"""takeread: T4TAKE interior-read witness bed (no new C code).

For named crafted cells: stock port_cli T4TAKE trace -> takes; report
takes whose SOURCE interval overlaps a dist-1 run interior; T2-probe
take diff; oracle bytes-compare (transfer). usage: takeread.py <tag..>
"""
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import runcells  # noqa: E402

CLI = os.path.join(WT, "port", "port_cli")
PROBE = os.path.join(HERE, "p29probe")
ORC = os.path.join(HERE, "..", "oracle_probe")
ALGO = {"e09": "e09", "e05": "e05", "e01": "e01", "e00": "e00"}
TAKE = re.compile(r"T4TAKE m=(\d+) run=(\d+) len=(\d+) dist=(\d+) isn=(\d+)")


def run(path, args, data, env):
    e = dict(os.environ)
    e.update(env)
    p = subprocess.run([path] + args, input=data, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE, env=e)
    return p.returncode, p.stdout, p.stderr


def takes(data, sel, path, env):
    env = dict(env)
    env["LZMESH_T4_TRACE"] = "1"
    rc, out, err = run(path, ["enc", sel], data, env)
    assert rc == 0, (rc, err[:200])
    tk = []
    for ln in err.decode().splitlines():
        m = TAKE.search(ln)
        if m:
            tk.append(tuple(int(x) for x in m.groups()))
    return out, tk


def run_intervals(data):
    """[(lo,hi)] inclusive dist-1 runs with len>=2."""
    n = len(data)
    out = []
    i = 1
    while i < n:
        if data[i] == data[i - 1]:
            lo = i - 1
            while i < n and data[i] == data[lo]:
                i += 1
            out.append((lo, i - 1))
        else:
            i += 1
    return out


def interior_hit(src_lo, src_hi, runs):
    """First run interior pos inside [src_lo,src_hi), or None."""
    for lo, hi in runs:
        for p in range(max(src_lo, lo + 1), min(src_hi, hi) + 1):
            return p, (lo, hi)
    return None


def one(tag, data, sel):
    runs = run_intervals(data)
    base_out, base_tk = takes(data, sel, CLI, {})
    t2_out, t2_tk = takes(data, sel, PROBE, {"LZMESH_P29_RUNSKIP": "2"})
    orc_rc, orc_out, _ = run(ORC, ["enc", ALGO[sel]], data, {})
    print("== %s n=%d sel=%s runs=%d takes=%d/%d bytes_base==t2:%s base==orc:%s"
          % (tag, len(data), sel, len(runs), len(base_tk), len(t2_tk),
             base_out == t2_out, (orc_rc == 0 and base_out == orc_out)))
    shown = 0
    for m, litr, ln, dist, isn in base_tk:
        if dist <= 0:
            continue
        slo, shi = m - dist, m - dist + ln
        if slo < 0:
            continue
        hit = interior_hit(slo, shi, runs)
        if hit and shown < 6:
            print("  TAKE m=%d len=%d dist=%d src=[%d,%d) reads interior "
                  "pos=%d of run%s" % (m, ln, dist, slo, shi, hit[0], hit[1]))
            shown += 1
    if shown == 0:
        print("  (no take source overlaps a run interior)")
    # first take diff base vs T2
    for i, (a, b) in enumerate(zip(base_tk, t2_tk)):
        if a != b:
            print("  first take-diff #%d base%s t2%s" % (i, a, b))
            break
    else:
        if len(base_tk) != len(t2_tk):
            print("  take-count diff %d vs %d" % (len(base_tk), len(t2_tk)))
        else:
            print("  takes identical")


def main():
    want = set(sys.argv[1:])
    cells = dict((t, (d, s)) for t, d, s in runcells.cells())
    for tag in sys.argv[1:]:
        d, s = cells[tag]
        one(tag, d, s)


if __name__ == "__main__":
    main()
