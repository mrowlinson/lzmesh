#!/usr/bin/env python3
# R12 Block 3: u=18 twin @cap31 vs @70000, both trees + lane + oracle.
import json, os, subprocess
H = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp"
Q = f"{H}/queryprobe/q8"
R = f"{H}/compverify/round12/r12ref"
OQ, PA, PB = f"{Q}/oq8", f"{H}/compverify/round20/bin-freeze/port_cli.frozen", \
             f"{H}/compverify/round21/scratch-tree/port_cli"
APIL, APIB = f"{R}/r12_lane", f"{R}/r12_treeB"
FLIP = b"A" * 14 + b"X" * 2 + b"B" * 14 + b"Y"

twn = json.load(open(f"{Q}/twins.json"))
tw = bytes.fromhex(twn["e05"]["u18"]["twin_hex"])
assert tw.hex() == twn["e01"]["u18"]["twin_hex"] == twn["e09"]["u18"]["twin_hex"]
print(f"tw18: {len(tw)}B sha={__import__('hashlib').sha256(tw).hexdigest()[:16]}")

def cli(path, sel, cap, data):
    e = dict(os.environ); e["DECODE_SIZE"] = str(cap)
    p = subprocess.run([path, "dec", sel], input=data, capture_output=True, env=e)
    return p.returncode, p.stdout

def api(path, cap, data):
    p = subprocess.run([path, str(cap)], input=(data.hex() + "\n").encode(), capture_output=True)
    ret = int(p.stderr.decode().strip().split("ret=")[1])
    return ret, p.stdout[:ret] if ret > 0 else b""

def oq(cap, data):
    p = subprocess.run([OQ, "dec", str(cap)], input=data, capture_output=True)
    return p.returncode, p.stdout

outs31 = {}
for nm, path in [("A", PA), ("B", PB)]:
    for cap in [31, 70000]:
        for sel in ["e01", "e05", "e09"]:
            rc, ob = cli(path, sel, cap, tw)
            print(f"CLI-{nm} sel={sel} cap={cap:5d}: rc={rc} outlen={len(ob)} exact={ob == FLIP}")
            if cap == 31 and sel == "e05":
                outs31[nm] = ob
for nm, path in [("L", APIL), ("b", APIB)]:
    for cap in [31, 70000]:
        ret, ob = api(path, cap, tw)
        print(f"API-{nm} cap={cap:5d}: ret={ret} outlen={len(ob)} exact={ob == FLIP}")
        if cap == 31:
            outs31[nm] = ob
for cap in [1055, 1055, 70000, 31]:
    rc, ob = oq(cap, tw)
    print(f"OQ8 cap={cap:5d}: rc={rc} outlen={len(ob)} exact={ob == FLIP}")
# nondet redrive CLI-B
for cap in [31, 70000]:
    rcs = [cli(PB, "e05", cap, tw)[0] for _ in range(2)]
    print(f"CLI-B redrive cap={cap}: {rcs}")
print("cap31 out A==B==L==b:", outs31["A"] == outs31["B"] == outs31["L"] == outs31["b"])
print("cap31 out hex:", outs31["A"].hex())
print("FLIP raw  hex:", FLIP.hex())
