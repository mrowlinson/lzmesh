#!/usr/bin/env python3
"""q1edge: dissect edge cells (DIV&served==0, BEN&served>0).

Per cell: NOPEEK byte re-verify, base-vs-nopeek take first-diff,
all wins at served/first-diff takes, duel records. Usage: q1edge.py <ids>.
"""
import os
import sys
import tempfile

import sweep
import drill

HERE = os.path.dirname(os.path.abspath(__file__))


def takes_of(probe_args, data, sel, env_extra):
    d = tempfile.mkdtemp(prefix="q1edge-")
    enc = os.path.join(d, "e.bin")
    dmp = os.path.join(d, "d.tsv")
    env = dict(env_extra)
    st, ob = sweep.run([sweep.PROBE, "enc", sel], data, env=env or None,
                       timeout=300)
    assert st == "ok", (st, ob[:100] if isinstance(ob, bytes) else ob)
    open(enc, "wb").write(ob)
    sd, od = sweep.run([sweep.PROBE, "dec", sel], ob,
                       env={"LZMESH_DUMP": dmp}, timeout=300)
    assert sd == "ok" and od == data
    return ob, sweep.parse_takes(dmp)


def main():
    sweep.build_aux()
    cells = [ln.strip() for ln in open(sys.argv[1]) if ln.strip()]
    for tag in cells:
        data, sel = drill.cell_input(tag)
        sc, oc = sweep.run([sweep.CLI, "enc", sel], data, timeout=300)
        ob, tb = takes_of(None, data, sel, {})
        on, tn = takes_of(None, data, sel, {"LZMESH_P25_NOPEEK": "1"})
        print(f"== {tag} n={len(data)} cli==probe={oc == ob} "
              f"nopeek={'IDENT' if ob == on else 'DIV'} "
              f"out={len(ob)}/{len(on)} takes={len(tb)}/{len(tn)}")
        fd = next((i for i, (a, b) in enumerate(zip(tb, tn)) if a != b),
                  None if len(tb) == len(tn) else min(len(tb), len(tn)))
        if fd is None:
            print("  takes IDENT")
        else:
            print(f"  first-diff take#{fd}: base={tb[fd] if fd < len(tb) else '-'} "
                  f"nopeek={tn[fd] if fd < len(tn) else '-'}")
            lo = max(0, fd - 1)
            for i in range(lo, min(fd + 3, max(len(tb), len(tn)))):
                print(f"    [{i}] base={tb[i] if i < len(tb) else '-'} "
                      f"nopeek={tn[i] if i < len(tn) else '-'}")
        # wins at served/first-diff takes (base PROV)
        d = tempfile.mkdtemp(prefix="q1edge-")
        prv = os.path.join(d, "p.tsv")
        sb, _ = sweep.run([sweep.PROBE, "enc", sel], data,
                          env={"LZMESH_PROV": prv}, timeout=300)
        assert sb == "ok"
        wins, _ = drill.parse_wins(prv)
        dd, _, _ = drill.parse_duel(prv)
        import csv
        mine = [r for r in
                csv.DictReader(open(f"{HERE}/q1served.tsv"), delimiter="\t")
                if r["tag"] == tag]
        for r in mine:
            m = int(r["m"])
            hh = r['hh']
            print(f"  served m={m} take={r['take']} dist={r['dist']} "
                  f"sel={r['sel']} leg={r['leg']} q={r['q']} "
                  f"wlen={r['wlen']} wdist={r['wdist']} kind={r['kind']} "
                  f"duel(pos={r['pos']} r0h={r['r0h']} hh={hh} "
                  f"chal={r['chal']} cis={r['cis']} cdist={r['cdist']})")
            for w in wins.get(m, []):
                print(f"    win leg={w[0]} cls={w[1]} q={w[2]} len={w[3]} "
                      f"dist={w[4]} relax={w[5]}")
        if fd is not None and not mine:
            m0 = tb[fd][0] if fd < len(tb) else tn[fd][0]
            for m in sorted(set([w for w in wins
                                 if abs(w - m0) <= 2])):
                for w in wins.get(m, []):
                    rr = dd.get(w[2], None)
                    print(f"  win@{m} leg={w[0]} cls={w[1]} q={w[2]} "
                          f"len={w[3]} dist={w[4]} relax={w[5]} duel={rr}")


if __name__ == "__main__":
    main()
