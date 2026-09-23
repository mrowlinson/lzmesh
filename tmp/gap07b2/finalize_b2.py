#!/usr/bin/env python3
"""finalize_b2 — resume close-out (own code). Recomputes aggregates incl 6
finished cells, patches RUNLOG.md sections + specials, patches RESULTS.json.
Does NOT touch finished cells' enc/dump artifacts. Read-only except:
RUNLOG.md (6 SUM{} + 4 specials lines), RESULTS.json (6 cells + specials)."""
import json
import os

G = os.path.dirname(os.path.abspath(__file__))
PLAN = ["v01", "v02", "v03", "run16", "run21", "run22", "run23", "run100",
        "run1000", "v08", "v14", "v15", "v16", "v17", "v18", "v18b", "v19",
        "v20", "v21", "v22", "v23", "v24p", "v24px", "v30a", "v30b8",
        "v30b9", "v31"] + ["h%02d" % i for i in range(1, 25)] + \
    ["v10-e00", "v10-e01", "v10-e05", "v10-e09"]
SIX = ["v14", "v15", "v16", "v31", "h13", "h16"]


def parse_kv(line):
    d = {}
    for tok in line.split()[1:]:
        if "=" in tok:
            k, v = tok.split("=", 1)
            d[k] = v
    return d


# --- gather per-cell dump state from logs (finished + fresh 6) ---
state = {}
for cid in PLAN:
    sumd, blks, huffs, lasts, fails, rej = {}, [], [], [], [], None
    for ln in open(G + "/logs/%s.dump.log" % cid):
        if ln.startswith("SUM "):
            sumd = parse_kv(ln)
        elif ln.startswith("BLK "):
            blks.append(parse_kv(ln))
        elif ln.startswith("HUFF "):
            huffs.append(parse_kv(ln))
        elif ln.startswith("LAST "):
            lasts.append(parse_kv(ln))
        elif ln.startswith("FAIL "):
            fails.append(ln.strip())
        elif ln.startswith("REJECT"):
            rej = ln.strip()
    state[cid] = {"sum": sumd, "blks": blks, "huffs": huffs,
                  "lasts": lasts, "fails": fails, "rej": rej}

# --- aggregates (same formulas as run_cells.py) ---
nrows = nlen2 = nbad = ndist = nbaddist = 0
dmax = 0
for cid in PLAN:
    t = G + "/dumps/%s.tok" % cid
    assert os.path.exists(t), cid
    for ln in open(t):
        p = ln.split()
        if len(p) != 9:
            continue
        nrows += 1
        mlen = int(p[7])
        d = int(p[8])
        if mlen < 2:
            nbad += 1
        if mlen == 2:
            nlen2 += 1
        if d > 0:
            ndist += 1
            dmax = max(dmax, d)
            v = d + 7
            sb = v.bit_length() - 1 - 3
            low3 = v & 7
            suf = (v >> 3) ^ (1 << sb) if sb >= 0 else 0
            if (8 << sb) + low3 + 8 * suf - 7 != d or sb < 0:
                nbaddist += 1
        else:
            nbaddist += 1
agg_tok = (nrows, nbad, nlen2, ndist, nbaddist, dmax)
lasts = []
nhuff = nfail = ib_bad = 0
metamax = 0
for cid in PLAN:
    d = state[cid]
    lasts += d["lasts"]
    nfail += len(d["fails"])
    for h in d["huffs"]:
        nhuff += 1
        metamax = max(metamax, int(h["meta_max"]))
    for bb in d["blks"]:
        if bb.get("ib", "-") != "-":
            ib = int(bb["ib"])
            if not (1 <= ib <= 23):
                ib_bad += 1
term = sum(1 for L in lasts
           if L["new"] == "0" and L["rep"] == "0" and L["mlen"] == "2")
agg_last = (len(lasts), term)
agg_huff = (nhuff, metamax, nfail, ib_bad)
mokfail = [c for c in PLAN if state[c]["sum"].get("mok-r") != "1"]
print("agg_tok:", agg_tok)
print("agg_last:", agg_last)
print("agg_huff:", agg_huff)
print("mokfail:", (mokfail, []))
assert not mokfail, mokfail

# --- patch RUNLOG.md: 6 cells + specials ---
rl = open(G + "/RUNLOG.md").read().split("\n")
out = []
i = 0
patched = set()
while i < len(rl):
    ln = rl[i]
    if ln.startswith("## ") and ln[3:].split(" ")[0] in SIX and \
            ln[3:].split(" ")[0] == ln[3:].split(" sel=")[0]:
        cid = ln[3:].split(" ")[0]
        out.append(ln)  # ## line
        out.append(rl[i + 1])  # HD
        out.append(rl[i + 2])  # DEC
        assert rl[i + 3] == "SUM {}", (cid, rl[i + 3])
        d = state[cid]
        out.append("SUM %s" % d["sum"])
        for bb in d["blks"]:
            out.append("BLK %s" % bb)
        for hh in d["huffs"]:
            out.append("HUFF %s" % hh)
        for L in d["lasts"]:
            out.append("LAST %s" % L)
        for fl in d["fails"]:
            out.append(fl)
        if d["rej"]:
            out.append(d["rej"])
        patched.add(cid)
        i += 4
        continue
    if ln.startswith("- agg_tok:"):
        out.append("- agg_tok: %s" % (agg_tok,))
        i += 1
        continue
    if ln.startswith("- agg_last:"):
        out.append("- agg_last: %s" % (agg_last,))
        i += 1
        continue
    if ln.startswith("- agg_huff:"):
        out.append("- agg_huff: %s" % (agg_huff,))
        i += 1
        continue
    if ln.startswith("- mokfail:"):
        out.append("- mokfail: %s" % ((mokfail, []),))
        i += 1
        continue
    out.append(ln)
    i += 1
assert patched == set(SIX), patched
open(G + "/RUNLOG.md", "w").write("\n".join(out))
print("RUNLOG patched:", sorted(patched))

# --- patch RESULTS.json ---
J = json.load(open(G + "/RESULTS.json"))
for cid in SIX:
    d = state[cid]
    J["cells"][cid] = {"e": J["cells"][cid]["e"],
                       "hd": J["cells"][cid]["hd"],
                       "moka": J["cells"][cid]["moka"],
                       "sum": d["sum"],
                       "fails": d["fails"],
                       "rej": d["rej"],
                       "blks": d["blks"],
                       "huffs": d["huffs"],
                       "lasts": d["lasts"]}
J["specials"]["agg_tok"] = str(agg_tok)
J["specials"]["agg_last"] = str(agg_last)
J["specials"]["agg_huff"] = str(agg_huff)
J["specials"]["mokfail"] = str((mokfail, []))
json.dump(J, open(G + "/RESULTS.json", "w"), indent=1)
print("RESULTS.json patched")
