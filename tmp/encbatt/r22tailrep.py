#!/usr/bin/env python3
"""R22 leg2 ARCH-TAILREP: census rep-head-only veto class + synthetic run/tail map.
Out: r22work/tailrep.log. Offline-first: probes vs oracle_probe + port_cli."""
import glob, json, subprocess, os
from collections import Counter

PORT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo"
WORK = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/r22work"
ORACLE = PORT + "/oracle_probe"
PCLI = PORT + "/port_cli"
os.makedirs(WORK, exist_ok=True)

def enc(probe, sel, data):
    p = subprocess.run([probe, "enc", sel], input=data,
                       capture_output=True, timeout=60)
    return p.stdout if p.returncode == 0 else None

def blocks(buf):
    blks = []; pos = 0; n = len(buf)
    while True:
        tag = buf[pos]
        if tag == 0xFF:
            return blks, (pos + 1 == n)
        if tag == 0x00:
            ds = int.from_bytes(buf[pos+1:pos+5], "little")
            blks.append({"tag": "RAW", "ds": ds}); pos += 5 + ds
        elif tag == 0x01:
            ds = int.from_bytes(buf[pos+1:pos+5], "little")
            bo = int.from_bytes(buf[pos+5:pos+7], "little")
            fo = int.from_bytes(buf[pos+7:pos+9], "little")
            f = buf[pos+fo:pos+fo+10]
            blks.append({"tag": "COMP", "ds": ds, "bo": bo, "fo": fo,
                         "modes": int.from_bytes(f[0:2], "little"),
                         "tok": int.from_bytes(f[2:4], "little"),
                         "len": int.from_bytes(f[4:6], "little"),
                         "lit": int.from_bytes(f[6:8], "little"),
                         "dist": int.from_bytes(f[8:10], "little")})
            pos += fo + 10
        else:
            return blks, False

def no_fresh6(s):
    n = len(s)
    if n < 7: return True
    for j in range(2, n):
        for i in range(0, j - 1):
            ml = 0
            while ml < 6 and j + ml < n and s[i+ml] == s[j+ml]:
                ml += 1
            if ml >= 6:
                return False
    return True

def rep_heads(s):
    # port u35_no_rep_take: p in [1,n-2], s[p-1]==s[p]==s[p+1], p<=257 veto
    n = len(s); out = []
    for p in range(1, n - 1):
        if s[p-1] == s[p] == s[p+1] and p <= 257:
            # run length of s[p] spanning p
            r = 1; q = p
            while q + 1 < n and s[q+1] == s[p]:
                r += 1; q += 1
            q = p
            while q - 1 >= 0 and s[q-1] == s[p]:
                r += 1; q -= 1
            out.append((p, r, n - p))
    return out

log = open(WORK + "/tailrep.log", "w")

# --- PART A: census over R21 e01 failset vectors (n<=4096, alphabet+others) ---
cls = Counter(); members = []
vecs = glob.glob(PORT + "/results/encbatt-r21/shard*/vectors/*-0xe01.bin")
log.write(f"vectors-e01: {len(vecs)}\n")
for vf in sorted(vecs):
    d = open(vf, "rb").read()
    n = len(d)
    if n > 4096 or n < 4:
        cls["skip-size"] += 1; continue
    o = enc(ORACLE, "0xe01", d); p = enc(PCLI, "0xe01", d)
    if o is None or p is None:
        cls["enc-fail"] += 1; continue
    ob, ook = blocks(o); pb, pok = blocks(p)
    if not (ook and pok):
        cls["parse-fail"] += 1; continue
    olit = len(ob) == 1 and ob[0]["tag"] == "COMP" and ob[0]["tok"] == 1 \
        and ob[0]["dist"] == 0
    praw = len(pb) == 1 and pb[0]["tag"] == "RAW"
    nf6 = no_fresh6(d); rh = rep_heads(d)
    if olit and praw and nf6 and rh:
        cls["REPHEAD-ONLY"] += 1
        members.append((vf.split("/")[-1], n, rh, len(o), len(p)))
    elif olit and praw:
        cls[f"olit-praw-other-nf6={nf6}-rh={len(rh)}"] += 1
    else:
        cls["other-shape"] += 1
