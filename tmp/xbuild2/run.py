#!/usr/bin/env python3
"""xbuild2 driver: run battery per build, log, compare. Own code."""
import os, subprocess, hashlib, glob, csv, sys
HERE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(f"{HERE}/out", exist_ok=True)
sys.path.insert(0, HERE)
from walk import walk

R265 = "/Library/Developer/CoreSimulator/Volumes/iOS_23F77/Library/Developer/CoreSimulator/Profiles/Runtimes/iOS 26.5.simruntime/Contents/Resources/RuntimeRoot"
cands = glob.glob("/private/var/run/com.apple.security.cryptexd/mnt/com.apple.iPhoneOS.SimulatorRuntime-v24.1.434.0.*/Library/Developer/CoreSimulator/Profiles/Runtimes/iOS 27.0.simruntime/Contents/Resources/RuntimeRoot")
if not cands:
    print("FATAL: no 27.0 RuntimeRoot found")
    sys.exit(1)
R270 = sorted(cands)[0]
print(f"R265={R265}\nR270={R270}")

BUILDS = {
    "host": (f"{HERE}/xharness-host", {}),
    "b265": (f"{HERE}/xharness-sim", {"DYLD_ROOT_PATH": R265}),
    "b270": (f"{HERE}/xharness-sim", {"DYLD_ROOT_PATH": R270}),
}

DIFFER11 = ["textwords64K", "textwords256K", "code64K", "code256K", "sparse256K",
            "sparse1M", "alpha2_64K", "alpha4_64K", "alpha8_64K", "alpha16_64K", "alpha32_64K"]
CELLS = []  # (cell, input, sel, trials, sample)
CELLS.append(("smoke", "A100.bin", "E05", 3, 0))
for inp in ("text100.bin", "mixed1M.bin"):
    for sel in ("E00", "E05", "E09"):
        CELLS.append((f"census-{inp[:-4]}", inp, sel, 3, 0))
for d in DIFFER11:
    for sel in ("E05", "E09"):
        CELLS.append((f"diff-{d}", f"{d}.bin", sel, 3, 0))
for k in ("mixed1K", "mixed8K", "mixed16K", "mixed64K", "mixed256K"):
    CELLS.append((f"knee-{k}", f"{k}.bin", "E05", 5, 0))
for sel in ("E05", "E09"):
    CELLS.append(("thread-mixed8M", "mixed8M.bin", sel, 3, 1))

def parse_result(line):
    d = {}
    for tok in line.strip().split():
        if "=" in tok:
            k, v = tok.split("=", 1)
            d[k] = v
    return d

rows = []
logs = {b: open(f"{HERE}/log-{b}.txt", "w") for b in BUILDS}
for bname, (prog, extra) in BUILDS.items():
    env = dict(os.environ)
    env.update(extra)
    env.pop("DYLD_PRINT_LIBRARIES", None)
    for (cell, inp, sel, trials, sample) in CELLS:
        in_p = f"{HERE}/inputs/{inp}"
        out_p = f"{HERE}/out/{bname}_{cell}_{sel}.bin"
        cmd = [prog, sel, in_p, out_p, str(trials), str(sample)]
        p = subprocess.run(cmd, env=env, capture_output=True, text=True, timeout=300)
        res = ""
        for ln in (p.stdout or "").splitlines():
            if ln.startswith("RESULT"):
                res = ln
        d = parse_result(res)
        raw = f"$ {' '.join(cmd)}\nSTDOUT: {p.stdout.strip()}\nSTDERR: {(p.stderr or '').strip()[:500]}\n"
        logs[bname].write(raw + "\n")
        logs[bname].flush()
        # sha + walk
        try:
            ob = open(out_p, "rb").read()
        except FileNotFoundError:
            ob = b""
        sha = hashlib.sha256(ob).hexdigest()
        ok, nb, sh, err = walk(ob) if len(ob) > 0 else (False, 0, [], "empty-out")
        rows.append({
            "build": bname, "cell": cell, "input": inp, "sel": sel,
            "in": d.get("in", "?"), "out": d.get("out", "?"), "sha": sha,
            "min": d.get("enc_min", "?"), "med": d.get("enc_med", "?"),
            "dec": d.get("dec", "?"), "rt": d.get("rt", "?"), "det": d.get("det", "?"),
            "escr": d.get("escratch", "?"), "dscr": d.get("dscratch", "?"),
            "base": d.get("base_th", "?"), "maxth": d.get("max_th", "?"),
            "nb": nb, "shapes": ";".join(sh[:6]) + (";..." if len(sh) > 6 else ""),
            "walkok": ok, "walkerr": err,
        })
        print(f"{bname} {cell} {sel}: out={d.get('out')} sha={sha[:12]} rt={d.get('rt')} nb={nb} {'OK' if ok else 'WALK-FAIL:'+err}")
for f in logs.values():
    f.close()

with open(f"{HERE}/RESULTS.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)
print(f"wrote RESULTS.csv {len(rows)} rows")
