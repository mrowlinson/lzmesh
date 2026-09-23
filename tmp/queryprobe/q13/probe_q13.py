#!/usr/bin/env python3
"""Q13 probe: oracle-decode CC floor forges. Usage: probe_q13.py <F1|F2|F3|C1|C2|SMOKE>
Vectors INLINE (no vec reads — wall). Writes q13_<vec>.json. Budget cap 15 decodes.
Cap = rawlen(45)+1024 = 1069 all vectors. x3 independent dec invocations."""
import hashlib, json, os, struct, subprocess, sys

Q13 = os.path.dirname(os.path.abspath(__file__))
OQ = os.path.join(Q13, "oq13")
BUDGET = 15
CAP = 45 + 1024
REPS = 3

VECS = {
    "F1": ("floor u255 OL", "012d00000018001800415858425907c740ffff000000000200000300070005000000ff"),
    "F2": ("floor u256 OL", "012d00000018001800415858425907c740ff00010000000200000300070005000000ff"),
    "F3": ("floor u300 OL", "012d00000018001800415858425907c740ff2c010000000200000300070005000000ff"),
    "C1": ("CC u20 OL (=r037)", "012d00000018001800415858425907c740ff14000000000200000300070005000000ff"),
    "C2": ("FZ-mirror (=r012)", "012d00000018001800415858425907c740ff14000000000200000300030005000000ff"),
}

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
    for v in VECS:
        fp = os.path.join(Q13, f"q13_{v}.json")
        if os.path.exists(fp):
            n += len(json.load(open(fp))["legs"])
    return n

def main():
    which = sys.argv[1]
    if which == "SMOKE":
        rc, comp = run([OQ, "enc", "e05"], b"test")
        print(f"smoke enc test e05: rc={rc} len={len(comp)} hex={comp.hex()}", flush=True)
        print("PIN-OK" if comp.hex() == "000400000074657374ff" else "PIN-MISMATCH", flush=True)
        return
    assert which in VECS, which
    cur = spent()
    assert cur + REPS <= BUDGET, f"budget {cur}+{REPS}>{BUDGET}"
    name, hx = VECS[which]
    cb = bytes.fromhex(hx)
    fr = parse(cb)
    ent = {"vec": which, "name": name, "clen": len(cb), "hex": hx,
           "sha": sha(cb), "frame": fr, "cap": CAP, "legs": []}
    for _ in range(REPS):
        rc, out = run([OQ, "dec", str(CAP)], cb)
        ent["legs"].append({"rc": rc, "outlen": len(out), "sha": sha(out),
                            "outhex": out.hex() if rc == 0 else ""})
    acc = sum(1 for l in ent["legs"] if l["rc"] == 0)
    ent["verdict"] = f"ACC{acc}/{REPS}"
    json.dump(ent, open(os.path.join(Q13, f"q13_{which}.json"), "w"), indent=1)
    print(f"{which} {name}: {len(cb)}B lenc={fr['lenc']} lenok={fr['lenok']} "
          f"-> {ent['verdict']} " + " ".join(
          f"rc{l['rc']}/{l['outlen']}B" for l in ent["legs"]), flush=True)
    print(f"decodes spent: {spent()}/{BUDGET}", flush=True)

main()
