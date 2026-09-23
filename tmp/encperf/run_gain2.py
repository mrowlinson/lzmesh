#!/usr/bin/env python3
"""run_gain2.py — gain2 min-match grids + prefix hash test + threading."""
import os, sys, subprocess, hashlib, csv, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from walk import walk
ROOT = os.path.dirname(os.path.abspath(__file__))
EP = os.path.join(ROOT, "ep"); IN = os.path.join(ROOT, "inputs")
OUT = os.path.join(ROOT, "out"); LOG = os.path.join(ROOT, "logs")

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

def run_ep_bytes(sel, data: bytes, outn, trials=5, sample=0):
    inp = os.path.join(IN, "_tmp_g2.bin")
    open(inp, "wb").write(data)
    cmd = [EP, sel, inp, os.path.join(OUT, outn), str(trials), str(sample)]
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    d = {}
    for line in p.stdout.splitlines():
        if "=" in line and not line.startswith(" "):
            k, v = line.split("=", 1); d[k.strip()] = v.strip()
    d["sha"] = sha(os.path.join(OUT, outn))
    d["_raw"] = p.stdout + p.stderr
    return d

def run_file(sel, inp, outn, trials=5, sample=0):
    cmd = [EP, sel, os.path.join(IN, inp), os.path.join(OUT, outn), str(trials), str(sample)]
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
    d = {}
    for line in p.stdout.splitlines():
        if "=" in line and not line.startswith(" "):
            k, v = line.split("=", 1); d[k.strip()] = v.strip()
    d["sha"] = sha(os.path.join(OUT, outn))
    d["_raw"] = p.stdout + p.stderr
    return d

# gain2 base: rand4K + zeros4K
r = random.Random(9001)
rand4k = bytes(r.randrange(256) for _ in range(4096))
base0 = rand4k + b"\x00" * 4096
print("=== GAIN2 base0 check ===", flush=True)
for sel in ["0xE00","0xE01","0xE05","0xE09"]:
    d = run_ep_bytes(sel, base0, f"g2base_{sel.replace('0x','')}.bin", 5)
    data = open(os.path.join(OUT, f"g2base_{sel.replace('0x','')}.bin"),"rb").read()
    blocks, ok, _ = walk(data)
    print(f"base0 {sel}: out={d['out']} raw_ref=8198 {'COMP' if int(d['out'])<8198 else 'RAW?'} nb={len(blocks)} min={d['enc_ns_min']}", flush=True)

print("=== GAIN2 L-sweep D=8092 ===", flush=True)
rows = []
baseref = {}
for sel in ["0xE01","0xE05","0xE09"]:
    d = run_ep_bytes(sel, base0, f"g2b_{sel.replace('0x','')}.bin", 7)
    baseref[sel] = int(d["out"])
    print(f"baseref {sel} out={d['out']}", flush=True)
for L in [1,2,3,4,5,6,7,8,9,10,11,12,14,16,20,24,32,40,64,128]:
    for sel in ["0xE01","0xE05","0xE09"]:
        ext = base0 + base0[100:100+L]
        d = run_ep_bytes(sel, ext, f"g2_L{L}_{sel.replace('0x','')}.bin", 5)
        out = int(d["out"])
        gain = L - (out - baseref[sel])
        rows.append({"sel": sel, "L": L, "D": 8092, "out": out, "base": baseref[sel],
                     "delta": out - baseref[sel], "gain": gain, "min": d["enc_ns_min"]})
        with open(os.path.join(LOG, "gain2.log"), "a") as f:
            f.write(f"{sel} L{L} out{out} base{baseref[sel]} gain{gain} min{d['enc_ns_min']}\n")
    g1 = [x["gain"] for x in rows if x["L"]==L and x["sel"]=="0xE01"][0]
    g5 = [x["gain"] for x in rows if x["L"]==L and x["sel"]=="0xE05"][0]
    g9 = [x["gain"] for x in rows if x["L"]==L and x["sel"]=="0xE09"][0]
    print(f"L{L}: gain E01={g1} E05={g5} E09={g9}", flush=True)
