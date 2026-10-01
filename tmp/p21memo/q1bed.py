#!/usr/bin/env python3
"""p21-memo Q1 bed: run q1probe census on text-256k e09 (+ ladder arms).

Outputs: tmp/p21memo/q1census.tsv (per-arm aggregates), q1attempts.tsv,
q1pos-text.tsv (copy of last-attempt pos dump for text).
"""
import os, statistics, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
CLI = os.path.join(WT, "port", "port_cli")
PROBE = os.path.join(HERE, "q1probe")
CORPUS = os.path.join(WT, "port", "bench", "corpus", "text-256k.bin")
RATIO = os.path.join(WT, "tmp", "p20ratio")


def run(cmd, data, env=None):
    e = dict(os.environ)
    if env:
        e.update(env)
    p = subprocess.run(cmd, input=data, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE, env=e)
    return p


def period_body(p, n=262144):
    unit = bytes(i & 0xFF for i in range(p))
    return (unit * ((n // p) + 1))[:n]


def pct(v, q):
    if not v:
        return 0
    s = sorted(v)
    return s[min(len(s) - 1, int(len(s) * q))]


def load_pos(path):
    rows = []
    with open(path) as f:
        hdr = f.readline().split()
        for line in f:
            rows.append([int(x) for x in line.split()])
    return hdr, rows


def main():
    text = open(CORPUS, "rb").read()
    assert len(text) == 262144

    # ---- identity gate ----
    arms = [("text", text), ("p64", period_body(64)),
            ("p128", period_body(128)), ("zeros1k", bytes(1000))]
    for nm, d in arms:
        a = run([CLI, "enc", "e09"], d)
        b = run([PROBE, "enc", "e09"], d)
        assert a.returncode == 0 and b.returncode == 0, nm
        assert a.stdout == b.stdout, f"ENC DIVERGE {nm}"
        c = run([PROBE, "dec", "e09"], a.stdout)
        assert c.returncode == 0 and c.stdout == d, f"DEC FAIL {nm}"
    print("IDENTITY q1probe==port_cli enc+dec 4/4 OK", flush=True)

    # ---- ocount cross-check (text row must match EXACT) ----
    want = {}
    with open(os.path.join(WT, "tmp", "p20m1", "ocount.tsv")) as f:
        hdr = f.readline().split()
        for line in f:
            c = line.split()
            if c[0] == "text-256k":
                want = dict(zip(hdr[1:], c[1:]))
    pre = os.path.join(HERE, "q1x")
    sm = os.path.join(HERE, "q1x.sum")
    b = run([PROBE, "enc", "e09"], text,
            env={"LZMESH_Q1": pre, "LZMESH_Q1SUM": sm})
    assert b.returncode == 0
    got = {}
    for line in open(sm):
        c = line.split()
        if len(c) == 2 and not c[0].startswith("att") \
                and not c[0].startswith("bld"):
            got[c[0]] = c[1]
    for k in ["best", "rep", "slot", "parse", "tab",
              "ext_calls", "ext_bytes"]:
        assert got[k] == want[k], f"OCOUNT {k}: {got[k]} != {want[k]}"
    assert len(b.stdout) == int(want["out"])
    print("OCOUNT text-row cross-check 7/7 + out EXACT", flush=True)

    # ---- census arms ----
    ramp94 = open(os.path.join(RATIO, "ramp-94.bin"), "rb").read()
    ramp95 = open(os.path.join(RATIO, "ramp-95.bin"), "rb").read()
    census_arms = [("text-256k", text), ("ramp-94", ramp94),
                   ("ramp-95", ramp95), ("period-p128", period_body(128)),
                   ("period-p65", period_body(65)),
                   ("zeros-256k", bytes(262144))]
    fc = open(os.path.join(HERE, "q1census.tsv"), "w")
    fa = open(os.path.join(HERE, "q1attempts.tsv"), "w")
    fa.write("arm\tatt\tncut\tntok\ttab\tbest\trep\tslot\textc\textb\n")
    fb = open(os.path.join(HERE, "q1builds.tsv"), "w")
    fb.write("arm\tbld\tprobe\tret\n")
    for nm, d in census_arms:
        pre = os.path.join(HERE, f"q1-{nm}")
        sm = os.path.join(HERE, f"q1-{nm}.sum")
        for f in [sm] + [f"{pre}.a{i}.tsv" for i in range(8)]:
            if os.path.exists(f):
                os.remove(f)
        b = run([PROBE, "enc", "e09"], d,
                env={"LZMESH_Q1": pre, "LZMESH_Q1SUM": sm})
        assert b.returncode == 0, nm
        atts, blds, g = [], [], {}
        for line in open(sm):
            c = line.split()
            if c[0].startswith("att") and c[0] != "att_n":
                atts.append((c[0], dict(kv.split("=") for kv in c[1:])))
            elif c[0].startswith("bld") and c[0] != "bld_n":
                blds.append((c[0], dict(kv.split("=") for kv in c[1:])))
            elif len(c) == 2:
                g[c[0]] = c[1]
        for tag, v in atts:
            fa.write(f"{nm}\t{tag}\t{v['ncut']}\t{v['ntok']}\t{v['tab']}\t"
                     f"{v['best']}\t{v['rep']}\t{v['slot']}\t{v['extc']}\t"
                     f"{v['extb']}\n")
        for tag, v in blds:
            fb.write(f"{nm}\t{tag}\t{v['probe']}\t{v['ret']}\n")
        print(f"{nm}: out={len(b.stdout)} "
              + " ".join(f"{k}={g[k]}" for k in
                         ["parse", "tab", "best", "rep", "slot",
                          "ext_calls", "ext_bytes"])
              + f" builds={len(blds)}", flush=True)
        for tag, v in atts:
            print(f"  {tag} ncut={v['ncut']} ntok={v['ntok']} tab={v['tab']} "
                  f"best={v['best']} rep={v['rep']} slot={v['slot']} "
                  f"extc={v['extc']} extb={v['extb']}", flush=True)
        for tag, v in blds:
            print(f"  {tag} probe={v['probe']} ret={v['ret']}", flush=True)

        # ---- per-position shape (LAST attempt) ----
        natt = int(g.get("att_n", "0"))
        if natt > 0:
            hdr, rows = load_pos(f"{pre}.a{natt - 1}.tsv")
            ix = {k: i for i, k in enumerate(hdr)}
            n = len(text)
            vis = [r for r in rows if r[ix["qbest"]]]
            qry = [r for r in rows if r[ix["qrep"]] or r[ix["qslot"]]]
            legs = [r[ix["legs"]] for r in vis]
            hashm = sum(legs) / len(vis) if vis else 0
            legs0 = sum(1 for r in vis if r[ix["legs"]] == 0)
            repc = [r[ix["repc"]] for r in vis]
            probes = [r[ix["legs"]] + r[ix["repc"]] + r[ix["w9"]]
                      for r in vis]
            p0 = sum(1 for v in probes if v == 0)
            hcmp = [r[ix["hcmp"]] + r[ix["repp"]] + r[ix["bextp"]]
                    for r in vis]
            extc = [r[ix["extc"]] for r in vis]
            extb = [r[ix["extb"]] for r in vis]
            called = [x for x in extb if x is not None]
            withc = [r[ix["extb"]] for r in vis if r[ix["extc"]] > 0]
            ext0 = sum(1 for r in vis
                       if r[ix["extc"]] > 0 and r[ix["extb"]] == 0)
            bext_tot = sum(r[ix["bextp"]] for r in vis)
            bext_c = sum(r[ix["bextc"]] for r in vis)
            hslot = sum(r[ix["hcmp"]] for r in vis)
            hrep = sum(r[ix["repp"]] for r in vis)
            fc.write(f"{nm}\tn={n} visited={len(vis)} queried={len(qry)}\n")
            print(f"  POS n={n} visited={len(vis)} "
                  f"take-skipped={n - len(vis)} queried={len(qry)}", flush=True)
            print(f"  probes/vis mean={statistics.mean(probes):.3f} "
                  f"p50={pct(probes, .5)} p90={pct(probes, .9)} "
                  f"p99={pct(probes, .99)} max={max(probes)} "
                  f"zero={p0}/{len(vis)}={p0 / len(vis):.4f}", flush=True)
            print(f"  legs/vis mean={statistics.mean(legs):.3f} "
                  f"p50={pct(legs, .5)} p90={pct(legs, .9)} "
                  f"max={max(legs)} legs0={legs0}/{len(vis)}="
                  f"{legs0 / len(vis):.4f} hash/pos={hashm:.3f}(=legs)",
                  flush=True)
            print(f"  repc/vis mean={statistics.mean(repc):.3f} "
                  f"max={max(repc)} w9tot={sum(r[ix['w9']] for r in vis)}",
                  flush=True)
            print(f"  cmpB/vis mean={statistics.mean(hcmp):.3f} "
                  f"p50={pct(hcmp, .5)} p90={pct(hcmp, .9)} "
                  f"p99={pct(hcmp, .99)} max={max(hcmp)} "
                  f"(slot-charged={hslot} rep-exact={hrep} "
                  f"backext={bext_tot}/{bext_c}calls)", flush=True)
            print(f"  ext: called-pos={len(withc)} "
                  f"extb|called mean={statistics.mean(withc) if withc else 0:.3f} "
                  f"p99={pct(withc, .99)} max={max(withc) if withc else 0} "
                  f"extb0={ext0}/{len(withc) if withc else 1}="
                  f"{ext0 / len(withc) if withc else 0:.4f} "
                  f"of-vis={len(withc)}/{len(vis)}="
                  f"{len(withc) / len(vis):.4f}", flush=True)
            if nm == "text-256k":
                os.system(f"cp {pre}.a{natt - 1}.tsv "
                          f"{os.path.join(HERE, 'q1pos-text.tsv')}")
    fc.close()
    fa.close()
    fb.close()
    print("WROTE q1census.tsv q1attempts.tsv q1builds.tsv q1pos-text.tsv",
          flush=True)


if __name__ == "__main__":
    sys.exit(main())
