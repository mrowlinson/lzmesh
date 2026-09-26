#!/usr/bin/env python3
"""M2TAIL consume-1c: 1-byte KO (flip so only) + MRU-leg.
Gate = takes(Q<Q) IDENT. samemr => licensed. Duel+MRU predicts min-tb takeable:
KO winner W vs dp: tb(dp)<tb(W) + W taken => SHADOW; else duel-consistent => GATED.
Coding: dp takeable iff len>=3, or len2 with rep0_KO(Q)==dp. Also base-availability
of W (lcp_base(Q,Q-dw)) to test longest-wins."""
import struct, subprocess, sys, json, glob
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/wt-t2-e05/tmp")
from takedec3 import decode_takes2
OP = [R + "/tmp/portrepo/oracle_probe", "enc"]
VDIRS = [R + "/tmp/umerge2/full/vectors", R + "/tmp/byteexact/rescore-t/vectors",
         R + "/tmp/verify-s/head-full/vectors", R + "/tmp/verify-s/head-hold/vectors"]

def enc(sel, data):
    p = subprocess.run(OP + [sel], input=data, capture_output=True, timeout=300)
    assert p.returncode == 0, p.stderr[:200]
    return p.stdout

def split(b):
    out = []; off = 0
    while off < len(b):
        t = b[off]
        if t == 0xFF:
            out.append(("END", off, 1, 0)); off += 1; break
        elif t == 0x00:
            ds = struct.unpack_from("<I", b, off + 1)[0]
            out.append(("RAW", off, 5 + ds, ds)); off += 5 + ds
        elif t == 0x01:
            ds, bo, fo = struct.unpack_from("<IHH", b, off + 1)
            out.append(("COMP", off, fo + 10, ds)); off += fo + 10
        else:
            out.append(("BAD", off, len(b) - off, 0)); break
    return out

def mb_takes(st):
    out = []; base = 0
    for bi, (typ, off, ln, ds) in enumerate(split(st)):
        if typ == "END":
            break
        if typ != "COMP":
            base += ds; continue
        r = decode_takes2(st[off:off + ln] + b"\xff", 1 if bi == 0 else 0)
        c = 1 if bi == 0 else 0
        for (run, ml, d, isn, slot) in r["takes"]:
            c0 = c
            c += run
            out.append((base + c0, run, ml, d, isn, slot, bi))
            c += ml
        base += ds
    return out

def findvec(bn):
    for vd in VDIRS:
        g = glob.glob(vd + "/" + bn)
        if g:
            return g[0]
    return None

def take_at(T, Q):
    for t in T:
        if t[0] + t[1] == Q:
            return t
    return None

def lcp(a, i, j):
    n = 0; la = len(a)
    while i + n < la and j + n < la and a[i + n] == a[j + n]:
        n += 1
    return n

def lastuse_rep0(T, Q):
    """lastuse + rep0 just before Q (takes order)."""
    lu = {}; recent = [1, 1, 1, 1]
    for i, t in enumerate(T):
        q = t[0] + t[1]
        if q >= Q:
            break
        d, nw, sl = t[3], t[4], t[5]
        lu[d] = i
        if nw:
            recent = [d, recent[0], recent[1], recent[2]]
        elif 0 < sl <= 3:
            tmp = recent[sl]
            for k in range(sl, 0, -1):
                recent[k] = recent[k - 1]
            recent[0] = tmp
    # take index of Q
    qi = next((i for i, t in enumerate(T) if t[0] + t[1] == Q), None)
    return lu, recent, qi

def covering(T, pos):
    for t in T:
        if t[0] <= pos < t[0] + t[1] + t[2]:
            q = t[0] + t[1]
            region = "LIT" if pos < q else f"MATCH-off{pos - q}"
            return t, region
    return None, "NONE"

rows = [json.loads(l) for l in open(R + "/tmp/hint-m2t/q6_ties.jsonl")]
direct = [r for r in rows if r["tb_do"] is not None and r["tb_dp"] is not None]
for r in direct:
    bn, sel = r["cell"], r["sel"]
    m, run, ln, do, dp = r["m"], r["run"], r["len"], r["do"], r["dp"]
    Q = m + run
    so, sp = Q - do, Q - dp
    data = open(findvec(bn), "rb").read()
    To = mb_takes(enc(sel, data))
    ct, region = covering(To, so)
    ko = bytearray(data); ko[so] ^= 0xFF; ko = bytes(ko)
    eo_ko = lcp(ko, Q, so); ep_ko = lcp(ko, Q, sp)
    Tk = mb_takes(enc(sel, ko))
    gate = [x for x in Tk if x[0] + x[1] < Q] == [x for x in To if x[0] + x[1] < Q]
    tk = take_at(Tk, Q)
    samemr = tk is not None and tk[0] == m and tk[1] == run
    lu, recent, qi = lastuse_rep0(Tk, Q)
    luk, _, qik = lastuse_rep0(Tk, Q)
    # tb in KO arm
    qi_k = next((i for i, t in enumerate(Tk) if t[0] + t[1] == Q), None)
    tb = lambda d: (qi_k - luk[d]) if (qi_k is not None and d in luk) else None
    w = tk[3] if tk else None
    baseW = lcp(data, Q, Q - w) if (w and Q - w >= 0) else None
    dp_takeable = (ln >= 3) or (recent[0] == dp)
    ver = "?"
    if samemr and tk[3] == dp:
        ver = "DUEL"
    elif samemr and dp_takeable and tb(dp) is not None and tb(w) is not None and tb(dp) < tb(w):
        ver = "SHADOW(mru-leg)"
    elif samemr and dp_takeable and tb(dp) is not None and tb(w) is not None:
        ver = "GATED(duel-consistent)"
    elif samemr and not dp_takeable:
        ver = "GATED(coding)"
    else:
        ver = "GATED(phase)"
    print(f"{bn} Q={Q} L={ln} do={do}@so{so}({region}) dp={dp}@sp{sp} tb={r['tb_do']}/{r['tb_dp']}")
    print(f"   KO1: eo->0?{eo_ko} ep={ep_ko} gate={gate} take@Q={tk} samemr={samemr}")
    print(f"   rep0_KO={recent[0]} dp_takeable={dp_takeable} tbKO(dp)={tb(dp)} tbKO(W)={tb(w)} baseExt(W)={baseW} => {ver}")
