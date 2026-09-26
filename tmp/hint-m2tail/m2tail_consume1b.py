#!/usr/bin/env python3
"""M2TAIL consume-1b: graft-transplant storedness for dp-srcs (DUEL vs SHADOW).
For candidate S (dp-src) with head H=data[S:S+L] (L=tie len): graft H onto Q2
(proven-evaluated oracle-take Q in (S,Qtie)), unique-writer census, gate =
takes-with-Q<Q2 IDENT. take@Q2 d==Q2-S => STORED (DUEL); else MISS.
Positive control: graft do-head at Q3 (do read at tie => must HIT).
Black-box: oracle_probe + takedec3 + input bytes."""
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

def head_occs(data, H, lo, hi):
    out = []; i = data.find(H, lo, hi)
    while i != -1:
        out.append(i); i = data.find(H, i + 1, hi)
    return out

def probe(data, sel, To, S, L, Qtie, tag):
    """graft data[S:S+L] at up to 4 oracle-take Qs in (S,Qtie). Returns hits list."""
    H = bytes(data[S:S + L])
    cands = []
    for t in To:
        q = t[0] + t[1]
        if S < q < Qtie and q + L <= len(data):
            cands.append((q, t))
    # nearest-after-S x2 + nearest-before-Qtie x2
    cands.sort()
    picks = []
    for q, t in cands[:2]:
        picks.append((q, t))
    for q, t in cands[-2:]:
        if (q, t) not in picks:
            picks.append((q, t))
    res = []
    for (q, t) in picks:
        g = bytearray(data)
        g[q:q + L] = H
        # unique-writer census of H in prefix [:q]
        occ = head_occs(bytes(data), H, 0, q)
        Tg = mb_takes(enc(sel, bytes(g)))
        gate = [x for x in Tg if x[0] + x[1] < q] == [x for x in To if x[0] + x[1] < q]
        tg = take_at(Tg, q)
        hit = tg is not None and tg[3] == q - S and tg[0] == t[0] and tg[1] == t[1]
        # note: take@q may legitimately change len (graft content differs); require same (m,run)+d
        res.append({"q": q, "base_take": t, "occ": occ, "gate": gate,
                    "take": tg, "hit": hit, "tag": tag})
    return res

rows = [json.loads(l) for l in open(R + "/tmp/hint-m2t/q6_ties.jsonl")]
direct = [r for r in rows if r["tb_do"] is not None and r["tb_dp"] is not None]
for r in direct:
    bn, sel = r["cell"], r["sel"]
    m, run, ln, do, dp = r["m"], r["run"], r["len"], r["do"], r["dp"]
    Q = m + run
    so, sp = Q - do, Q - dp
    data = open(findvec(bn), "rb").read()
    To = mb_takes(enc(sel, data))
    print(f"== {bn} Q={Q} L={ln} do={do}@{so} dp={dp}@{sp}")
    rp = probe(data, sel, To, sp, ln, Q, "dp")
    ro = probe(data, sel, To, so, ln, Q, "do-ctl")
    for x in rp + ro:
        t = x["take"]
        ts = f"({t[0]},{t[1]},{t[2]},{t[3]},{t[4]},{t[5]})" if t else "None"
        print(f"   {x['tag']} Q2={x['q']} occ={x['occ'][:6]} gate={x['gate']} take={ts} HIT={x['hit']}")
    hitp = [x for x in rp if x["hit"] and x["gate"]]
    hito = [x for x in ro if x["hit"] and x["gate"]]
    ver = "DUEL" if hitp else ("GATED(no-ctl)" if not hito else "SHADOW")
    print(f"   => dp-HITs={len(hitp)} ctl-HITs={len(hito)} VERDICT={ver}")
