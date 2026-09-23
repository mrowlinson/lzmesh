#!/usr/bin/env python3
"""analyze.py — parse results.csv evidence lines, emit summary tables.
Own code. Reads only files in this dir.
"""
import csv, os, collections

HERE = os.path.dirname(os.path.abspath(__file__))
CSV = os.path.join(HERE, "results.csv")

def parse_line(line):
    d = {}
    for tok in line.split():
        if "=" in tok:
            k, v = tok.split("=", 1)
            d[k] = v
    return d

rows = list(csv.DictReader(open(CSV)))
print("rows=%d" % len(rows))

# index by (sel,iid,mode)
ev = {}
for r in rows:
    key = (r["sel"], int(r["iid"]), r["mode"])
    ev[key] = {"rc": r["rc"], "sig": r["sig"], "fsize": r["fsize"],
               "err": r["err"], "p": parse_line(r["line"]) if r["line"] and "=" in r["line"] else {}}

def get(sel, iid, mode):
    return ev.get(("0x%X" % sel, iid, mode))

SELECTORS = [0xE00, 0xE01, 0xE05, 0xE09]
INPUTS = list(range(12))

print("\n== scratch-size queries per selector (from iid=4 enc-null) ==")
for s in SELECTORS:
    e = get(s, 4, "enc-null")
    p = e["p"]
    print("sel=0x%X enc_need=%s dec_need=%s rc=%s" % (s, p.get("enc_need"), p.get("dec_need"), e["rc"]))

print("\n== Q1: NULL vs zero vs poison-aa vs poison-55 (encode) ==")
print("columns: ret_null/ret_zero/ret_aa/ret_55 | fnv equal? | cmp files identical?")
import subprocess
mismatch = 0
for s in SELECTORS:
    for i in INPUTS:
        ens = {}
        for m in ["enc-null", "enc-zero", "enc-poison-aa", "enc-poison-55"]:
            e = get(s, i, m)
            ens[m] = e
        rets = [ens[m]["p"].get("ret", "?") for m in ["enc-null", "enc-zero", "enc-poison-aa", "enc-poison-55"]]
        fnvs = [ens[m]["p"].get("out_fnv", "?") for m in ["enc-null", "enc-zero", "enc-poison-aa", "enc-poison-55"]]
        rcs = [ens[m]["rc"] for m in ["enc-null", "enc-zero", "enc-poison-aa", "enc-poison-55"]]
        fns = ["out/s%03X_i%02d_%s.bin" % (s, i, m) for m in ["enc-null", "enc-zero", "enc-poison-aa", "enc-poison-55"]]
        try:
            b = [open(os.path.join(HERE, f), "rb").read() for f in fns]
            ident = (b[0] == b[1] == b[2] == b[3])
        except OSError:
            ident = "NOFILE"
        same = (len(set(zip(rets, fnvs))) == 1)
        flag = "" if (same and ident is True and all(r == "0" for r in rcs)) else "  <-- CHECK"
        if flag: mismatch += 1
        print("s%03X i%02d rets=%s fnv_eq=%s bytes_ident=%s rcs=%s%s" % (
            s, i, "/".join(rets), len(set(fnvs)) == 1, ident, "/".join(map(str, rcs)), flag))
print("Q1 mismatches: %d/48" % mismatch)

print("\n== Q1b: decode NULL vs zero vs poison-aa (sel 0xE05) ==")
for i in INPUTS:
    ens = {}
    for m in ["dec-null", "dec-zero", "dec-poison-aa"]:
        ens[m] = get(0xE05, i, m)
    rets = [ens[m]["p"].get("ret", "?") for m in ["dec-null", "dec-zero", "dec-poison-aa"]]
    fnvs = [ens[m]["p"].get("out_fnv", "?") for m in ["dec-null", "dec-zero", "dec-poison-aa"]]
    ms = [ens[m]["p"].get("match_same", "?") for m in ["dec-null", "dec-zero", "dec-poison-aa"]]
    rcs = [str(ens[m]["rc"]) for m in ["dec-null", "dec-zero", "dec-poison-aa"]]
    print("i%02d rets=%s fnv_eq=%s match=%s rcs=%s" % (i, "/".join(rets), len(set(fnvs)) == 1, "/".join(ms), "/".join(rcs)))

print("\n== Q2: wrong-size encode scratch (half/double/onebyte/zeromalloc) ==")
print("ret=X match=M rc=R guard=G(+count) fnv_vs_null=(same/DIFF)")
for s in SELECTORS:
    for i in INPUTS:
        null_fnv = get(s, i, "enc-null")["p"].get("out_fnv")
        cells = []
        for m in ["enc-half", "enc-double", "enc-onebyte", "enc-zeromalloc"]:
            e = get(s, i, m)
            p = e["p"]
            ret = p.get("ret", "?") if p else "CRASH"
            mt = p.get("match_same", "?") if p else "?"
            g = p.get("guard_changed", "?") if p else "?"
            fnv = p.get("out_fnv", "?") if p else "?"
            vs = "same" if fnv == null_fnv and ret != "0" else ("DIFF" if ret not in ("?", "0", "CRASH") else ("ret0" if ret == "0" else "CRASH"))
            cells.append("%s:ret=%s/M=%s/rc=%s/g=%s/%s" % (m[4:], ret, mt, e["rc"], g, vs))
        # only print rows with anything other than all-clean-double? print all, compact
        print("s%03X i%02d | %s" % (s, i, " | ".join(cells)))

print("\n== Q2b: wrong-size decode scratch (sel 0xE05) ==")
for i in INPUTS:
    null_fnv = get(0xE05, i, "dec-null")["p"].get("out_fnv")
    cells = []
    for m in ["dec-half", "dec-double", "dec-onebyte"]:
        e = get(0xE05, i, m)
        p = e["p"]
        ret = p.get("ret", "?") if p else "CRASH"
        mt = p.get("match_same", "?") if p else "?"
        g = p.get("guard_changed", "?") if p else "?"
        cells.append("%s:ret=%s/M=%s/rc=%s/g=%s" % (m[4:], ret, mt, e["rc"], g))
    print("i%02d | %s" % (i, " | ".join(cells)))

print("\n== Q3: poison clobber (changed bytes / usable) encode correct-size ==")
for s in SELECTORS:
    for i in INPUTS:
        e = get(s, i, "enc-poison-aa")
        p = e["p"]
        z = get(s, i, "enc-zero")["p"]
        print("s%03X i%02d usable=%s aa_changed=%s aa_post=%s zero_changed=%s zero_post=%s guard=%s/%s" % (
            s, i, p.get("usable"), p.get("changed"), p.get("post_hex", "")[:16],
            z.get("changed"), z.get("post_hex", "")[:16], p.get("guard_changed"), z.get("guard_changed")))

print("\n== Q3b: poison clobber decode (sel 0xE05) ==")
for i in INPUTS:
    e = get(0xE05, i, "dec-poison-aa")["p"]
    z = get(0xE05, i, "dec-zero")["p"]
    print("i%02d usable=%s aa_changed=%s zero_changed=%s guard=%s/%s" % (
        i, e.get("usable"), e.get("changed"), z.get("changed"), e.get("guard_changed"), z.get("guard_changed")))

print("\n== cross-selector decode check (enc with sel S, decode with same vs 0xE05) ==")
for s in SELECTORS:
    for i in INPUTS:
        p = get(s, i, "enc-null")["p"]
        print("s%03X i%02d match_same=%s match_x05=%s ret=%s" % (s, i, p.get("match_same"), p.get("match_x05"), p.get("ret")))
