#!/usr/bin/env python3
"""p25-diet independent DIV re-derivation (own knob, own byte compares).

Cells: memo pin lists used ONLY as the cell-name roster; every verdict below
is re-derived with diet_cli (independent NOPEEK knob) vs diet_base_cli.
Checks per cell (all e09):
  1. knob-off identity: diet_cli (no env) == diet_base_cli (must be IDENT)
  2. full NOPEEK: LZMESH_P25D_NOPEEK=1 vs base -> IDENT/DIV
  3. NC: LZMESH_P25D_NC=1 vs base -> IDENT/DIV
  4. CW: LZMESH_P25D_CW=1 vs base -> IDENT/DIV
  5. roundtrip: dec(base)==dec(nopeek)==input on DIV cells (real re-encode,
     not corruption)
Plus: canonical text-256k.bin + mixed-128k full-NOPEEK verdict.
Compares our verdicts vs memo roster columns; prints agreement table.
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
MEMO = os.path.join(MAIN, "tmp", "wt-p25-memo", "tmp", "p25memo")
DIV_TSV = os.path.join(MEMO, "pins-peek-div.tsv")
RD_TSV = os.path.join(MEMO, "pins-peek-rd.tsv")


def run(cmd, data, env=None, timeout=120):
    e = dict(os.environ)
    if env:
        e.update(env)
    try:
        p = subprocess.run(cmd, input=data, stdout=subprocess.PIPE,
                           stderr=subprocess.PIPE, timeout=timeout, env=e)
    except subprocess.TimeoutExpired:
        return ("timeout", b"")
    if p.returncode == 0:
        return ("ok", p.stdout)
    return (f"rc{p.returncode}", p.stderr[:200])


def load_roster(path):
    rows = []
    with open(path) as f:
        hdr = f.readline().split()
        icol = {h: i for i, h in enumerate(hdr)}
        for ln in f:
            g = ln.rstrip("\n").split("\t")
            rows.append({h: g[icol[h]] for h in icol})
    return rows


def cell_input(cell, cache):
    # cell = input_id + "-" + selhex; input_id = s<seed>-...
    selhex = cell.rsplit("-", 1)[1]
    iid = cell[: -(len(selhex) + 1)]
    seed = int(iid.split("-")[0][1:])
    if seed not in cache:
        d = {}
        for i, b in battery.corpus_for_seed(seed, "full"):
            d[i] = b
        cache[seed] = d
    return iid, cache[seed][iid], selhex


def main():
    div_rows = load_roster(DIV_TSV)
    rd_rows = load_roster(RD_TSV)
    div_cells = {r["cell"] for r in div_rows}
    print(f"roster: div={len(div_rows)} readers={len(rd_rows)}", flush=True)
    assert len(div_rows) == 399, f"div roster x{len(div_rows)}"
    assert len(rd_rows) == 624, f"reader roster x{len(rd_rows)}"
    benign = [r for r in rd_rows if r["cell"] not in div_cells]
    print(f"benign readers (rd>0, memo-IDENT): {len(benign)}", flush=True)
    assert len(benign) == 225, f"benign x{len(benign)}"

    cache = {}
    out_path = os.path.join(HERE, "rederive.tsv")
    agree = {"full": 0, "nc": 0, "cw": 0}
    mismatch = []
    knoboff_split = 0
    rt_fail = 0
    n_div_full = n_div_nc = n_div_cw = 0
    benign_div = 0

    with open(out_path, "w") as fh:
        fh.write("cell\tmemo_full\tmemo_nc\tmemo_cw\t"
                 "mine_full\tmine_nc\tmine_cw\tknoboff\trt\n")
        for r in rd_rows:
            cell = r["cell"]
            iid, data, selhex = cell_input(cell, cache)
            assert selhex == "e09", cell
            sb, ob = run([BASE, "enc", selhex], data)
            sk, ok = run([DIET, "enc", selhex], data)
            assert sb == "ok" and sk == "ok", f"{cell} base/knoff {sb}/{sk}"
            koff = "IDENT" if ok == ob else "SPLIT"
            if koff != "IDENT":
                knoboff_split += 1
            sn, on = run([DIET, "enc", selhex], data,
                         env={"LZMESH_P25D_NOPEEK": "1"})
            su, ou = run([DIET, "enc", selhex], data,
                         env={"LZMESH_P25D_NC": "1"})
            sc, oc = run([DIET, "enc", selhex], data,
                         env={"LZMESH_P25D_CW": "1"})
            assert sn == "ok" and su == "ok" and sc == "ok", cell
            mf = "DIV" if on != ob else "IDENT"
            mn = "DIV" if ou != ob else "IDENT"
            mc = "DIV" if oc != ob else "IDENT"
            rt = "NA"
            if mf == "DIV":
                n_div_full += 1
                db, xb = run([BASE, "dec", selhex], ob)
                dn, xn = run([BASE, "dec", selhex], on)
                rt = "OK" if (db == "ok" and dn == "ok"
                              and xb == data and xn == data) else "FAIL"
                if rt != "OK":
                    rt_fail += 1
            if mn == "DIV":
                n_div_nc += 1
            if mc == "DIV":
                n_div_cw += 1
            if cell not in div_cells and mf == "DIV":
                benign_div += 1
            # memo columns: nopeek/cw/nc
            for k, memo_v, mine_v in (("full", r["nopeek"], mf),
                                      ("nc", r["nc"], mn),
                                      ("cw", r["cw"], mc)):
                if memo_v == mine_v:
                    agree[k] += 1
                else:
                    mismatch.append((cell, k, memo_v, mine_v))
            fh.write(f"{cell}\t{r['nopeek']}\t{r['nc']}\t{r['cw']}\t"
                     f"{mf}\t{mn}\t{mc}\t{koff}\t{rt}\n")

    print(f"mine: full-DIV={n_div_full} nc-DIV={n_div_nc} cw-DIV={n_div_cw}",
          flush=True)
    print(f"memo: full-DIV=399 nc-DIV=381 cw-DIV=126", flush=True)
    print(f"agree: full={agree['full']}/624 nc={agree['nc']}/624 "
          f"cw={agree['cw']}/624", flush=True)
    print(f"knoboff-SPLIT={knoboff_split} roundtrip-FAIL={rt_fail} "
          f"benign-DIV={benign_div}", flush=True)
    for m in mismatch[:20]:
        print(f"MISMATCH {m}", flush=True)

    # Canonical pair: text-256k (expect DIV: 19 live) + mixed-128k.
    for name in ("text-256k.bin", "mixed-128k.bin"):
        for root in (os.path.join(WT, "tmp", "p20ratio"),
                     os.path.join(MAIN, "tmp", "p20ratio")):
            p = os.path.join(root, name)
            if os.path.exists(p):
                break
        if not os.path.exists(p):
            print(f"canon {name}: MISSING", flush=True)
            continue
        data = open(p, "rb").read()
        sb, ob = run([BASE, "enc", "e09"], data)
        sn, on = run([DIET, "enc", "e09"], data,
                     env={"LZMESH_P25D_NOPEEK": "1"})
        v = "DIV" if on != ob else "IDENT"
        print(f"canon {name}: n={len(data)} out={len(ob)} full-NOPEEK={v}",
              flush=True)
    print(f"wrote {out_path}", flush=True)


if __name__ == "__main__":
    sys.exit(main())