with open(os.path.join(ROOT, "gain2.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

print("=== GAIN2 D-sweep L=32 ===", flush=True)
rowsD = []
for D in [64, 256, 1024, 4096, 8092, 16384, 65536, 262144, 1048576]:
    # base length D+32 min; construct rand4K@0 + zeros to fill
    if D + 64 < 8192:
        tot = 8192
    else:
        tot = D + 4096
    rr = random.Random(7777)
    r4 = bytes(rr.randrange(256) for _ in range(4096))
    b = r4 + b"\x00" * (tot - 4096)
    ext = b + b[100:132]  # L32, D = tot-100
    realD = tot - 100
    for sel in ["0xE01","0xE05","0xE09"]:
        db = run_ep_bytes(sel, b, f"g2D_b_{D}_{sel.replace('0x','')}.bin", 3)
        de = run_ep_bytes(sel, ext, f"g2D_e_{D}_{sel.replace('0x','')}.bin", 3)
        ob, oe = int(db["out"]), int(de["out"])
        gain = 32 - (oe - ob)
        rowsD.append({"sel": sel, "Dwant": D, "Dreal": realD, "tot": tot, "base": ob,
                      "ext": oe, "gain": gain, "bmin": db["enc_ns_min"], "emin": de["enc_ns_min"]})
        with open(os.path.join(LOG, "gain2D.log"), "a") as f:
            f.write(f"{sel} D{realD} base{ob} ext{oe} gain{gain}\n")
    print(f"D~{realD}: " + " ".join(f"{s}g{[x['gain'] for x in rowsD if x['Dwant']==D and x['sel']==s][0]}" for s in ["0xE01","0xE05","0xE09"]), flush=True)
with open(os.path.join(ROOT, "gain2D.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rowsD[0].keys())); w.writeheader(); w.writerows(rowsD)

print("=== Q1b REDO on gain2 base ===", flush=True)
# append-style competing matches: base0 + tail variants
tails = {
    "only_p20": base0[200:220],  # 20B will match at D~8K
    "only_p1_40": base0[300:340],
}
# construct: ext = base0 + filler(1B novel?) hmm need p vs p+1 overlap in appended tail.
# Simpler: ext variants where appended tail itself contains competing matches:
# tailA = 20B copy of base0[200:220] placed at append start (p)
# tailB = 40B copy of base0[300:340] placed at append start+1 (p+1) — overlap shift
# To realize overlap, build tail bytes explicitly:
tA = bytes(base0[200:220])
tB = bytes(base0[300:340])
ext_onlyA = base0 + tA
ext_onlyB = base0 + b"\xEE" + tB  # B at p+1 (1 novel byte then 40B match)
ext_both = base0 + tA[:1] + tB  # p has 1B of A then B at p+1? messy; use: first byte = tA[0], then tB (B at p+1, A destroyed except 1B)
# cleaner both: tail = tA[0:1] + tB where tB chosen so tB[0]==tA[1]? can't control. Just test sizes.
for name, ext in [("onlyA20", ext_onlyA), ("onlyB40_at1", ext_onlyB), ("both_A1_B40", ext_both)]:
    line = f"{name} (len{len(ext)-len(base0)}): "
    for sel in ["0xE01","0xE05","0xE09"]:
        d = run_ep_bytes(sel, ext, f"q1b2_{name}_{sel.replace('0x','')}.bin", 7)
        line += f"{sel} out{d['out']} d{int(d['out'])-baseref[sel]} min{d['enc_ns_min']} "
    print(line, flush=True)
    with open(os.path.join(LOG, "q1b2.log"), "a") as f:
        f.write(line + "\n")

print("=== PREFIX hash test (text-words 4K/8K/12K/16K first-block ident?) ===", flush=True)
WORDS = b"the quick brown fox jumps over lazy dog apple banana cherry delta echo foxtrot golf hotel india juliet kilo lima ".split()
rt = random.Random(7)
tw16 = bytearray()
while len(tw16) < 16384:
    tw16 += rt.choice(WORDS) + b" "
tw16 = bytes(tw16[:16384])
for sel in ["0xE05","0xE09"]:
    outs = {}
    for n in [4096, 8192, 12288, 16384]:
        d = run_ep_bytes(sel, tw16[:n], f"pre_{n}_{sel.replace('0x','')}.bin", 5)
        data = open(os.path.join(OUT, f"pre_{n}_{sel.replace('0x','')}.bin"),"rb").read()
        blocks, ok, _ = walk(data)
        # first block bytes
        fb = data[:blocks[0]["blen"]] if blocks else b""
        outs[n] = (d["out"], d["sha"][:16], len(blocks), hashlib.sha256(fb).hexdigest()[:16] if fb else "-")
    for n in [4096,8192,12288,16384]:
        print(f"{sel} n{n}: out{outs[n][0]} sha{outs[n][1]} nb{outs[n][2]} fb{outs[n][3]}", flush=True)
    # prefix ident: is fb(4K)==fb-prefix of fb(8K)? fbs have different ds (decoded size differs) so headers differ;
    # compare block PAYLOADS excluding ds field? Compare full first blocks anyway + note.
    with open(os.path.join(LOG, "prefix.log"), "a") as f:
        f.write(f"{sel} {outs}\n")

print("=== (e) THREADING ===", flush=True)
for inp, t in [("sweep_1024K_mixed.bin",3),("sweep_4096K_mixed.bin",3),("sweep_8192K_mixed.bin",3),
               ("sweepT_8192K_text.bin",3),("sweepR_8192K_rand.bin",3)]:
    for sel in ["0xE01","0xE05","0xE09"]:
        d = run_file(sel, inp, f"thr_{sel.replace('0x','')}_{inp}", t, sample=1)
        line = (f"{sel} {inp}: out{d['out']} min{d['enc_ns_min']} decns{d.get('dec_ns','?')} "
                f"base{d.get('threads_base','?')} maxEnc{d.get('threads_max_enc','?')} maxDec{d.get('threads_max_dec','?')}")
        print(line, flush=True)
        with open(os.path.join(LOG, "thread.log"), "a") as f:
            f.write(line + "\n" + d["_raw"] + "\n")
print("GAIN2+PREFIX+THREAD DONE", flush=True)
