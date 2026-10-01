#!/usr/bin/env python3
"""p22-memo A2: L9 store-path census (text-256k e09, counts-only)."""
import os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
CLI = os.path.join(WT, "port", "port_cli")
PROBE = os.path.join(HERE, "q4probe")
CORPUS = os.path.join(WT, "port", "bench", "corpus")


def run(cmd, data, env=None):
    e = dict(os.environ)
    if env:
        e.update(env)
    return subprocess.run(cmd, input=data, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, env=e)


def period_body(p, n=262144):
    unit = bytes(i & 0xFF for i in range(p))
    return (unit * ((n // p) + 1))[:n]


SITES = ["pos0init", "lazypre", "n2lit", "peek", "skipwalk", "takemA",
         "takemB", "drain-pm"]


def main():
    text = open(os.path.join(CORPUS, "text-256k.bin"), "rb").read()
    assert len(text) == 262144
    for nm, d in [("text", text), ("p64", period_body(64)),
                  ("p128", period_body(128)), ("zeros1k", bytes(1000))]:
        a = run([CLI, "enc", "e09"], d)
        b = run([PROBE, "enc", "e09"], d)
        assert a.returncode == 0 and b.returncode == 0, nm
        assert a.stdout == b.stdout, f"ENC DIVERGE {nm}"
        c = run([PROBE, "dec", "e09"], a.stdout)
        assert c.returncode == 0 and c.stdout == d, f"DEC FAIL {nm}"
    print("IDENTITY q4probe==port_cli enc+dec 4/4 OK", flush=True)

    sm = os.path.join(HERE, "q4-text.sum")
    if os.path.exists(sm):
        os.remove(sm)
    b = run([PROBE, "enc", "e09"], text, env={"LZMESH_Q4": sm})
    assert b.returncode == 0 and len(b.stdout) == 79169
    g = {}
    for line in open(sm):
        c = line.split()
        g[c[0]] = int(c[1])
    dc = [g[f"dcall{i}"] for i in range(8)]
    print("Q1 direct-calls " + " ".join(f"{s}={v}" for s, v in
                                        zip(SITES, dc))
          + f" total={sum(dc)}", flush=True)
    print(f"Q1 h3eval={g['h3e']} overwrite={g['h3ow']} "
          f"redirect={g['h3redir']} other={g['h3other']} "
          f"h2={g['dh2']} h1mirror={g['dh1']}", flush=True)
    print(f"Q2 spancalls={g['spanc']} posbodies={g['spanb']} "
          f"runcont={g['spanrun']} s3eval={g['s3e']} s3store={g['s3store']} "
          f"s3rule={g['s3rule']} s2eval={g['s2e']} s2store={g['s2store']} "
          f"s2skip={g['s2skip']} s1store={g['s1store']}", flush=True)
    print(f"Q2 end1eval={g['end1e']} end1skip={g['end1s']} legA={g['legA']} "
          f"legB={g['legB']} legBtm={g['legBtm']} legBot={g['legBot']} "
          f"skd={g['skd']} sf3={g['sf3']} sns={g['sns']} stc={g['stc']} "
          f"sf3rec={g['sf3rec']}", flush=True)
    print(f"Q3 dkd={g['dkd']} df3={g['df3']} dns={g['dns']} dtc={g['dtc']}",
          flush=True)
    print(f"Q4 h1pass={g['h1pass']} (h1={g['h1pass_h1']} h2={g['h1pass_h2']} "
          f"none={g['h1pass_no']}) h1win={g['h1win']} (h1={g['h1win_h1']} "
          f"h2={g['h1win_h2']} none={g['h1win_no']})", flush=True)
    print(f"Q5 f3eval={g['f3e']} f3store={g['f3store']} fzero={g['fzero']} "
          f"fkd={g['fkd']} ff3={g['ff3']} fns={g['fns']} ftc={g['ftc']} "
          f"f2eval={g['f2e']} f2store={g['f2store']} f1store={g['f1store']}",
          flush=True)
    print(f"Q5 k2eval={g['k2e']} k2store={g['k2store']} "
          f"k1store={g['k1store']} win2={g['win2']} g6={g['g6']} "
          f"g6b={g['g6b']}", flush=True)
    # cross-checks
    assert g["h3e"] == g["h3ow"] + g["h3redir"] + g["h3other"], "h3 split"
    assert g["s3e"] == sum(dc) * 0 + g["s3e"]  # placeholder no-op
    # h1pass vs filed q1pos legs==1 over qslot rows
    hdr = open(os.path.join(WT, "tmp", "p21memo",
                            "q1pos-text.tsv")).readline().split()
    ix = {k: i for i, k in enumerate(hdr)}
    n1 = 0
    for line in open(os.path.join(WT, "tmp", "p21memo",
                                  "q1pos-text.tsv")).readlines()[1:]:
        c = [int(x) for x in line.split()]
        if c[ix["qslot"]] and c[ix["legs"]] == 1:
            n1 += 1
    print(f"XCHECK h1pass={g['h1pass']} vs q1pos-legs1={n1} "
          f"{'EXACT' if g['h1pass']==n1 else 'MISMATCH'}", flush=True)
    assert g["h1pass_no"] == 0 and g["h1win_no"] == 0, "tag integrity"
    print("XCHECK tag-integrity none==0 EXACT (all writers covered)",
          flush=True)
    print("WROTE q4-text.sum", flush=True)


if __name__ == "__main__":
    sys.exit(main())
