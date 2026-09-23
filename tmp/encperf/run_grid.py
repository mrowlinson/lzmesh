#!/usr/bin/env python3
"""run_grid.py — (d) LxD short-match grid + Q1 skip probes + hash-step probes."""
import os, sys, subprocess, hashlib, csv, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from walk import walk
ROOT = os.path.dirname(os.path.abspath(__file__))
EP = os.path.join(ROOT, "ep"); IN = os.path.join(ROOT, "inputs")
OUT = os.path.join(ROOT, "out"); LOG = os.path.join(ROOT, "logs")

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

def run_ep_bytes(sel, data: bytes, outn, trials=5):
    inp = os.path.join(IN, "_tmp_grid.bin")
    open(inp, "wb").write(data)
    cmd = [EP, sel, inp, os.path.join(OUT, outn), str(trials), "0"]
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    d = {}
    for line in p.stdout.splitlines():
        if "=" in line and not line.startswith(" "):
            k, v = line.split("=", 1); d[k.strip()] = v.strip()
    d["sha"] = sha(os.path.join(OUT, outn))
    return d

# base 64KB random
base = open(os.path.join(IN, "grid_base_64K.bin"), "rb").read()
assert len(base) == 65536
P = 60000  # plant position near end

LS = [1,2,3,4,5,6,7,8,9,10,12,14,16,20,24,32,48,64,128,256]
DS = [1,8,64,512,1024,4096,16384,32768,59000]
print("=== GRID base refs ===", flush=True)
baseref = {}
for sel in ["0xE01","0xE05","0xE09"]:
    d = run_ep_bytes(sel, base, f"grid_base_{sel.replace('0x','')}.bin", 5)
    baseref[sel] = (int(d["out"]), d["sha"], int(d["enc_ns_min"]))
    print(f"base {sel}: out={d['out']} sha={d['sha'][:16]} min={d['enc_ns_min']}", flush=True)

print("=== GRID LxD ===", flush=True)
rows = []
for sel in ["0xE01","0xE05","0xE09"]:
    bo, _, _ = baseref[sel]
    for D in DS:
        for L in LS:
            if P - D < 0 or P + L > len(base):
                continue
            mut = bytearray(base)
            mut[P:P+L] = base[P-D:P-D+L]
            d = run_ep_bytes(sel, bytes(mut), f"g_{sel.replace('0x','')}_D{D}_L{L}.bin", 3)
            out = int(d["out"])
            gain = bo - out  # + means saved
            row = {"sel": sel, "D": D, "L": L, "out": out, "base": bo, "gain": gain,
                   "sha": d["sha"][:16], "min": d["enc_ns_min"]}
            rows.append(row)
            with open(os.path.join(LOG, "grid.log"), "a") as f:
                f.write(f"{sel} D{D} L{L} out{out} gain{gain} min{d['enc_ns_min']} sha{d['sha'][:16]}\n")
        print(f"{sel} D{D} done: " + " ".join(f"L{L}=g{[r['gain'] for r in rows if r['sel']==sel and r['D']==D and r['L']==L][0]}" for L in LS if any(r['sel']==sel and r['D']==D and r['L']==L for r in rows)), flush=True)
with open(os.path.join(ROOT, "grid.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

# Q1 skip probes
print("=== Q1 SKIP ===", flush=True)
def q1(name, data, sels=("0xE01","0xE05","0xE09")):
    out = {}
    for sel in sels:
        d = run_ep_bytes(sel, data, f"q1_{name}_{sel.replace('0x','')}.bin", 7)
        out[sel] = (int(d["out"]), d["sha"][:16], int(d["enc_ns_min"]))
    line = f"{name}: " + " ".join(f"{s} out{o} sha{h} min{m}" for s,(o,h,m) in out.items())
    print(line, flush=True)
    with open(os.path.join(LOG, "q1.log"), "a") as f:
        f.write(line + "\n")
    return out

r = random.Random(4242)
b16 = bytes(r.randrange(256) for _ in range(16384))
# Q1a: shift plant by 0..3
for sh in [0,1,2,3]:
    m = bytearray(b16)
    m[8192+sh:8192+sh+32] = b16[8192+sh-4096:8192+sh-4096+32]
    q1(f"shift{sh}", bytes(m))
# Q1b: p vs p+1 competing
m = bytearray(b16)
m[8192:8192+20] = b16[8192-100:8192-100+20]  # len20 D100 at p
q1("only_p20", bytes(m))
m = bytearray(b16)
m[8193:8193+40] = b16[8193-200:8193-200+40]  # len40 D200 at p+1
q1("only_p1_40", bytes(m))
m = bytearray(b16)
m[8192:8192+20] = b16[8192-100:8192-100+20]
m[8193:8193+40] = bytes(b16[8193-200:8193-200+40])  # both (overlap: p+1 wins bytes)
q1("both_p20_p1_40", bytes(m))
# Q1c: p+2
m = bytearray(b16)
m[8194:8194+40] = b16[8194-200:8194-200+40]
q1("only_p2_40", bytes(m))
m = bytearray(b16)
m[8192:8192+20] = b16[8192-100:8192-100+20]
m[8194:8194+40] = bytes(b16[8194-200:8194-200+40])
q1("both_p20_p2_40", bytes(m))
# Q1d: backward extension (3B prefix equal vs not)
m = bytearray(b16)
# plant 24B at 8192 D4096, with 3B before equal
src = 8192-4096
m[8189:8189+3] = b16[src-3:src]
m[8192:8192+24] = b16[src:src+24]
q1("backext_yes", bytes(m))
m = bytearray(b16)
m[8189:8189+3] = bytes([(b16[src-3]+1)%256, (b16[src-2]+1)%256, (b16[src-1]+1)%256])
m[8192:8192+24] = b16[src:src+24]
q1("backext_no", bytes(m))

# hash-step probes: uniform text across 2^k-1 boundaries
print("=== HASH STEPS ===", flush=True)
pat = b"The quick brown fox jumps over the lazy dog. "
def textn(n):
    return (pat * ((n // len(pat)) + 1))[:n]
for n in [4095,4096,4097,8191,8192,8193,16383,16384,16385,32767,32768,32769,65535,65536,65537,131071,131072]:
    for sel in ["0xE01","0xE05","0xE09"]:
        d = run_ep_bytes(sel, textn(n), f"hs_{n}_{sel.replace('0x','')}.bin", 5)
        with open(os.path.join(LOG, "hashstep.log"), "a") as f:
            f.write(f"n{n} {sel} out{d['out']} sha{d['sha'][:16]} min{d['enc_ns_min']}\n")
    print(f"n{n} done", flush=True)
print("GRID+Q1+HS DONE", flush=True)
