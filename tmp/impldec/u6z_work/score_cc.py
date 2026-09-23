#!/usr/bin/env python3
"""u6z CC check: run redrive over MANIFEST-CC vectors (vec-cc/cNNN.bin),
score vs .raw, R19-twin format. Usage: score_cc.py <workdir> <redrive_bin> <cap>.
Adapted from u6y check_y.py (vec/vNNN -> vec-cc/cNNN, MANIFEST-CC.txt)."""
import os, subprocess, sys

WORK, BIN, CAP = sys.argv[1], sys.argv[2], sys.argv[3]
VEC = os.path.join(WORK, "vec-cc")
OUT = os.path.join(WORK, "out")
os.makedirs(OUT, exist_ok=True)

man = []
with open(os.path.join(WORK, "MANIFEST-CC.txt")) as f:
    for line in f:
        t = line.split()
        man.append((int(t[0]), t[1], t[2]))
files = [os.path.join(VEC, f"c{i:03d}.bin") for i, _, _ in man]
ob = os.path.join(OUT, "occ")
for x in os.listdir(OUT):
    if x.startswith("occ.") and x.endswith(".bin"):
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
    with open(os.path.join(VEC, f"c{idx:03d}.raw"), "rb") as f:
        return f.read()

res = {}
for (idx, kind, key) in man:
    fn = f"c{idx:03d}.bin"
    ret = rets.get(fn, -1)
    if ret and ret > 0:
        ob_data = out_bytes(idx)
        ok = (ob_data == raw_bytes(idx))
        res[(kind, key)] = ("ACCEPT", ret, ok, idx)
    else:
        res[(kind, key)] = ("REFUSE", 0, False, idx)

print("== cc-replicas (expect ACCEPT byte-exact) ==")
rok = rn = 0
for (kind, key), (v, ret, ok, idx) in sorted(res.items()):
    if kind != "cc-replica":
        continue
    rn += 1
    flag = "" if (v == "ACCEPT" and ok) else " ***"
    if v == "ACCEPT" and ok:
        rok += 1
    print(f"  {key}: {v} ret={ret} exact={ok}{flag}")
print(f"CC-REPLICA-VERDICT: {rok}/{rn} byte-exact")

print("== cc-twins (1B vs OL must AGREE + byte-identical outputs) ==")
tok = tn = 0
ap = rp = 0
tw = {}
for (kind, key), val in res.items():
    if kind in ("cc-twin1B", "cc-twinOL"):
        tw.setdefault(key, {})[kind] = val
for key in sorted(tw, key=lambda k: int(k.split("=")[1])):
    t1 = tw[key]["cc-twin1B"]
    to = tw[key]["cc-twinOL"]
    tn += 1
    t_acc = (t1[0] == "ACCEPT")
    o_acc = (to[0] == "ACCEPT")
    if t_acc and o_acc:
        b1 = out_bytes(t1[3])
        bo = out_bytes(to[3])
        if b1 == bo:
            tok += 1; ap += 1
            print(f"  {key}: ACCEPT-pair {len(b1)}B exact1B={t1[2]} exactOL={to[2]}")
        else:
            print(f"  {key}: BOTH-ACCEPT-DIFFERENT ***")
    elif (not t_acc) and (not o_acc):
        tok += 1; rp += 1
    else:
        print(f"  {key}: DIVERGE twin1B={t1[0]} ol={to[0]} ***")
print(f"CC-TWIN-VERDICT: {tok}/{tn} agree ({ap} accept-pairs + {rp} both-refuse)")
print("CC-CHECK-DONE")
