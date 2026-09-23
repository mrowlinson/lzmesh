#!/usr/bin/env python3
# followup2.py — F2b overwrite forensics, F3b NULL threshold bisection.
import os, re, subprocess, json

HERE = os.path.dirname(os.path.abspath(__file__))
PROBE = os.path.join(HERE, "enc029_probe")
INDIR = os.path.join(HERE, "inputs")
LOG = open(os.path.join(HERE, "logs", "followup2_raw.log"), "w")
def log(s): LOG.write(s + "\n"); LOG.flush()
def run(args, timeout=120):
    try:
        p = subprocess.run(args, capture_output=True, text=True, timeout=timeout)
        return p.returncode, (p.stdout or "").strip(), (p.stderr or "").strip()
    except subprocess.TimeoutExpired:
        return -99, "", "TIMEOUT"
def parse(line): return dict(re.findall(r"(\w+)=([^\s]+)", line))

inpath = {"empty": "@empty", "1B": f"{INDIR}/in_1B_A.bin", "100B_text": f"{INDIR}/in_100B_text.bin",
          "4KB_rand": f"{INDIR}/in_4KB_rand.bin", "64KB_zeros": f"{INDIR}/in_64KB_zeros.bin",
          "300KB_mixed": f"{INDIR}/in_300KB_mixed.bin"}
L5 = 0xE05
wantmap = {"1B": 7, "100B_text": 75, "4KB_rand": 4102, "64KB_zeros": 27, "300KB_mixed": 100113, "empty": 1}

print("=== F2b-1: canary variation (extent disambiguation) ===")
for iname, can in [("1B", "0x00"), ("1B", "0xFF"), ("4KB_rand", "0x00"), ("4KB_rand", "0xFF"),
                   ("300KB_mixed", "0x00"), ("100B_text", "0x00")]:
    want = wantmap[iname]
    raw = os.path.join(HERE, f"f2b_{iname}_{can}.raw")
    rc, out, err = run([PROBE, hex(L5), inpath[iname], str(want + 64), f"--rawdump={raw}", f"--canary={can}"])
    log(f"[F2b] {iname} can={can} rc={rc} out={out}")
    d = parse(out); got = open(raw, "rb").read()
    ret = int(d.get("ret", "-1")); cb = int(can, 0)
    tail = got[ret:ret + 24]
    n_beyond = sum(1 for b in got[ret:] if b != cb)
    print(f"{iname} can={can}: ret={ret} touched={d.get('touched')} n_beyond={n_beyond} tail24={tail.hex()}")

print("=== F2b-2: determinism 3x (beyond bytes stable?) ===")
for iname in ["1B", "4KB_rand", "300KB_mixed"]:
    want = wantmap[iname]; tails = []
    for i in range(3):
        raw = os.path.join(HERE, f"f2b_det_{iname}_{i}.raw")
        rc, out, err = run([PROBE, hex(L5), inpath[iname], str(want + 64), f"--rawdump={raw}"])
        got = open(raw, "rb").read(); tails.append(got[want:want + 16].hex())
    print(f"{iname}: {tails} stable={len(set(tails)) == 1}")

print("=== F2b-3: min room for beyond-write (bisect room 1..12) ===")
for iname in ["1B", "4KB_rand", "300KB_mixed"]:
    want = wantmap[iname]; row = []
    for room in range(1, 13):
        raw = os.path.join(HERE, f"f2b_room_{iname}_{room}.raw")
        rc, out, err = run([PROBE, hex(L5), inpath[iname], str(want + room), f"--rawdump={raw}"])
        log(f"[F2b-room] {iname} room={room} rc={rc} out={out}")
        got = open(raw, "rb").read()
        n_beyond = sum(1 for b in got[want:] if b != 0xA5)
        row.append(f"{room}:{n_beyond}")
    print(f"{iname} (want={want}): " + " ".join(row))

print("=== F2b-4: beyond bytes vs src correlation ===")
for iname in ["1B", "4KB_rand", "300KB_mixed"]:
    want = wantmap[iname]
    got = open(os.path.join(HERE, f"f2b_det_{iname}_0.raw"), "rb").read()
    beyond = got[want:want + 16]
    src = open(inpath[iname], "rb").read()
    print(f"{iname}: beyond={beyond.hex()} src_head={src[:16].hex()} src_tail={src[-16:].hex()}")
    # search beyond[0:4] in src?
    print(f"   beyond[0:4]={beyond[:4].hex()} found_in_src_at={src.find(beyond[:4])}")

print("=== F3b: NULL threshold bisection (predict T=src+6) ===")
for iname, slen in [("100B_text", 100), ("64KB_zeros", 65536), ("300KB_mixed", 300000)]:
    pred = slen + 6
    lo_known_ret0, hi_known_crash = None, None
    # establish brackets from prior: ret0 at 83/54/200226, crash at 150/1M/1M
    cands = sorted(set([pred - 2, pred - 1, pred, pred + 1, pred + 2]))
    row = {}
    for s in cands:
        rc, out, err = run([PROBE, hex(L5), inpath[iname], str(s), "--null-dst"])
        d = parse(out) if rc == 0 else {}
        row[s] = (rc, d.get("ret"))
        log(f"[F3b] {iname} null,{s} rc={rc} out={out}")
    print(f"{iname} pred_T={pred}: " + " ".join(f"{s}:{'CRASH' if v[0] != 0 else 'ret'+str(v[1])}" for s, v in sorted(row.items())))
    # if pred not the edge, widen search
    states = ["CRASH" if v[0] != 0 else "ret0" for v in row.values()]
    if len(set(states)) < 2:
        print(f"   no edge in window — widening")
        for s in [pred - 100, pred - 10, pred + 10, pred + 100, pred + 1000]:
            if s < 0: continue
            rc, out, err = run([PROBE, hex(L5), inpath[iname], str(s), "--null-dst"])
            d = parse(out) if rc == 0 else {}
            log(f"[F3b-wide] {iname} null,{s} rc={rc} out={out}")
            print(f"   {s}: {'CRASH' if rc != 0 else 'ret' + str(d.get('ret'))}")
LOG.close()
print("FOLLOWUP2 DONE")
