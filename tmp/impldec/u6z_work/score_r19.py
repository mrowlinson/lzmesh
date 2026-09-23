#!/usr/bin/env python3
"""u6z R19 scorer: run redrive over MANIFEST-R19 vectors, score CC set
(expect 6/6 accept-exact + 13/13 agree) + frozen mirror set (expect 0/6 +
diverges) + floors. Usage: score_r19.py <workdir> <redrive_bin> <cap>."""
import os, subprocess, sys

WORK, BIN, CAP = sys.argv[1], sys.argv[2], sys.argv[3]
VEC = os.path.join(WORK, "vec-r19")
OUT = os.path.join(WORK, "out")
os.makedirs(OUT, exist_ok=True)

man = []
with open(os.path.join(WORK, "MANIFEST-R19.txt")) as f:
    for line in f:
        t = line.split()
        man.append((int(t[0]), t[1], t[2]))
files = [os.path.join(VEC, f"r{i:03d}.bin") for i, _, _ in man]
ob = os.path.join(OUT, "or19")
for x in os.listdir(OUT):
    if x.startswith("or19.") and x.endswith(".bin"):
        os.remove(os.path.join(OUT, x))
p = subprocess.run([BIN, CAP, ob] + files, capture_output=True, text=True, timeout=300)
rets = {}
for line in p.stdout.splitlines():
    t = line.split()
    if len(t) == 2 and t[0].isdigit():
        rets[os.path.basename(t[1])] = int(t[0])

def out_bytes(idx):
    for j, (i, _, _) in enumerate(man):
        if i == idx:
            break
    else:
        return None
    op = f"{ob}.{j}.bin"
    if os.path.exists(op):
        with open(op, "rb") as f:
            return f.read()
    return None

def raw_bytes(idx):
    with open(os.path.join(VEC, f"r{idx:03d}.raw"), "rb") as f:
        return f.read()

res = {}
for (idx, kind, key) in man:
    ret = rets.get(f"r{idx:03d}.bin", -1)
    if ret and ret > 0:
        res[(kind, key)] = ("ACCEPT", ret, out_bytes(idx) == raw_bytes(idx), idx)
    else:
        res[(kind, key)] = ("REFUSE", 0, False, idx)

def show_replicas(kind, label):
    rok = rn = 0
    print(f"== {label} ==")
    for (k, key), (v, ret, ok, idx) in sorted(res.items()):
        if k != kind:
            continue
        rn += 1
        flag = "" if (v == "ACCEPT" and ok) else " ***"
        if v == "ACCEPT" and ok:
            rok += 1
        print(f"  {key}: {v} ret={ret} exact={ok}{flag}")
    print(f"{label}-VERDICT: {rok}/{rn} byte-exact")

def show_twins(k1, k2, label):
    tok = tn = ap = rp = 0
    print(f"== {label} ==")
    tw = {}
    for (k, key), val in res.items():
        if k in (k1, k2):
            tw.setdefault(key, {})[k] = val
    for key in sorted(tw, key=lambda kk: int(kk.split("=")[1])):
        t1 = tw[key][k1]
        to = tw[key][k2]
        tn += 1
        if t1[0] == "ACCEPT" and to[0] == "ACCEPT":
            if out_bytes(t1[3]) == out_bytes(to[3]):
                tok += 1; ap += 1
                print(f"  {key}: ACCEPT-pair {len(out_bytes(t1[3]))}B exact1B={t1[2]} exactOL={to[2]}")
            else:
                print(f"  {key}: BOTH-ACCEPT-DIFFERENT ***")
        elif t1[0] == "REFUSE" and to[0] == "REFUSE":
            tok += 1; rp += 1
        else:
            print(f"  {key}: DIVERGE 1B={t1[0]} ol={to[0]} ***")
    print(f"{label}-VERDICT: {tok}/{tn} agree ({ap} accept-pairs + {rp} both-refuse)")

nok = nn = 0
for (k, key), (v, ret, ok, idx) in sorted(res.items()):
    if k != "r19native":
        continue
    nn += 1
    if v == "ACCEPT" and ok:
        nok += 1
    else:
        print(f"NATIVE-FAIL {key} {v} ret={ret} exact={ok} ***")
print(f"R19-NATIVE-VERDICT: {nok}/{nn} byte-exact")
show_replicas("r19cc-replica", "R19-CC-REPLICAS")
show_twins("r19cc-twin1B", "r19cc-twinOL", "R19-CC-TWINS")
show_replicas("r19fz-replica", "R19-FROZEN-REPLICAS")
show_twins("r19fz-twin1B", "r19fz-twinOL", "R19-FROZEN-TWINS")
print("== R19-CC-FLOORS ==")
for (k, key), (v, ret, ok, idx) in sorted(res.items()):
    if k == "r19cc-floor":
        print(f"  {key}: {v} ret={ret}")
print("R19-CHECK-DONE")
