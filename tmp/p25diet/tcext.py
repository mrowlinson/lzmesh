#!/usr/bin/env python3
"""p25-diet TCEXT test: is the TC-residual (near-rep peeks) trimmable?

LZMESH_P25D_TCEXT=1 extends stock's far-only TC skip (cdist>19) to ALL
rep-win peeks (any cdist). Predict (memo: near-rep r0win peeks serve takes
in s24/s35/s66/s70): DIV on those 4 cells at minimum -> TC boundary exactly
right, residual untrimmable by duel outcome. Runs the 624-reader roster.
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, "..", ".."))
MAIN = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, os.path.join(WT, "port", "tests", "battery"))
import battery  # noqa: E402

BASE = os.path.join(HERE, "diet_base_cli")
DIET = os.path.join(HERE, "diet_cli")
RD_TSV = os.path.join(MAIN, "tmp", "wt-p25-memo", "tmp", "p25memo",
                      "pins-peek-rd.tsv")
NAMED = {"s24-n49-alphabet-e09", "s35-n513-alphabet-e09",
         "s66-n128-alphabet-e09", "s70-n64-alphabet-e09"}


def run(cmd, data, env=None, timeout=120):
    e = dict(os.environ)
    if env:
        e.update(env)
    p = subprocess.run(cmd, input=data, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE, timeout=timeout, env=e)
    return ("ok", p.stdout) if p.returncode == 0 else ("rc", b"")


def main():
    cells = [ln.split("\t")[0] for ln in open(RD_TSV).read().splitlines()[1:]]
    assert len(cells) == 624
    cache = {}
    divs = []
    named_v = {}
    for cell in cells:
        selhex = cell.rsplit("-", 1)[1]
        iid = cell[: -(len(selhex) + 1)]
        seed = int(iid.split("-")[0][1:])
        if seed not in cache:
            cache[seed] = dict(battery.corpus_for_seed(seed, "full"))
        data = cache[seed][iid]
        sb, ob = run([BASE, "enc", selhex], data)
        st, ot = run([DIET, "enc", selhex], data,
                     env={"LZMESH_P25D_TCEXT": "1"})
        assert sb == "ok" and st == "ok", cell
        v = "DIV" if ot != ob else "IDENT"
        if v == "DIV":
            divs.append(cell)
        if cell in NAMED:
            named_v[cell] = v
    print(f"TCEXT over 624 readers: DIV={len(divs)}", flush=True)
    for c in sorted(NAMED):
        print(f"  named {c}: {named_v.get(c, 'NOT-IN-ROSTER')}", flush=True)
    print(f"  all-4-named-DIV: "
          f"{all(named_v.get(c) == 'DIV' for c in NAMED)}", flush=True)
    with open(os.path.join(HERE, "tcext.tsv"), "w") as fh:
        fh.write("cell\ttcext\n")
        for c in cells:
            fh.write(f"{c}\t{'DIV' if c in divs else 'IDENT'}\n")
    for c in divs[:30]:
        print(f"  DIV {c}", flush=True)


if __name__ == "__main__":
    sys.exit(main())
