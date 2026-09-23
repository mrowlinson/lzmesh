#!/usr/bin/env python3
"""run_diff.py — (b) L9-vs-L5 hunt + (c) rand/text anatomy + (f) selector shapes."""
import os, sys, subprocess, hashlib, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from walk import walk
ROOT = os.path.dirname(os.path.abspath(__file__))
EP = os.path.join(ROOT, "ep"); IN = os.path.join(ROOT, "inputs")
OUT = os.path.join(ROOT, "out"); LOG = os.path.join(ROOT, "logs")

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

def run_ep(sel, inp, outn, trials=5):
    cmd = [EP, sel, os.path.join(IN, inp), os.path.join(OUT, outn), str(trials), "0"]
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    d = {}
    for line in p.stdout.splitlines():
        if "=" in line and not line.startswith(" "):
            k, v = line.split("=", 1); d[k.strip()] = v.strip()
    d["sha"] = sha(os.path.join(OUT, outn))
    try:
        data = open(os.path.join(OUT, outn), "rb").read()
        blocks, ok, msg = walk(data)
        d["nblocks"] = len(blocks); d["walk_ok"] = ok
        d["shapes"] = ";".join(
            (f"R{b['ds']}" if b["tag"] == 0 else
             f"C(ds{b['ds']}/bl{b['blen']}/f{b.get('flags',-1):04x}/t{b.get('tok')}/n{b.get('lenc')}/l{b.get('litc')}/d{b.get('distc')})")
            for b in blocks[:20])
    except Exception as e:
        d["nblocks"] = -1; d["shapes"] = f"ERR {e}"
    d["_raw"] = p.stdout + p.stderr
    return d

HUNT = ["hunt_textwords_64K.bin", "hunt_textwords_256K.bin", "hunt_code_64K.bin",
        "hunt_code_256K.bin", "hunt_sparse_256K.bin", "hunt_sparse_1M.bin"] + \
       [f"hunt_alpha{a}_64K.bin" for a in [2,4,8,16,32,64,128,256]] + \
       [f"hunt_mixed256K_s{s}.bin" for s in [1,2,3,4,5]]
print("=== (b) HUNT E05vE09 + E01vE05 ===", flush=True)
rows = []
for inp in HUNT:
    r1 = run_ep("0xE01", inp, f"hunt_E01_{inp}", 5)
    r5 = run_ep("0xE05", inp, f"hunt_E05_{inp}", 5)
    r9 = run_ep("0xE09", inp, f"hunt_E09_{inp}", 5)
    i59 = (r5["sha"] == r9["sha"]); i15 = (r1["sha"] == r5["sha"])
    try: trat59 = int(r9["enc_ns_min"]) / max(1, int(r5["enc_ns_min"]))
    except Exception: trat59 = -1
    try: trat15 = int(r5["enc_ns_min"]) / max(1, int(r1["enc_ns_min"]))
    except Exception: trat15 = -1
    row = {"input": inp,
           "e01_out": r1["out"], "e05_out": r5["out"], "e09_out": r9["out"],
           "e01_sha": r1["sha"][:16], "e05_sha": r5["sha"][:16], "e09_sha": r9["sha"][:16],
           "ident59": i59, "ident15": i15,
           "e01_min": r1["enc_ns_min"], "e05_min": r5["enc_ns_min"], "e09_min": r9["enc_ns_min"],
           "trat59": f"{trat59:.2f}", "trat15": f"{trat15:.2f}",
           "nb1": r1["nblocks"], "nb5": r5["nblocks"], "nb9": r9["nblocks"]}
    rows.append(row)
    with open(os.path.join(LOG, "hunt.log"), "a") as f:
        f.write(f"### {inp}\nE01 {r1}\nE05 {r5}\nE09 {r9}\n")
    print(f"{inp}: E01 {r1['out']} E05 {r5['out']} E09 {r9['out']} i59={i59} i15={i15} t59={trat59:.2f}x t51={trat15:.2f}x nb={r1['nblocks']}/{r5['nblocks']}/{r9['nblocks']}", flush=True)
    if not i59:
        print(f"  !! DIFF59 shapes:\n  E05 {r5['shapes']}\n  E09 {r9['shapes']}", flush=True)
    if not i15:
        print(f"  -- diff15 shapes:\n  E01 {r1['shapes'][:400]}\n  E05 {r5['shapes'][:400]}", flush=True)
with open(os.path.join(ROOT, "hunt.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

print("=== (c2) RAND/TEXT sweeps ===", flush=True)
rows2 = []
for sel in ["0xE00", "0xE01", "0xE05", "0xE09"]:
    for kb in [1, 4, 16, 64, 256, 1024, 4096, 8192]:
        for fam, pre in (("rand", "sweepR"), ("text", "sweepT")):
            inp = f"{pre}_{kb}K_{fam}.bin"
            n = kb * 1024
            t = 7 if n <= 65536 else (5 if n <= 1048576 else 3)
            d = run_ep(sel, inp, f"rx_{sel.replace('0x','')}_{inp}", t)
            try: perB = int(d["enc_ns_min"]) / n
            except Exception: perB = -1
            row = {"sel": sel, "input": inp, "in": n, "out": d["out"], "sha": d["sha"][:16],
                   "min": d["enc_ns_min"], "med": d["enc_ns_med"], "perB": f"{perB:.3f}",
                   "nb": d["nblocks"]}
            rows2.append(row)
            with open(os.path.join(LOG, "sweeprx.log"), "a") as f:
                f.write(f"### {sel} {inp} {d}\n")
            print(f"{sel} {inp}: out={d['out']} min={d['enc_ns_min']} perB={perB:.3f} nb={d['nblocks']}", flush=True)
with open(os.path.join(ROOT, "sweeprx.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows2[0].keys())); w.writeheader(); w.writerows(rows2)
print("DIFF+SWEEP DONE", flush=True)
