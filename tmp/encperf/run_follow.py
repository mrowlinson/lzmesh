#!/usr/bin/env python3
"""run_follow.py — small-D gain, true Q1 competition, prefix-multiblock, thread retest."""
import os, sys, subprocess, hashlib, csv, random, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from walk import walk
ROOT = os.path.dirname(os.path.abspath(__file__))
EP = os.path.join(ROOT, "ep"); IN = os.path.join(ROOT, "inputs")
OUT = os.path.join(ROOT, "out"); LOG = os.path.join(ROOT, "logs")

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

def run_bytes(sel, data: bytes, outn, trials=5, sample=0):
    inp = os.path.join(IN, "_tmp_f.bin")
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

print("=== small-D gain L32 ===", flush=True)
r = random.Random(9001)
rand4k = bytes(r.randrange(256) for _ in range(4096))
base0 = rand4k + b"\x00" * 4096
bref = {}
for sel in ["0xE01","0xE05","0xE09"]:
    bref[sel] = int(run_bytes(sel, base0, f"f_b_{sel.replace('0x','')}.bin", 7)["out"])
for D in [1, 8, 64, 256, 1024, 2048, 4096]:
    # src at len-D-32 so distance from append point ~D
    src = len(base0) - D - 32 + 32  # want D = len(base0)-src
    src = len(base0) - D
    if src < 0 or src + 32 > len(base0):
        print(f"D{D} skip (src{src})"); continue
    # src region is zeros for large src — zeros match at D=1 (recent)! confound.
    # Use src in rand region only: D must be > 4096 to hit rand. For small D, craft: put unique 32B at src.
    mut = bytearray(base0)
    uniq = bytes(random.Random(5000+D).randrange(256) for _ in range(32))
    mut[src:src+32] = uniq
    baseD = bytes(mut)
    ext = baseD + uniq  # L32 at distance D
    line = f"D{D}: "
    for sel in ["0xE01","0xE05","0xE09"]:
        db = run_bytes(sel, baseD, f"fD_b_{D}_{sel.replace('0x','')}.bin", 5)
        de = run_bytes(sel, ext, f"fD_e_{D}_{sel.replace('0x','')}.bin", 5)
        gain = 32 - (int(de["out"]) - int(db["out"]))
        line += f"{sel} base{db['out']} ext{de['out']} gain{gain} "
    print(line, flush=True)
    with open(os.path.join(LOG, "smallD.log"), "a") as f:
        f.write(line + "\n")

print("=== TRUE Q1 competition (crafted overlap) ===", flush=True)
# base: rand4k + zeros4K; craft srcA/srcB regions then append overlapping tail
for trial in range(3):
    rr = random.Random(6000+trial)
    P = bytes(rr.randrange(256) for _ in range(40))  # the p+1 match content
    X = bytes([rr.randrange(256)])
    # srcB at 500: P[0:40]; srcA at 2000: X + P[0:19]
    mut = bytearray(base0)
    mut[500:540] = P
    mut[2000:2020] = X + P[0:19]
    cbase = bytes(mut)
    tail_both = X + P  # 41B: at p match20 (srcA), at p+1 match40 (srcB)
    tail_A = X + P[0:19]  # 20B: only A
    tail_B = P  # 40B: only B (at p, D=base-500)
    ext_both = cbase + tail_both
    ext_A = cbase + tail_A
    ext_B = cbase + tail_B
    for sel in ["0xE01","0xE05","0xE09"]:
        db = run_bytes(sel, cbase, f"q1c_b_t{trial}_{sel.replace('0x','')}.bin", 5)
        da = run_bytes(sel, ext_A, f"q1c_A_t{trial}_{sel.replace('0x','')}.bin", 5)
        dB = run_bytes(sel, ext_B, f"q1c_B_t{trial}_{sel.replace('0x','')}.bin", 5)
        d2 = run_bytes(sel, ext_both, f"q1c_2_t{trial}_{sel.replace('0x','')}.bin", 5)
        ob = int(db["out"])
        line = (f"trial{trial} {sel}: base{ob} A20->{da['out']}(d{int(da['out'])-ob}) "
                f"B40->{dB['out']}(d{int(dB['out'])-ob}) BOTH41->{d2['out']}(d{int(d2['out'])-ob})")
        print(line, flush=True)
        with open(os.path.join(LOG, "q1comp.log"), "a") as f:
            f.write(line + f" shaB{db['sha'][:8]} shaA{da['sha'][:8]} shaB40{dB['sha'][:8]} sha2{d2['sha'][:8]}\n")

