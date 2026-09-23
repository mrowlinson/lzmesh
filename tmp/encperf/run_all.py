#!/usr/bin/env python3
"""run_all.py — exhaustive encode-perf grids (a)-(f). Writes out/, logs/, ENCPERF.md."""
import os, sys, subprocess, hashlib, csv, time, json, struct
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from walk import walk

ROOT = os.path.dirname(os.path.abspath(__file__))
EP = os.path.join(ROOT, "ep")
IN = os.path.join(ROOT, "inputs")
OUT = os.path.join(ROOT, "out")
LOG = os.path.join(ROOT, "logs")
os.makedirs(OUT, exist_ok=True)
os.makedirs(LOG, exist_ok=True)

def sha_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()

def run_ep(sel_hex, in_name, out_name, trials=5, sample=0, timeout=180):
    in_path = os.path.join(IN, in_name)
    out_path = os.path.join(OUT, out_name)
    cmd = [EP, sel_hex, in_path, out_path, str(trials), str(sample)]
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    raw = (p.stdout or "") + (p.stderr or "")
    # parse key=value from stdout
    d = {}
    for line in (p.stdout or "").splitlines():
        if "=" in line and not line.startswith(" "):
            k, v = line.split("=", 1)
            d[k.strip()] = v.strip()
    # attach sha + walk if output exists
    try:
        d["sha"] = sha_of(out_path)
        d["out_path"] = out_path
    except Exception as e:
        d["sha"] = "ERR"
    try:
        data = open(out_path, "rb").read()
        blocks, ok, msg = walk(data) if len(data) else ([], False, "empty")
        d["walk_ok"] = str(ok)
        d["walk_msg"] = msg
        d["nblocks"] = str(len(blocks))
        # compact footer summary
        parts = []
        for b in blocks[:40]:
            if b["tag"] == 0:
                parts.append(f"R{b['ds']}")
            else:
                parts.append(f"C(ds{b['ds']}/bl{b['blen']}/f{b.get('flags',-1):04x}/t{b.get('tok','?')}n{b.get('lenc','?')}l{b.get('litc','?')}d{b.get('distc','?')})")
        if len(blocks) > 40:
            parts.append(f"+{len(blocks)-40}more")
        d["walk_shapes"] = "|".join(parts) if parts else "-"
        d["blocks_json"] = json.dumps(blocks[:200])
    except Exception as e:
        d["walk_ok"] = "ERR"
        d["walk_shapes"] = f"ERR {e}"
    d["_raw"] = raw
    d["_rc"] = str(p.returncode)
    return d

def log_append(fname, text):
    with open(os.path.join(LOG, fname), "a") as f:
        f.write(text)

STD6 = ["std_empty.bin", "std_1B.bin", "std_100B_text.bin", "std_4K_rand.bin", "std_64K_zeros.bin", "std_1M_mixed.bin"]
SELS16 = [f"0xE{i:02X}" for i in range(16)]
VALID = ["0xE00", "0xE01", "0xE05", "0xE09"]

def trials_for(in_name):
    if in_name in ("std_empty.bin", "std_1B.bin", "std_100B_text.bin", "std_4K_rand.bin"):
        return 11
    if in_name in ("std_64K_zeros.bin",):
        return 7
    return 5

print("=== (a) LEVEL CENSUS L0..L15 x 6 std ===", flush=True)
census_rows = []
for sel in SELS16:
    for inp in STD6:
        t = trials_for(inp)
        tag = f"census_{sel.replace('0x','')}_{inp.replace('.bin','')}"
        d = run_ep(sel, inp, tag + ".bin", trials=t, sample=0)
        outb = d.get("out", "?")
        valid = "VALID" if d.get("out", "0") not in ("0", "?", "") else "INVALID"
        row = {"sel": sel, "input": inp, "trials": t, "out": outb,
               "sha": d.get("sha", "?")[:16], "sha_full": d.get("sha", "?"),
               "min": d.get("enc_ns_min", "?"), "med": d.get("enc_ns_med", "?"),
               "mean": d.get("enc_ns_mean", "?"), "rt": d.get("roundtrip", "?"),
               "es": d.get("enc_scratch", "?"), "ds_": d.get("dec_scratch", "?"),
               "nblocks": d.get("nblocks", "?"), "shapes": d.get("walk_shapes", "?"),
               "verdict": valid}
        census_rows.append(row)
        log_append("census.log", f"### {sel} {inp} {d}\n{d.get('_raw','')}\n")
        print(f"{sel} {inp}: out={outb} sha={row['sha']} min={row['min']} med={row['med']} {valid} nb={row['nblocks']}", flush=True)

