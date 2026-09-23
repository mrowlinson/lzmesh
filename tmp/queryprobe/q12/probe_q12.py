#!/usr/bin/env python3
"""Q12 probe: oracle-decode u6z CC vectors. Usage: probe_q12.py <L0|L1|L2|L3|L4|L5>
L0 = enc validation only (uncounted). L1-L5 = decode legs (counted).
Writes q12_<leg>.json with full bytes hex + verdicts. Budget cap 60 decodes."""
import hashlib, json, os, struct, subprocess, sys

Q12 = os.path.dirname(os.path.abspath(__file__))
OQ = os.path.join(Q12, "oq12")
VEC = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/impldec/u6z_work/vec-r19"
BUDGET = 60

LEGS = {
    "L1": ["r006", "r007", "r008", "r009", "r010", "r011"],
    "L2": ["r032", "r033", "r034", "r035", "r036", "r037"],
    "L3": ["r022", "r023"],
    "L4": ["r012", "r017", "r063"],
    "L5": ["r000", "r005"],
}
REPS = {"L1": 3, "L2": 3, "L3": 3, "L4": 3, "L5": 1}
NAMES = {"r000": "nat D1", "r005": "nat FLIP", "r006": "CC-rep D1/u20",
         "r007": "CC-rep D2/u20", "r008": "CC-rep D3/u10", "r009": "CC-rep D4/u20",
         "r010": "CC-rep D5/u20", "r011": "CC-rep FLIP/u4", "r012": "FZ-rep D1/u20",
         "r017": "CC-rep FLIP/u4", "r022": "CC-twin1B u2", "r023": "CC-twinOL u2",
         "r032": "CC-twin1B u18", "r033": "CC-twinOL u18", "r034": "CC-twin1B u19",
         "r035": "CC-twinOL u19", "r036": "CC-twin1B u20", "r037": "CC-twinOL u20",
         "r063": "FZ-twinOL u20"}
# NOTE r017 fixup applied below (FZ-rep FLIP/u4)
NAMES["r017"] = "FZ-rep FLIP/u4"

def parse(b):
    assert b[0] == 1 and b[-1] == 0xFF, "framing"
    ds, bo, fo = struct.unpack_from("<IHH", b, 1)
    assert len(b) == fo + 11, f"len {len(b)} fo {fo}"
    modes, tokc, lenc, litc, distc = struct.unpack_from("<HHHHH", b, fo)
    lit = b[9:9 + litc]; tok = b[9 + litc:9 + litc + tokc]; ln = b[9 + litc + tokc:bo]
    return {"ds": ds, "bo": bo, "fo": fo, "modes": modes, "tokc": tokc,
            "lenc": lenc, "litc": litc, "distc": distc, "lenhex": ln.hex(),
            "lenok": len(ln) == lenc}

def run(args, data):
    p = subprocess.run(args, input=data, capture_output=True, timeout=120)
    return p.returncode, p.stdout

def sha(b):
    return hashlib.sha256(b).hexdigest()[:16]

def spent():
    n = 0
    for leg in LEGS:
        fp = os.path.join(Q12, f"q12_{leg}.json")
        if os.path.exists(fp):
            n += sum(len(v["legs"]) for v in json.load(open(fp))["vectors"])
    return n

def main():
    leg = sys.argv[1]
    if leg == "L0":
        out = {"encs": []}
        for i in range(6):
            rb = open(os.path.join(VEC, f"r{i:03d}.raw"), "rb").read()
            nb = open(os.path.join(VEC, f"r{i:03d}.bin"), "rb").read()
            row = {"vec": f"r{i:03d}", "rawlen": len(rb), "natlen": len(nb),
                   "natsha": sha(nb), "sel": {}}
            for sel in ("e01", "e05", "e09"):
                rc, comp = run([OQ, "enc", sel], rb)
                row["sel"][sel] = {"rc": rc, "len": len(comp), "sha": sha(comp),
                                   "byteid": comp == nb}
            row["selid"] = (row["sel"]["e01"]["sha"] == row["sel"]["e05"]["sha"] ==
                            row["sel"]["e09"]["sha"])
            out["encs"].append(row)
            print(f"r{i:03d}: nat{len(nb)}B selid={row['selid']} "
                  + " ".join(f"{s}:rc{r['rc']}+{'ID' if r['byteid'] else 'DIFF'}"
                              for s, r in row["sel"].items()), flush=True)
        json.dump(out, open(os.path.join(Q12, "q12_L0.json"), "w"), indent=1)
        print("L0 encs uncounted. decodes spent so far:", spent(), flush=True)
        return
    assert leg in LEGS, leg
    cur = spent()
    plan = len(LEGS[leg]) * REPS[leg]
    assert cur + plan <= BUDGET, f"budget {cur}+{plan}>{BUDGET}"
    res = {"leg": leg, "cap_rule": "rawlen+1024", "vectors": []}
    for v in LEGS[leg]:
        cb = open(os.path.join(VEC, f"{v}.bin"), "rb").read()
        rb = open(os.path.join(VEC, f"{v}.raw"), "rb").read()
        fr = parse(cb)
        cap = len(rb) + 1024
        ent = {"vec": v, "name": NAMES[v], "clen": len(cb), "rawlen": len(rb),
               "hex": cb.hex(), "sha": sha(cb), "frame": fr, "cap": cap, "legs": []}
        for _ in range(REPS[leg]):
            rc, out = run([OQ, "dec", str(cap)], cb)
            ent["legs"].append({"rc": rc, "outlen": len(out), "sha": sha(out),
                                "exact": out == rb,
                                "outhex": out.hex() if rc == 0 else ""})
        acc = sum(1 for l in ent["legs"] if l["rc"] == 0)
        ex = sum(1 for l in ent["legs"] if l["exact"])
        ent["verdict"] = f"ACC{acc}/{len(ent['legs'])} EXACT{ex}/{len(ent['legs'])}"
        res["vectors"].append(ent)
        print(f"{v} {NAMES[v]}: {len(cb)}B frame lenc={fr['lenc']} lenok={fr['lenok']} "
              f"-> {ent['verdict']} " + " ".join(
              f"rc{l['rc']}/{l['outlen']}B" for l in ent["legs"]), flush=True)
    json.dump(res, open(os.path.join(Q12, f"q12_{leg}.json"), "w"), indent=1)
    print(f"{leg} done. decodes spent: {spent()}/{BUDGET}", flush=True)

main()
