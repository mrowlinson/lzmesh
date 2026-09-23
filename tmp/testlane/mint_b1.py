#!/usr/bin/env python3
"""R12 block1 minter: Q8 30-shape census bins from allowed hex only.
Reads: q8/{replicas,twins,q8b,q8c}.json + u6y vec (xcheck only).
Writes: vec-r12/r*.bin + MANIFEST-R12-B1.txt. Fails loud on any mismatch."""
import hashlib
import json
import os
import sys

R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
Q8 = R + "/tmp/queryprobe/q8"
U6YV = R + "/tmp/impldec/u6y_work/vec"
OUT = R + "/tmp/testlane/vec-r12"
os.makedirs(OUT, exist_ok=True)

rep = json.load(open(Q8 + "/replicas.json"))
twn = json.load(open(Q8 + "/twins.json"))
q8b = json.load(open(Q8 + "/q8b.json"))
q8c = json.load(open(Q8 + "/q8c.json"))

fails = []


def check(name, cond, extra=""):
    print(("OK  " if cond else "FAIL") + " " + name + (" " + extra if extra else ""))
    if not cond:
        fails.append(name)


def hx(s):
    return bytes.fromhex(s)


def sha(b):
    return hashlib.sha256(b).hexdigest()[:16]


def vbin(n):
    with open(U6YV + "/v%03d.bin" % n, "rb") as f:
        return f.read()


def emit(name, data):
    with open(OUT + "/" + name, "wb") as f:
        f.write(data)
    return len(data), sha(data)


# --- sel-identity: e01==e05==e09 bytes for replicas + twins ---
for shape in ("FLIP", "u19n24"):
    hs = [rep[shape][s]["rep_hex"] for s in ("e01", "e05", "e09")]
    check("rep-sel-identical-" + shape, hs[0] == hs[1] == hs[2])
    hs = [rep[shape][s]["nat_hex"] for s in ("e01", "e05", "e09")]
    check("nat-sel-identical-" + shape, hs[0] == hs[1] == hs[2])
for u in ("u2", "u3", "u4", "u18"):
    th = [twn[s][u]["twin_hex"] for s in ("e01", "e05", "e09")]
    oh = [twn[s][u]["ol_hex"] for s in ("e01", "e05", "e09")]
    check("twin-sel-identical-" + u, th[0] == th[1] == th[2])
    check("ol-sel-identical-" + u, oh[0] == oh[1] == oh[2])

# --- oracle verdicts all-refuse on the 30 legs (record, not trust) ---
nref = 0
for shape in ("FLIP", "u19n24"):
    for s in ("e01", "e05", "e09"):
        nref += rep[shape][s]["rep_rc"] == 10
for s in ("e01", "e05", "e09"):
    for u in ("u2", "u3", "u4", "u18"):
        nref += twn[s][u]["ol_rc"] == 10
for k, v in q8b["agree_spots"].items():
    nref += (v["twin_rc"] == 10) + (v["ol_rc"] == 10)
nref += q8b["litpos_ol"]["rc"] == 10
nref += q8c["n44"]["ol_rc"] == 10
check("oracle-30-refuse-legs", nref == 30, "nref=%d" % nref)

# --- twin/OL reconstruction method: diff-locate, rebuild, verify ---
nat = hx(twn["e05"]["nat_hex"])
t2, t3, t4, t18 = (hx(twn["e05"][u]["twin_hex"]) for u in ("u2", "u3", "u4", "u18"))
o2, o3, o4, o18 = (hx(twn["e05"][u]["ol_hex"]) for u in ("u2", "u3", "u4", "u18"))
check("twin-u4-is-native-control", t4 == nat)
tdiff = [i for i in range(len(nat)) if t2[i] != t3[i]]
check("twin-diff-single-byte", len(tdiff) == 1, "off=%s" % tdiff)
odiff = [i for i in range(len(o2)) if o2[i] != o3[i]]
check("ol-diff-single-byte", len(odiff) == 1, "off=%s" % odiff)
to, oo = tdiff[0], odiff[0]
check("twin-u-byte-values", t2[to] == 2 and t3[to] == 3 and t18[to] == 18)
check("ol-u-byte-values", o2[oo] == 2 and o3[oo] == 3 and o18[oo] == 18)