with open(os.path.join(ROOT, "census.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(census_rows[0].keys()))
    w.writeheader(); w.writerows(census_rows)

print("=== (c) TIME ANATOMY sweep 1K..8M x valid ===", flush=True)
SWEEP = [f"sweep_{k}K_mixed.bin" for k in [1,2,4,8,16,32,64,128,256,512,1024,2048,4096,8192]]
anat_rows = []
for sel in VALID:
    for inp in SWEEP:
        n = int(inp.split("_")[1].replace("K","")) * 1024
        t = 7 if n <= 65536 else (5 if n <= 1048576 else 3)
        tag = f"anat_{sel.replace('0x','')}_{inp.replace('.bin','')}"
        d = run_ep(sel, inp, tag + ".bin", trials=t, sample=0)
        try:
            nsmin = int(d.get("enc_ns_min", "0"))
            perB = nsmin / n if n else 0
        except Exception:
            perB = -1
        row = {"sel": sel, "input": inp, "in_bytes": n, "trials": t, "out": d.get("out","?"),
               "sha": d.get("sha","?")[:16], "min": d.get("enc_ns_min","?"),
               "med": d.get("enc_ns_med","?"), "perB_min": f"{perB:.3f}",
               "nblocks": d.get("nblocks","?"), "shapes": d.get("walk_shapes","?")[:300]}
        anat_rows.append(row)
        log_append("anat.log", f"### {sel} {inp} {d}\n{d.get('_raw','')}\n")
        print(f"{sel} {inp}: out={row['out']} min={row['min']} perB={row['perB_min']}ns nb={row['nblocks']}", flush=True)

with open(os.path.join(ROOT, "anat.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(anat_rows[0].keys()))
    w.writeheader(); w.writerows(anat_rows)

print("=== (d1) CROWD + PERIOD x valid ===", flush=True)
CROWD = [f"crowd_K{k}_256K.bin" for k in [1,2,4,8,16,64,256,1024,4096]] + ["crowd_rand_256K.bin"]
PERIOD = [f"period_P{p}_256K.bin" for p in [1,2,4,8,16,64,256]]
crowd_rows = []
for sel in VALID:
    for inp in CROWD + PERIOD:
        tag = f"crowd_{sel.replace('0x','')}_{inp.replace('.bin','')}"
        d = run_ep(sel, inp, tag + ".bin", trials=5, sample=0)
        n = 262144
        try:
            perB = int(d.get("enc_ns_min","0")) / n
        except Exception:
            perB = -1
        row = {"sel": sel, "input": inp, "out": d.get("out","?"), "sha": d.get("sha","?")[:16],
               "min": d.get("enc_ns_min","?"), "med": d.get("enc_ns_med","?"), "perB": f"{perB:.3f}",
               "nblocks": d.get("nblocks","?"), "shapes": d.get("walk_shapes","?")[:300]}
        crowd_rows.append(row)
        log_append("crowd.log", f"### {sel} {inp} {d}\n{d.get('_raw','')}\n")
        print(f"{sel} {inp}: out={row['out']} min={row['min']} perB={row['perB']} nb={row['nblocks']}", flush=True)

with open(os.path.join(ROOT, "crowd.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(crowd_rows[0].keys()))
    w.writeheader(); w.writerows(crowd_rows)

print("ALL PHASE1 DONE", flush=True)
