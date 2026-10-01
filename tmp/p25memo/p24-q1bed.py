#!/usr/bin/env python3
"""p24-memo A1: take-interior visibility grid (oracle vs port, e09).

Take at m (len L in {8,16,32}, NEW/REP), downstream q=m+L+gap (gap 4/64).
Interior i shares 8-byte key H with an older writer (mid/last: planted o
NEWER than take source; first: take source itself, o dropped to avoid
shadowing m's take). q matches i for 10 (lastxgap4: 5 via h2, overlap).
Classify per side by take dist at q: HIT-INTERIOR (q-i) / HOLD-OLDER /
VOID. Dual-side control: take at m len>=L + sel-class; REP: gapped primer
[m-48,m-16)@2000 + take-free random gap [m-16,m).
"""
import os
import random
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PORT_CLI = os.path.join(HERE, "port_cli")
ORACLE = os.path.join(HERE, "oracle_probe")
PROBE = os.path.join(HERE, "p24probe")

P0 = 131072
D = 2000
O_OFF = 101         # o = m-D+L+O_OFF (q-o != D: breaks rep-masking)
K = 48
TEXT = None


def run(cmd, data, env=None):
    e = dict(os.environ)
    if env:
        e.update(env)
    return subprocess.run(cmd, input=data, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, env=e)


def gettext():
    global TEXT
    if TEXT is None:
        TEXT = open(os.path.join(HERE, "..", "..", "port", "bench",
                                 "corpus", "text-256k.bin"), "rb").read()
    return TEXT


def takes_of(blob):
    df = os.path.join(HERE, "a1.dump.tmp")
    if os.path.exists(df):
        os.remove(df)
    p = run([PROBE, "dec", "e09"], blob, env={"LZMESH_DUMP": df})
    assert p.returncode == 0, p.returncode
    out = []
    for ln in open(df):
        f = ln.split()
        if f[0] == "M":
            out.append((int(f[1]) + int(f[2]), int(f[4]), int(f[3]),
                        int(f[5])))
    os.remove(df)
    return out


def take_at(takes, P):
    for (m, t, d, s) in takes:
        if m == P:
            return (t, d, s)
        if m < P < m + t:
            return ("COVERED", None, None)
    return ("LIT", None, None)


def fresh_H(rng):
    text = gettext()
    while True:
        H = bytes(rng.randrange(256) for _ in range(8))
        if H not in text:
            return H


def build(P, L, ioff, gap, rep):
    seed = (P * 131 + L * 17 + ioff * 13 + gap + (999 if rep else 0)) & 0xFFFFFFFF
    rng = random.Random(seed)
    text = gettext()
    buf = bytearray(text)
    m = P
    i = m + ioff
    q = m + L + gap
    first = (ioff == 0)
    len5 = (ioff == L - 1 and gap == 4) or \
        os.environ.get("P24_LEN5FORCE") == "1"
    o = m - D + L + O_OFF if not first else None
    older = m - D if first else o
    assert q + 12 < len(buf)
    if o is not None:
        assert o + 20 < m - (48 if rep else 0)
    H = fresh_H(rng)
    C = bytearray(rng.randrange(256) for _ in range(L + 8))
    C[ioff:ioff + 8] = H
    buf[m - D:m - D + L] = C[:L]
    buf[m:m + L] = C[:L]
    buf[m + L] = (buf[m - D + L] + 1) % 256  # take ends at L
    for j in range(m + L + 1, q + 12):
        buf[j] = rng.randrange(256)
    # Re-assert H AFTER cap-guard/filler (H spans take end for mid-L8/last;
    # without this the key is clobbered -> artifactual HOLD. Traced 2026-10-01.)
    buf[i:i + 8] = H
    if len5 and ioff == L - 1 and gap == 4:
        pass  # q-plant below clobbers H[5:8] by design (h2 len-5 arm)
    if o is not None:
        buf[o:o + 8] = H
    # q plant
    if len5:
        buf[q:q + 5] = H[:5]
        buf[q + 5] = (H[5] + 1) % 256  # len 5 vs both i-key(h2) and o
    else:
        i8 = bytes(buf[i + 8:i + 10])
        if q == i + 8:  # mid-L8-gap4 exact overlap: self-consistent E2
            i8 = H[0:2]
        buf[q:q + 8] = H
        buf[q + 8:q + 10] = i8
        buf[q + 10] = (buf[i + 10] + 1) % 256
        if o is not None and buf[o + 8] == buf[q + 8]:
            buf[o + 8] = (buf[q + 8] + 1) % 256
    if rep:
        pp, PL = m - 48, 32
        PC = bytes(rng.randrange(256) for _ in range(PL))
        buf[pp - D:pp - D + PL] = PC
        buf[pp:pp + PL] = PC
        buf[pp - 1] = (buf[pp - D - 1] + 5) % 256
        for j in range(pp + PL, m):
            buf[j] = rng.randrange(256)
    return bytes(buf), m, i, q, older