def twin(u):
    b = bytearray(nat)
    b[to] = u
    return bytes(b)


def ol(u):
    b = bytearray(o2)
    b[oo] = u
    return bytes(b)


check("recon-twin-u2", twin(2) == t2)
check("recon-twin-u3", twin(3) == t3)
check("recon-twin-u18", twin(18) == t18)
check("recon-ol-u2", ol(2) == o2)
check("recon-ol-u4", ol(4) == o4)
check("recon-ol-u18", ol(18) == o18)

# --- xcheck vs u6y frozen vec (independent forge implementation) ---
# vec idx: twin1B u=k at 21+2k (k<=27), u254 at 77; OL the next slot
def vidx(u):
    return 77 if u == 254 else 21 + 2 * u


for u in (0, 1, 2, 3, 4, 5, 18, 27, 254):
    i = vidx(u)
    check("vec-twin1B-u%d" % u, vbin(i) == twin(u), "v%03d" % i)
    check("vec-ol-u%d" % u, vbin(i + 1) == ol(u), "v%03d" % (i + 1))
check("vec-v001-flip-nat", vbin(1) == hx(rep["FLIP"]["e05"]["nat_hex"]))
check("vec-v013-flip-rep", vbin(13) == hx(rep["FLIP"]["e05"]["rep_hex"]))
check("vec-v010-u19-nat", vbin(10) == hx(rep["u19n24"]["e05"]["nat_hex"]))
check("vec-v019-u19-rep", vbin(19) == hx(rep["u19n24"]["e05"]["rep_hex"]))
check("vec-v057-u18-twin", vbin(57) == twin(18))

# --- emit block1 census bins ---
man = []
man.append(("r01-flip-rep", emit("r01-flip-rep.bin", hx(rep["FLIP"]["e05"]["rep_hex"])), 31,
            "replica FLIP/u=4 frozen-count"))
man.append(("r02-u19-rep", emit("r02-u19-rep.bin", hx(rep["u19n24"]["e05"]["rep_hex"])), 24,
            "replica u19n24/u=2 frozen-count REPEAT-lane"))
for n, u in (("r03", 2), ("r04", 3), ("r05", 4), ("r06", 18)):
    man.append(("%s-ol-u%02d" % (n, u), emit("%s-ol-u%02d.bin" % (n, u), ol(u)), 31,
                "twin-OL FLIP/u=%d frozen-count" % u))
for n, u in (("r07", 0), ("r08", 1), ("r09", 5), ("r10", 27), ("r11", 254)):
    man.append(("%s-tw1b-u%02d" % (n, u if u != 254 else 254),
                emit("%s-tw1b-u%d.bin" % (n, u), twin(u)), 31,
                "spot-twin1B FLIP/u=%d minimal-form" % u))
for n, u in (("r12", 0), ("r13", 1), ("r14", 5), ("r15", 27), ("r16", 254)):
    man.append(("%s-ol-u%02d" % (n, u if u != 254 else 254),
                emit("%s-ol-u%d.bin" % (n, u), ol(u)), 31,
                "spot-OL FLIP/u=%d frozen-count" % u))
man.append(("r17-lit-ol", emit("r17-lit-ol.bin", hx(q8b["litpos_ol"]["hex"])), 31,
            "lit-pos OL FLIP/len-pos1 u=0 frozen-count"))
man.append(("r18-n44-ol", emit("r18-n44-ol.bin", hx(q8c["n44"]["ol_hex"])), 44,
            "n44-analog OL A18X2B22Y2/u=8 frozen-count"))
# u18 twin1B (block3 source; emit once, pin in block3)
man.append(("u18-tw1b", emit("u18-tw1b.bin", twin(18)), 31, "twin1B FLIP/u=18"))

with open(OUT + "/MANIFEST-R12-B1.txt", "w") as f:
    for name, (ln, sh), raw, desc in man:
        f.write("%s clen=%d rawlen=%d sha16=%s :: %s\n" % (name, ln, raw, sh, desc))
print("emitted %d bins" % len(man))
if fails:
    print("FAILURES: %d" % len(fails))
    sys.exit(1)
print("MINT-B1-ALL-OK")