print("=== PREFIX multiblock hash test ===", flush=True)
WORDS = b"the quick brown fox jumps over lazy dog apple banana cherry delta echo foxtrot golf hotel india juliet kilo lima ".split()
rt = random.Random(7)
tw = bytearray()
while len(tw) < 131072:
    tw += rt.choice(WORDS) + b" "
tw = bytes(tw)
for sel in ["0xE05","0xE09"]:
    fbs = {}
    for n in [32768, 65536, 49152, 81920]:
        d = run_bytes(sel, tw[:n], f"pm_{n}_{sel.replace('0x','')}.bin", 5)
        data = open(os.path.join(OUT, f"pm_{n}_{sel.replace('0x','')}.bin"), "rb").read()
        blocks, ok, _ = walk(data)
        fb = data[:blocks[0]["blen"]] if blocks else b""
        fbs[n] = (d["out"], len(blocks), blocks[0] if blocks else {}, hashlib.sha256(fb).hexdigest() if fb else "-")
        print(f"{sel} n{n}: out{d['out']} nb{len(blocks)} b0{blocks[0] if blocks else None} fbs{hashlib.sha256(fb).hexdigest()[:16] if fb else '-'}", flush=True)
    # compare first blocks 32K vs 64K, 48K vs 80K
    for a, b in [(32768, 65536), (49152, 81920)]:
        da = open(os.path.join(OUT, f"pm_{a}_{sel.replace('0x','')}.bin"),"rb").read()
        db = open(os.path.join(OUT, f"pm_{b}_{sel.replace('0x','')}.bin"),"rb").read()
        ba, _, _ = walk(da); bb, _, _ = walk(db)
        fa = da[:ba[0]["blen"]] if ba else b""; fb_ = db[:bb[0]["blen"]] if bb else b""
        print(f"{sel} fb({a})vsfb({b}): ds {ba[0]['ds'] if ba else '?'} vs {bb[0]['ds'] if bb else '?'} "
              f"blen {len(fa)} vs {len(fb_)} IDENT={fa==fb_}", flush=True)
        with open(os.path.join(LOG, "prefix2.log"), "a") as f:
            f.write(f"{sel} {a}vs{b} IDENT={fa==fb_} shaA{hashlib.sha256(fa).hexdigest()[:16]} shaB{hashlib.sha256(fb_).hexdigest()[:16]}\n")

print("=== THREAD retest (sleep control + repeats) ===", flush=True)
# sleep control: sampler with no codec work — need harness support? emulate: encode empty (tiny) with sample
for i in range(3):
    d = run_bytes("0xE05", b"", f"thr_empty_{i}.bin", 1, sample=1)
    print(f"empty sample{i}: base{d.get('threads_base')} maxEnc{d.get('threads_max_enc')} maxDec{d.get('threads_max_dec')}", flush=True)
# repeat 8M mixed decode sampling 6x
inp8 = os.path.join(IN, "sweep_8192K_mixed.bin")
for i in range(6):
    for sel in ["0xE01","0xE05","0xE09"]:
        cmd = [EP, sel, inp8, os.path.join(OUT, f"thr_rep{i}_{sel.replace('0x','')}.bin"), "1", "1"]
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        dd = {}
        for line in p.stdout.splitlines():
            if "=" in line and not line.startswith(" "):
                k, v = line.split("=", 1); dd[k.strip()] = v.strip()
        print(f"rep{i} {sel} 8Mmixed: maxEnc{dd.get('threads_max_enc')} maxDec{dd.get('threads_max_dec')} enc{dd.get('enc_ns_min')} dec{dd.get('dec_ns')}", flush=True)
        with open(os.path.join(LOG, "thread2.log"), "a") as f:
            f.write(f"rep{i} {sel} {dd}\n")
print("FOLLOW DONE", flush=True)
