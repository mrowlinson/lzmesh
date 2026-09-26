#!/usr/bin/env python3
"""M2TAIL t-consume-1: per-row DUEL vs SHADOW via kill-oracle-src (KO) + kill-port-src (KP).
Row (m,run,len,do,dp): KO flips do-src head bytes; gate = oracle takes-before-Q IDENT.
KO oracle take@Q: d==dp -> DUEL; else -> SHADOW (record fall). KP = control.
Black-box: oracle_probe + takedec3 + input bytes. No port/src."""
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

def lcp(a, i, j):
    n = 0; la = len(a)
    while i + n < la and j + n < la and a[i + n] == a[j + n]:
        n += 1
    return n

def findvec(bn):
    for vd in VDIRS:
        for vf in glob.glob(vd + "/" + bn):
            return vf
    return None

def take_at(T, Q):
    for t in T:
        if t[0] + t[1] == Q:
            return t
    return None

def beforeQ(T, Q):
    return [t for t in T if t[0] + t[1] < Q]

rows = [json.loads(l) for l in open(R + "/tmp/hint-m2t/q6_ties.jsonl")]
direct = [r for r in rows if r["tb_do"] is not None and r["tb_dp"] is not None]
print(f"direct rows: {len(direct)}")
for r in direct:
    bn, sel = r["cell"], r["sel"]
    m, run, ln, do, dp = r["m"], r["run"], r["len"], r["do"], r["dp"]
    Q = m + run
    so, sp = Q - do, Q - dp
    vf = findvec(bn)
    data = open(vf, "rb").read()
    To = mb_takes(enc(sel, data))
    t0 = take_at(To, Q)
    ok0 = t0 and t0[2] == ln and t0[3] == do
    # KO: flip 3 head bytes at so (break do-match); check overlap with sp-match + Q
    ko = bytearray(data)
    nb = min(3, ln)
    for k in range(nb):
        ko[so + k] ^= 0xFF
    # verify KO broke do but kept dp
    eo_ko = lcp(ko, Q, so); ep_ko = lcp(ko, Q, sp)
    overlap = not (so + nb <= sp or sp + ln <= so or so >= Q or Q > so)
    # Q-head overlap: KO region vs Q..Q+ln
    qhit = not (so + nb <= Q or so >= Q + ln)
    Tk = mb_takes(enc(sel, bytes(ko)))
    gate = beforeQ(Tk, Q) == beforeQ(To, Q)
    editlo = min(so, sp)
    gate2 = [t for t in Tk if t[0] + t[1] + t[2] <= editlo] == [t for t in To if t[0] + t[1] + t[2] <= editlo]
    tk = take_at(Tk, Q)
    # KP control: flip sp head
    kp = bytearray(data)
    for k in range(nb):
        kp[sp + k] ^= 0xFF
    eo_kp = lcp(kp, Q, so); ep_kp = lcp(kp, Q, sp)
    Tp = mb_takes(enc(sel, bytes(kp)))
    gatep = beforeQ(Tp, Q) == beforeQ(To, Q)
    tp = take_at(Tp, Q)
    verdict = "?"
    # verdict rule: same (m,run) evaluated at Q => phase preserved => read is licensed
    samemr = tk is not None and tk[0] == m and tk[1] == run
    if samemr and tk[3] == dp:
        verdict = "DUEL"
    elif samemr:
        verdict = "SHADOW"
    else:
        verdict = "GATED"
    print(f"{bn} Q={Q} len={ln} do={do}(src{so}) dp={dp}(src{sp}) tb={r['tb_do']}/{r['tb_dp']} newo={r['newo']}")
    print(f"   base@Q ok={ok0} {t0}")
    print(f"   KO: eo {r['ext']}->{eo_ko} ep {r['ext']}->{ep_ko} overlap={overlap} qhit={qhit} gate={gate}/{gate2} samemr={samemr} take@Q={tk} => {verdict}")
    print(f"   KP: eo {r['ext']}->{eo_kp} ep {r['ext']}->{ep_kp} gate={gatep} take@Q={tp}")
