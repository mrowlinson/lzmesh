#!/usr/bin/env python3
"""R14 floor sweep: stage vec-r14/<vec>.{in,gold,emit}, run one-shot, log."""
import json, subprocess, sys, hashlib, re, os

Q = "tmp/queryprobe/q15"
V = "tmp/testlane/vec-r14"
ONE = "tmp/testlane/out-r14/run_r14_one"
os.makedirs(V, exist_ok=True)
os.makedirs("tmp/testlane/out-r14", exist_ok=True)

def load(fn):
    with open(f"{Q}/{fn}") as f:
        return json.load(f)

vecs = []
p = load("res_q15_p.json")["e5"]; vecs.append(("e5", p["in_hex"], p["hex"]))
q = load("res_q15_q.json")["h1"]; vecs.append(("h1", q["in_hex"], q["hex"]))
r = load("res_q15_r.json")["r43"]; vecs.append(("r43", r["in_hex"], r["hex"]))
s = load("res_q15_s.json")
for k in ("d8", "d9"):
    vecs.append((k, s[k]["in_hex"], s[k]["hex"]))
t = load("res_q15_t.json")
for k in ("t5a", "t5b"):
    v = t[k]
    gold = v.get("hex") or v.get("out_hex") or v.get("gold_hex")
    vecs.append((k, v["in_hex"], gold))

G_d06 = "01160000000c000c0041070c49000100010001000000ff"
vecs.append(("d06", "41" * 22, G_d06))
lit51 = bytes([1,1,2,2,3,3,4,4,5,5,6,6,7,7] + list(range(8,45)))
inh6 = bytearray(lit51)
for i in range(51, 510):
    inh6.append(inh6[i-51])
G_h6 = "01fe01000044004900010102020303040405050606070708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2cff2fffaa01000012070100000808020100060033000100ff"
vecs.append(("h6", inh6.hex(), G_h6))
vecs.append(("f1", ("4142"*256), "01000200001200120041427fffdd0100000108020100050002000100ff"))
vecs.append(("f2", ("41424344"*128), "01000200001500150041424344ff00ffdb0100000308020100060004000100ff"))
vecs.append(("f3", ("".join(f"{i:02x}" for i in range(16))*32), "010002000021002600000102030405060708090a0b0c0d0e0fff0cffcf0100000f020100000808020100060010000100ff"))
vecs.append(("f4", ("41"*256 + "42"*256), "01000200000e000e0041420747f640000200020002000000ff"))

log = open("tmp/testlane/out-r14/sweep.log", "w")
man = open("tmp/testlane/vec-r14/MANIFEST-R14.txt", "w")
rc_all = 0
for name, inh, gold in vecs:
    ib, gb = bytes.fromhex(inh), bytes.fromhex(gold)
    open(f"{V}/{name}.in", "wb").write(ib)
    open(f"{V}/{name}.gold", "wb").write(gb)
    r = subprocess.run([ONE, name, inh, gold], capture_output=True, text=True)
    log.write(r.stdout); log.write(r.stderr)
    if r.returncode != 0:
        rc_all = r.returncode
    m = re.search(r"emit_full\[(\d+)\]: ([0-9a-f]+)", r.stdout)
    if m:
        open(f"{V}/{name}.emit", "wb").write(bytes.fromhex(m.group(2)))
    for ext, b in (("in", ib), ("gold", gb)):
        man.write(f"{hashlib.sha256(b).hexdigest()}  {name}.{ext} ({len(b)}B)\n")
    ef = f"{V}/{name}.emit"
    try:
        eb = open(ef, "rb").read()
        man.write(f"{hashlib.sha256(eb).hexdigest()}  {name}.emit ({len(eb)}B)\n")
    except FileNotFoundError:
        man.write(f"MISSING  {name}.emit\n")
log.close(); man.close()
print(f"sweep done rc={rc_all} vecs={len(vecs)}")
sys.exit(rc_all)
