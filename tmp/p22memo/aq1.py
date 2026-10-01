#!/usr/bin/env python3
"""p22-memo A1: n2-gate joint margins (text-256k e09 + holdout text)."""
import os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
CLI = os.path.join(WT, "port", "port_cli")
PROBE = os.path.join(HERE, "q2probe")
sys.path.insert(0, os.path.join(WT, "port", "bench"))
import mkcorpus


def run(cmd, data, env=None):
    e = dict(os.environ)
    if env:
        e.update(env)
    return subprocess.run(cmd, input=data, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, env=e)


def sbof(d):
    return 0 if d <= 8 else min(28, (d + 7).bit_length() - 4)


def l2cost(d):
    return (d + 7).bit_length() + 4


def load(pre):
    rows = []
    hdr = open(f"{pre}.duel.tsv").readline().split()
    for l in open(f"{pre}.duel.tsv").readlines()[1:]:
        rows.append(dict(zip(hdr, [int(x) for x in l.split()])))
    return rows


def hist(vals, w=4):
    if not vals:
        return "empty"
    lo, hi = min(vals), max(vals)
    b0 = (lo // w) * w
    bins = {}
    for v in vals:
        b = ((v - b0) // w) * w + b0
        bins[b] = bins.get(b, 0) + 1
    return " ".join(f"[{b}..{b+w-1}]:{bins[b]}" for b in sorted(bins))


def main():
    text = open(os.path.join(WT, "port", "bench", "corpus",
                             "text-256k.bin"), "rb").read()
    hold = mkcorpus.gen_text(262144, 12)
    assert len(text) == 262144 and len(hold) == 262144
    open(os.path.join(HERE, "hold-text.bin"), "wb").write(hold)

    a = run([CLI, "enc", "e09"], hold)
    b = run([PROBE, "enc", "e09"], hold)
    assert a.returncode == 0 and b.returncode == 0
    assert a.stdout == b.stdout, "ENC DIVERGE hold"
    c = run([PROBE, "dec", "e09"], a.stdout)
    assert c.returncode == 0 and c.stdout == hold, "DEC FAIL hold"
    print(f"IDENTITY hold q2probe==port_cli OK out={len(a.stdout)}",
          flush=True)

    pre = os.path.join(HERE, "q1-hold")
    for f in [f"{pre}.sum", f"{pre}.duel.tsv", f"{pre}.takes.tsv"]:
        if os.path.exists(f):
            os.remove(f)
    b = run([PROBE, "enc", "e09"], hold, env={"LZMESH_Q2": pre})
    assert b.returncode == 0

    arms = [("text", os.path.join(HERE, "mg-text")),
            ("hold", os.path.join(HERE, "q1-hold"))]
    for nm, pr in arms:
        rows = load(pr)
        n = len(rows)
        # rule re-verify: sbduel reconstructs h rows
        bad = sum(1 for r in rows if r["hh"] and r["win"] in (0, 2)
                  and (1 if 4 * (r["hl"] - r["clen"])
                         - (sbof(r["hd"]) - sbof(r["cdist"])) - 4 > 0 else 0)
                  != (1 if r["win"] == 2 else 0))
        print(f"{nm}: n={n} sbduel-mismatch={bad}", flush=True)
        # Q1: hhave&lost
        hl = [r for r in rows if r["hh"] and r["win"] in (0, 3)]
        mw = [4 * (r["hl"] - r["clen"]) - (sbof(r["hd"]) - sbof(r["cdist"]))
              - 4 for r in hl if r["win"] == 3]
        ml = [4 * (r["hl"] - r["clen"]) - (sbof(r["hd"]) - sbof(r["cdist"]))
              - 4 for r in hl if r["win"] == 0]
        mall = mw + ml
        print(f"  Q1 hhave&lost={len(hl)} n2win={len(mw)} n2lost={len(ml)}",
              flush=True)
        print(f"  Q1 m|n2lost: {hist(ml)}", flush=True)
        print(f"  Q1 m|n2win exact sorted={sorted(mw)}", flush=True)
        print(f"  Q2 MAXm|n2win={max(mw) if mw else '-'} "
              f"MINm|all={min(mall) if mall else '-'} "
              f"MAXm|all={max(mall) if mall else '-'}", flush=True)
        # Q3: hh==0 & n2 evaluated
        h0 = [r for r in rows if not r["hh"] and r["n2e"]]
        h0w = [r for r in h0 if r["win"] == 3]
        print(f"  Q3 hh0&n2eval={len(h0)} n2win-among={len(h0w)}", flush=True)
        # Q4: r0have & +1-lost
        r1 = [r for r in rows if r["r0h"] and r["win"] in (0, 2, 3)]
        m4w = [l2cost(r["cdist"]) - 4 * (r["clen"] - r["r0l"]) - 4
               for r in r1 if r["win"] == 3]
        m4l = [l2cost(r["cdist"]) - 4 * (r["clen"] - r["r0l"]) - 4
               for r in r1 if r["win"] == 0]
        m4h = [l2cost(r["cdist"]) - 4 * (r["clen"] - r["r0l"]) - 4
               for r in r1 if r["win"] == 2]
        print(f"  Q4 r0have&+1lost={len(r1)} "
              f"(n2win={len(m4w)} n2lost={len(m4l)} hwon={len(m4h)})",
              flush=True)
        print(f"  Q4 m4|n2lost: {hist(m4l)}", flush=True)
        print(f"  Q4 m4|n2win exact sorted={sorted(m4w)}", flush=True)
        print(f"  Q4 m4|hwon: {hist(m4h)}", flush=True)
        print(f"  Q4 MAXm4|n2win={max(m4w) if m4w else '-'} "
              f"MINm4|all={min(m4w+m4l+m4h) if r1 else '-'}", flush=True)
    print("WROTE q1-hold.duel.tsv hold-text.bin", flush=True)


if __name__ == "__main__":
    sys.exit(main())
