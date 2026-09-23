#!/usr/bin/env python3
"""u6y check: run redrive_y over MANIFEST vectors, score vs .raw, R20 format.
Usage: check_y.py <workdir> <redrive_bin> <cap>
Prints replica/twin/floor/native verdicts. Exit 0 always (scoring only)."""
import os, subprocess, sys

WORK, BIN, CAP = sys.argv[1], sys.argv[2], sys.argv[3]
VEC = os.path.join(WORK, "vec")
OUT = os.path.join(WORK, "out")
os.makedirs(OUT, exist_ok=True)

man = []
with open(os.path.join(WORK, "MANIFEST.txt")) as f:
    for line in f:
        t = line.split()
        man.append((int(t[0]), t[1], t[2]))
files = [os.path.join(VEC, f"v{i:03d}.bin") for i, _, _ in man]
ob = os.path.join(OUT, "o")
for x in os.listdir(OUT):
    if x.startswith("o.") and x.endswith(".bin"):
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
    with open(os.path.join(VEC, f"v{idx:03d}.raw"), "rb") as f:
        return f.read()

res = {}
for (idx, kind, key) in man:
    fn = f"v{idx:03d}.bin"
    ret = rets.get(fn, -1)
    if ret and ret > 0:
        ob_data = out_bytes(idx)
        ok = (ob_data == raw_bytes(idx))
        res[(kind, key)] = ("ACCEPT", ret, ok, idx)
    else:
        res[(kind, key)] = ("REFUSE", 0, False, idx)

print("== natives (expect ACCEPT byte-exact) ==")
nok = nn = 0
for (kind, key), (v, ret, ok, idx) in sorted(res.items()):
    if kind != "native":
        continue
    nn += 1
    flag = "" if (v == "ACCEPT" and ok) else " ***"
    if v == "ACCEPT" and ok:
        nok += 1
    print(f"  {key}: {v} ret={ret} exact={ok}{flag}")
print(f"NATIVE-VERDICT: {nok}/{nn} byte-exact")

print("== replicas (R20: 0/9 on M36-port; R19-record: 6/6 on M35) ==")
rok = rn = 0
for (kind, key), (v, ret, ok, idx) in sorted(res.items()):
    if kind != "replica":
        continue
    rn += 1
    if v == "ACCEPT" and ok:
        rok += 1
        print(f"  {key}: ACCEPT byte-exact")
    else:
        print(f"  {key}: {v} ret={ret} exact={ok} ***")
print(f"REPLICA-VERDICT: {rok}/{rn} byte-exact")

print("== twins (over-long vs 1B-twin must AGREE) ==")
tok = tn = 0
ap = rp = 0
tw = {}
for (kind, key), val in res.items():
    if kind in ("twin1B", "twinOL"):
        tw.setdefault(key, {})[kind] = val
for key in sorted(tw, key=lambda k: int(k.split("=")[1])):
    t1 = tw[key]["twin1B"]
    to = tw[key]["twinOL"]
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
print(f"TWIN-VERDICT: {tok}/{tn} agree ({ap} accept-pairs + {rp} both-refuse)")

print("== floors u>=255 ==")
for (kind, key), (v, ret, ok, idx) in sorted(res.items()):
    if kind != "floor":
        continue
    print(f"  {key}: {v} ret={ret}")
print("CHECK-DONE")
