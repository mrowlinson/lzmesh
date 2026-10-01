#!/usr/bin/env python3
"""p22-memo store bed: store-path structure sweep (counts-only).

Per arm: builds/attempts/counts + tab-zero bytes per build + recompute share.
Pair-equality: on 2-build inputs, cmp per-attempt pos dumps a0==a2, a1==a3.
"""
import os, random, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
CLI = os.path.join(WT, "port", "port_cli")
PROBE = os.path.join(HERE, "q1probe")
CORPUS = os.path.join(WT, "port", "bench", "corpus")
RATIO = os.path.join(WT, "tmp", "p20ratio")


def run(cmd, data, env=None):
    e = dict(os.environ)
    if env:
        e.update(env)
    return subprocess.run(cmd, input=data, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, env=e)


def period_body(p, n=262144):
    unit = bytes(i & 0xFF for i in range(p))
    return (unit * ((n // p) + 1))[:n]


def main():
    text = open(os.path.join(CORPUS, "text-256k.bin"), "rb").read()
    mixed = open(os.path.join(CORPUS, "mixed-128k.bin"), "rb").read()
    zeros64 = open(os.path.join(CORPUS, "zeros-64k.bin"), "rb").read()
    rand256 = random.Random(1).randbytes(262144)
    ramp94 = open(os.path.join(RATIO, "ramp-94.bin"), "rb").read()
    ramp95 = open(os.path.join(RATIO, "ramp-95.bin"), "rb").read()
    assert len(text) == 262144

    for nm, d in [("text", text), ("p64", period_body(64)),
                  ("p128", period_body(128)), ("zeros1k", bytes(1000))]:
        a = run([CLI, "enc", "e09"], d)
        b = run([PROBE, "enc", "e09"], d)
        assert a.returncode == 0 and b.returncode == 0, nm
        assert a.stdout == b.stdout, f"ENC DIVERGE {nm}"
        c = run([PROBE, "dec", "e09"], a.stdout)
        assert c.returncode == 0 and c.stdout == d, f"DEC FAIL {nm}"
    print("IDENTITY q1probe==port_cli enc+dec 4/4 OK", flush=True)

    arms = [("text", text), ("mixed", mixed), ("zeros64", zeros64),
            ("zeros256", bytes(262144)), ("rand256", rand256),
            ("ramp94", ramp94), ("ramp95", ramp95),
            ("p64", period_body(64)), ("p65", period_body(65)),
            ("p128", period_body(128))]
    fs = open(os.path.join(HERE, "st-sweep.tsv"), "w")
    fs.write("arm\tout\tbuilds\tattempts\ttab\ttab_b0\ttab_b1\tbest\t"
             "best_b0\tbest_b1\trep\tslot\textc\tpair_eq\n")
    for nm, d in arms:
        pre = os.path.join(HERE, f"st-{nm}")
        sm = os.path.join(HERE, f"st-{nm}.sum")
        for f in [sm] + [f"{pre}.a{i}.tsv" for i in range(8)]:
            if os.path.exists(f):
                os.remove(f)
        b = run([PROBE, "enc", "e09"], d,
                env={"LZMESH_Q1": pre, "LZMESH_Q1SUM": sm})
        assert b.returncode == 0, nm
        if nm == "text":
            assert len(b.stdout) == 79169, f"text out {len(b.stdout)}"
        atts, blds, g = [], [], {}
        for line in open(sm):
            c = line.split()
            if c[0].startswith("att") and c[0] != "att_n":
                atts.append((c[0], dict(kv.split("=") for kv in c[1:])))
            elif c[0].startswith("bld") and c[0] != "bld_n":
                blds.append((c[0], dict(kv.split("=") for kv in c[1:])))
            elif len(c) == 2:
                g[c[0]] = c[1]
        nb = len(blds)
        na = len(atts)
        # attribute attempts to builds: build k owns attempts until its ret?
        # simpler filed rule: attempts pair per build (TRY pair + want pair).
        # report per-attempt + per-build rows raw:
        print(f"{nm}: out={len(b.stdout)} builds={nb} attempts={na} "
              + " ".join(f"{k}={g.get(k,'?')}" for k in
                         ["parse", "tab", "best", "rep", "slot",
                          "ext_calls", "ext_bytes"]), flush=True)
        for tag, v in blds:
            print(f"  {tag} probe={v['probe']} ret={v['ret']}", flush=True)
        for tag, v in atts:
            print(f"  {tag} ncut={v['ncut']} ntok={v['ntok']} tab={v['tab']} "
                  f"best={v['best']} rep={v['rep']} slot={v['slot']} "
                  f"extc={v['extc']} extb={v['extb']}", flush=True)
        # pair-equality on 2-build inputs (a0==a2, a1==a3 byte cmp)
        peq = "-"
        if na == 4 and nb == 2:
            import filecmp
            e02 = filecmp.cmp(f"{pre}.a0.tsv", f"{pre}.a2.tsv", shallow=False)
            e13 = filecmp.cmp(f"{pre}.a1.tsv", f"{pre}.a3.tsv", shallow=False)
            peq = f"a0==a2:{int(e02)} a1==a3:{int(e13)}"
            print(f"  PAIR-EQ {peq}", flush=True)
        # build attribution: build0 = attempts[0:na-1]... use filed rule:
        # single-build => all attempts in b0; 2-build/4-att => pair per build
        if nb == 2 and na == 4:
            b0a, b1a = atts[0:2], atts[2:4]
        else:
            b0a, b1a = atts, []
        tb0 = sum(int(v["tab"]) for _, v in b0a)
        tb1 = sum(int(v["tab"]) for _, v in b1a)
        bb0 = sum(int(v["best"]) for _, v in b0a)
        bb1 = sum(int(v["best"]) for _, v in b1a)
        fs.write(f"{nm}\t{len(b.stdout)}\t{nb}\t{na}\t{g.get('tab', '?')}\t"
                 f"{tb0}\t{tb1}\t{g.get('best', '?')}\t{bb0}\t{bb1}\t"
                 f"{g.get('rep', '?')}\t{g.get('slot', '?')}\t"
                 f"{g.get('ext_calls', '?')}\t{peq}\n")
    fs.close()
    print("WROTE st-sweep.tsv + st-*.sum", flush=True)


if __name__ == "__main__":
    sys.exit(main())