log.write(f"census: {dict(cls)}\n")
for m in members:
    log.write(f"  MEMBER {m[0]} n={m[1]} heads[P,run,tail]={m[2]} o={m[3]} p={m[4]}\n")
print("census:", dict(cls), flush=True)
for m in members:
    print("  MEMBER", m[0], "n=", m[1], "heads=", m[2], "o=", m[3], "p=", m[4], flush=True)

# --- PART B: synthetic run x tail map (L1, P-vis step1 zone) ---
ALPHA = [0x53, 0xB4, 0xA1, 0x34]  # s02-like 4-symbol compressible base
RUNV = 0xA1  # run value inside alphabet (mirrors s02)

def synth(P, r, t, seed=0x51):
    # prefix/tail: LCG over 4-symbol alphabet (compressible -> HUF kept);
    # run RUNV x r at P; neighbors forced != RUNV; no other run-3; no fresh6
    for attempt in range(200):
        x = (seed + attempt * 7919) & 0x7fffffff
        def nxt():
            nonlocal x
            x = (x * 1103515245 + 12345) & 0x7fffffff
            return ALPHA[(x >> 16) % 4]
        pre = bytearray()
        while len(pre) < P:
            b = nxt()
            if len(pre) < 2 or not (pre[-1] == b and pre[-2] == b):
                pre.append(b)
        tail = bytearray()
        while len(tail) < t:
            b = nxt()
            if len(tail) < 2 or not (tail[-1] == b and tail[-2] == b):
                tail.append(b)
        if P >= 1 and pre[-1] == RUNV:
            pre[-1] = 0x53 if RUNV != 0x53 else 0xB4
        if t >= 1 and tail[0] == RUNV:
            tail[0] = 0x34 if RUNV != 0x34 else 0x53
        d = bytes(pre) + bytes([RUNV]) * r + bytes(tail)
        if not no_fresh6(d):
            continue
        rh = rep_heads(d)
        # r>=3: exactly the intended head(s) inside run span, run==r.
        # r==2: no heads anywhere (control: veto must not fire).
        if r == 2 and not rh:
            return d, rh
        if r >= 3 and rh and all(rr == r for _, rr, _ in rh) \
                and all(P - 1 <= p <= P + r - 1 for p, _, _ in rh):
            return d, rh
    raise AssertionError(("no-clean-synth", P, r, t))

log.write("MAP r\\t: tok count (o=oracle tok or RAW, p=port tok or RAW)\n")
print("RUNxTAIL map P=12: rows r=2..8, cols t=2..12 (o-tok/p-tok, R=RAW)", flush=True)
hdr = "r\\t " + " ".join(f"{t:>5}" for t in range(2, 13))
log.write(hdr + "\n"); print(hdr, flush=True)
for r in range(2, 9):
    row = []
    for t in range(2, 13):
        P = 12
        d, rh = synth(P, r, t)
        o = enc(ORACLE, "0xe01", d); p = enc(PCLI, "0xe01", d)
        ob, _ = blocks(o); pb, _ = blocks(p)
        os = "R" if ob[0]["tag"] == "RAW" else str(ob[0]["tok"])
        ps = "R" if pb[0]["tag"] == "RAW" else str(pb[0]["tok"])
        # flag multi-block
        if len(ob) > 1: os += "M"
        if len(pb) > 1: ps += "M"
        row.append(f"{os}/{ps}")
    line = f"{r:>3} " + " ".join(f"{c:>5}" for c in row)
    log.write(line + "\n"); print(line, flush=True)
log.close()
print("wrote", WORK + "/tailrep.log", flush=True)