def classify(tk, P, i, older):
    r = take_at(tk, P)
    if r[0] in ("COVERED", "LIT"):
        return r[0], r
    t, d, s = r
    if d == P - i:
        return "HIT-INTERIOR", r
    if d == P - older:
        return "HOLD-OLDER", r
    return "VOID-DIST", r


def one_cell(L, iname, ioff, gap, rep):
    for k in range(K):
        P = P0 + (k * 37 + L * 101 + ioff * 11 + gap * 3 + (7 if rep else 0)) % 60000
        data, m, i, q, older = build(P, L, ioff, gap, rep)
        po = run([PORT_CLI, "enc", "e09"], data)
        oo = run([ORACLE, "enc", "e09"], data)
        if po.returncode != 0 or oo.returncode != 0:
            continue
        ptk, otk = takes_of(po.stdout), takes_of(oo.stdout)
        pm, om = take_at(ptk, m), take_at(otk, m)
        ok = True
        for tk_ in (pm, om):
            if tk_[0] in ("COVERED", "LIT") or tk_[0] < L:
                ok = False
            elif rep and tk_[2] != 0:
                ok = False
            elif (not rep) and tk_[2] < 4:
                ok = False
        if rep and ok:
            for tk_ in (ptk, otk):
                pr = take_at(tk_, m - 48)
                if pr[0] in ("COVERED", "LIT") or pr[0] != 32 or pr[1] != D:
                    ok = False
                if any(m - 16 <= t[0] < m for t in tk_):
                    ok = False
        if not ok:
            continue
        pc, pr = classify(ptk, q, i, older)
        oc, or_ = classify(otk, q, i, older)
        if pc != "HIT-INTERIOR" and pc != "HOLD-OLDER":
            continue
        if oc != "HIT-INTERIOR" and oc != "HOLD-OLDER":
            continue
        return {"P": P, "pm": pm, "om": om, "pc": pc, "pr": pr,
                "oc": oc, "or": or_, "k": k}
    return None


def main():
    L = []
    n_hit_p = n_hit_o = n_hold_p = n_hold_o = n_void = n_agree = tot = 0
    for rep in (False, True):
        for LL in (8, 16, 32):
            for iname, ioff in (("first", 0), ("mid", LL // 2), ("last", LL - 1)):
                for gap in (4, 64):
                    r = one_cell(LL, iname, ioff, gap, rep)
                    tag = f"L={LL} {iname} gap={gap} {'REP' if rep else 'NEW'}"
                    if r is None:
                        n_void += 1
                        L.append(f"{tag}: VOID(K exhausted)")
                        continue
                    tot += 1
                    n_hit_p += r["pc"] == "HIT-INTERIOR"
                    n_hit_o += r["oc"] == "HIT-INTERIOR"
                    n_hold_p += r["pc"] == "HOLD-OLDER"
                    n_hold_o += r["oc"] == "HOLD-OLDER"
                    ag = "AGREE" if r["pc"] == r["oc"] else "SPLIT"
                    n_agree += r["pc"] == r["oc"]
                    L.append(f"{tag}@P={r['P']}(k={r['k']}): "
                             f"port-tkm={r['pm']} {r['pc']}{r['pr']} | "
                             f"orac-tkm={r['om']} {r['oc']}{r['or']} {ag}")
    L.append(f"SUMMARY: cells={tot} void={n_void} agree={n_agree} "
             f"portHIT={n_hit_p} portHOLD={n_hold_p} "
             f"oracHIT={n_hit_o} oracHOLD={n_hold_o}")
    open(os.path.join(HERE, "a1.sum"), "w").write("\n".join(L) + "\n")
    print("\n".join(L), flush=True)


if __name__ == "__main__":
    sys.exit(main())
