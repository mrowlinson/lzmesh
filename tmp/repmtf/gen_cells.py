#!/usr/bin/env python3
"""gen_cells.py — build repmtf probe inputs. All-RAW design (counts<=10).
Setup: 48B patterns at distances d (gaps d-48). Suffix: gap+plants+Q+trailer.
Writes cells/<name>.bin + manifest.json under tmp/repmtf/."""
import json, os, random, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CELLS = os.path.join(HERE, "cells")
PLEN = 48
TRAIL = 64

def rbytes(rng, n):
    return bytes(rng.randrange(256) for _ in range(n))

def count_occ(data, needle):
    c, i = 0, 0
    while True:
        i = data.find(needle, i)
        if i < 0:
            return c
        c += 1
        i += 1

class Fail(Exception):
    pass

def need(cond, msg):
    if not cond:
        raise Fail(msg)

def build_setup(rng, ds, f0len=8):
    """Returns (buf(bytearray), offs). offs[i] = (o_orig, o_rep). E = end."""
    buf = bytearray()
    buf += rbytes(rng, f0len)
    offs = []
    for d in ds:
        o = len(buf)
        pat = rbytes(rng, PLEN)
        buf += pat
        gap = d - PLEN
        need(gap >= 0, "gap<0")
        buf += rbytes(rng, gap)
        need(len(buf) - o == d, "dist math")
        buf += pat  # repeat
        offs.append((o, o + d))
    return buf, offs

def recents_before(ds, i):
    r = [1, 1, 1, 1]
    for k in range(i):
        dk = ds[k]
        r = [dk, r[0], r[1], r[2]]
    return r

def enforce_setup(buf, ds, offs, rng):
    # rep-miss at each setup match (first-byte differ for each searched distinct r)
    for i, d in enumerate(ds):
        M = offs[i][1]
        C = offs[i][0]
        for r in set(recents_before(ds, i)[0:3]):
            need(M - r >= 0, "setup src<0")
            if buf[M - r] == buf[M]:
                buf[M - r] ^= 0xFF
                if buf[M - r] == buf[M]:
                    buf[M - r] ^= 0x01
        # anti-backward-extension
        if buf[M - 1] == buf[C - 1]:
            buf[M - 1] ^= 0xFF
            if buf[M - 1] == buf[C - 1]:
                buf[M - 1] ^= 0x01
        # cap forward length at PLEN
        if buf[M + PLEN] == buf[C + PLEN]:
            buf[M + PLEN] ^= 0xFF
            if buf[M + PLEN] == buf[C + PLEN]:
                buf[M + PLEN] ^= 0x01

def verify_setup(buf, ds, offs):
    for i, d in enumerate(ds):
        M = offs[i][1]
        C = offs[i][0]
        need(bytes(buf[C:C + PLEN]) == bytes(buf[M:M + PLEN]), f"setup{i} pair")
        for r in set(recents_before(ds, i)[0:3]):
            need(buf[M - r] != buf[M], f"setup{i} rep-miss r={r}")
        need(buf[M - 1] != buf[C - 1], f"setup{i} backext")
        need(buf[M + PLEN] != buf[C + PLEN], f"setup{i} fwdcap")

def add_suffix_rep(buf, rng, ds, offs, target_d, plant_len, q_extra=0, fresh=False, pat_idx=None):
    """Plant+Q suffix for rep re-request. Q len = 8+q_extra. Returns (R,S,Q)."""
    E = len(buf)
    G = target_d
    R = E + G
    S = R - target_d  # == E
    if fresh:
        Q = rbytes(rng, 8 + q_extra)
    else:
        pj = bytes(buf[offs[pat_idx][0]:offs[pat_idx][0] + PLEN])
        Q = pj[:8 + q_extra]
    gap = bytearray(rbytes(rng, G))
    # plant at gap[0:L]
    gap[0:plant_len] = Q[:plant_len]
    buf2 = bytearray(buf) + gap + bytearray(Q) + bytearray(rbytes(rng, TRAIL))
    return buf2, R, S, bytes(Q)

def add_suffix_tie(buf, rng, plants, Q, G):
    """plants: list of (dist_from_R, plant_len). Q bytes. Returns (buf2,R,Ss)."""
    E = len(buf)
    R = E + G
    gap = bytearray(rbytes(rng, G))
    Ss = []
    for (d, L) in plants:
        S = R - d
        need(S >= E, "tie plant before E")
        o = S - E
        need(o + L <= G, "tie plant overrun")
        gap[o:o + L] = Q[:L]
        Ss.append(S)
    buf2 = bytearray(buf) + gap + bytearray(Q) + bytearray(rbytes(rng, TRAIL))
    return buf2, R, Ss

def add_suffix_new(buf, rng, ds, offs, qlen, G):
    """No-plant suffix for evicted-distance new. Q=P1 prefix."""
    E = len(buf)
    R = E + G
    Q = bytes(buf[offs[0][0]:offs[0][0] + qlen])
    buf2 = bytearray(buf) + bytearray(rbytes(rng, G)) + bytearray(Q) + bytearray(rbytes(rng, TRAIL))
    return buf2, R, bytes(Q)

def matchlen(a, i, b, j, cap=64):
    n = 0
    while n < cap and i + n < len(a) and j + n < len(b) and a[i + n] == b[j + n]:
        n += 1
    return n

# ---------------- cell builders: each returns (buf, manifest) or raises Fail ----

def c_rep(rng, name, ds, target_d, pat_idx, G=None, plant_len=8, qlen=8, fresh=False):
    buf, offs = build_setup(rng, ds)
    E = len(buf)
    G = target_d if G is None else G
    need(G >= target_d, "G<target")
    R = E + G
    S = R - target_d
    if fresh:
        Q = rbytes(rng, qlen)
        need(count_occ(bytes(buf), Q) == 0, "freshQ in setup")
    else:
        Q = bytes(buf[offs[pat_idx][0]:offs[pat_idx][0] + qlen])
    gap = bytearray(rbytes(rng, G))
    o = S - E
    gap[o:o + plant_len] = Q[:plant_len]
    buf = buf + gap + bytearray(Q) + bytearray(rbytes(rng, TRAIL))
    # enforce: plant end + miss others + setup rules
    L = plant_len
    need(buf[S:S + L] == Q[:L], "plant content")
    if buf[S + L] == buf[R + L]:
        buf[S + L] ^= 0xFF
        if buf[S + L] == buf[R + L]:
            buf[S + L] ^= 0x01
    # rep-slot misses for non-target searched slots (patch if in gap else verify)
    rec = [ds[-1], ds[-2] if len(ds) > 1 else 1, ds[-3] if len(ds) > 2 else 1]
    # map: slot0 = most recent = ds[-1]; slot1 = ds[-2]; slot2 = ds[-3]
    for slot, r in enumerate(rec):
        if r == target_d:
            continue
        need(R - r >= 0, "miss src<0")
        if R - r >= E and R - r < R:
            if buf[R - r] == buf[R]:
                buf[R - r] ^= 0xFF
                if buf[R - r] == buf[R]:
                    buf[R - r] ^= 0x01
    enforce_setup(buf, ds, offs, rng)
    # verify all
    verify_setup(buf, ds, offs)
    need(matchlen(buf, S, buf, R) == L, f"rep matchlen != {L}")
    for slot, r in enumerate(rec):
        if r == target_d:
            continue
        need(buf[R - r] != buf[R], f"rep miss slot{slot} r={r}")
    if fresh:
        exp = 1 + (1 if plant_len == qlen else 0)
        need(count_occ(bytes(buf), Q) == exp, "freshQ count")
    # plant-as-literals safety: plant must not match setup for >=9
    if not fresh:
        pj_o = offs[pat_idx][0]
        ml = matchlen(buf, S, buf, pj_o)
        ml2 = matchlen(buf, S, buf, offs[pat_idx][1])
        need(max(ml, ml2) < 9, "plant longmatch")
    return buf, dict(name=name, E=E, R=R, S=S, Q=Q.hex(), qlen=qlen,
                     plant_len=L, G=G, ds=ds, offs=offs)

def c_tie(rng, name, ds, plants, qlen=8):
    # plants: [(slot, dist, len)]
    buf, offs = build_setup(rng, ds)
    E = len(buf)
    G = max(d for _, d, _ in plants)
    Q = rbytes(rng, qlen)
    need(count_occ(bytes(buf), Q) == 0, "tieQ in setup")
    gap = bytearray(rbytes(rng, G))
    R = E + G
    Ss = []
    for (slot, d, L) in plants:
        S = R - d
        need(S >= E, "tie S<E")
        o = S - E
        gap[o:o + L] = Q[:L]
        Ss.append(S)
    buf = buf + gap + bytearray(Q) + bytearray(rbytes(rng, TRAIL))
    for (slot, d, L), S in zip(plants, Ss):
        if buf[S + L] == buf[R + L]:
            buf[S + L] ^= 0xFF
            if buf[S + L] == buf[R + L]:
                buf[S + L] ^= 0x01
    # miss slots not in tie (searched 0..2)
    rec = [ds[-1], ds[-2] if len(ds) > 1 else 1, ds[-3] if len(ds) > 2 else 1]
    tied = set(slot for slot, _, _ in plants)
    for slot, r in enumerate(rec):
        if slot in tied:
            continue
        need(R - r >= 0, "tie miss<0")
        if R - r >= E and R - r < R:
            if buf[R - r] == buf[R]:
                buf[R - r] ^= 0xFF
                if buf[R - r] == buf[R]:
                    buf[R - r] ^= 0x01
    # second plant must not long-match first plant (>=9)
    if len(Ss) == 2:
        a, b = sorted(Ss)
        if matchlen(buf, b, buf, a) >= 9:
            buf[b + 8] ^= 0xFF
    enforce_setup(buf, ds, offs, rng)
    verify_setup(buf, ds, offs)
    for (slot, d, L), S in zip(plants, Ss):
        need(matchlen(buf, S, buf, R) == L, f"tie slot{slot} len")
    for slot, r in enumerate(rec):
        if slot in tied:
            continue
        need(buf[R - r] != buf[R], f"tie miss slot{slot}")
    nfull = sum(1 for _, _, L in plants if L == qlen)
    need(count_occ(bytes(buf), Q) == nfull + 1, "tieQ count")
    if len(Ss) == 2:
        a, b = sorted(Ss)
        need(matchlen(buf, b, buf, a) < 9, "plant-plant long")
    return buf, dict(name=name, E=E, R=R, Ss=Ss,
                     plants=[dict(slot=s, d=d, L=L) for s, d, L in plants],
                     Q=Q.hex(), G=G, ds=ds, offs=offs)

def c_new(rng, name, ds, qlen, G):
    buf, offs = build_setup(rng, ds)
    E = len(buf)
    R = E + G
    Q = bytes(buf[offs[0][0]:offs[0][0] + qlen])
    buf = buf + bytearray(rbytes(rng, G)) + bytearray(Q) + bytearray(rbytes(rng, TRAIL))
    # anti-backext vs both candidates
    for C in (offs[0][0], offs[0][1]):
        if buf[R - 1] == buf[C - 1]:
            buf[R - 1] ^= 0xFF
            if buf[R - 1] == buf[C - 1]:
                buf[R - 1] ^= 0x01
    # cap forward
    pnext = buf[offs[0][0] + qlen]
    need(buf[offs[0][1] + qlen] == pnext, "P1 pair fwd")
    if buf[R + qlen] == pnext:
        buf[R + qlen] ^= 0xFF
        if buf[R + qlen] == pnext:
            buf[R + qlen] ^= 0x01
    rec = [ds[-1], ds[-2] if len(ds) > 1 else 1, ds[-3] if len(ds) > 2 else 1]
    for slot, r in enumerate(rec):
        need(R - r >= 0, "new miss<0")
        if R - r >= E and R - r < R:
            if buf[R - r] == buf[R]:
                buf[R - r] ^= 0xFF
                if buf[R - r] == buf[R]:
                    buf[R - r] ^= 0x01
    enforce_setup(buf, ds, offs, rng)
    verify_setup(buf, ds, offs)
    for slot, r in enumerate(rec):
        need(buf[R - r] != buf[R], f"new miss slot{slot}")
    need(matchlen(buf, R, buf, offs[0][0]) == qlen, "new len@o1")
    need(matchlen(buf, R, buf, offs[0][1]) == qlen, "new len@o1p")
    need(buf[R - 1] != buf[offs[0][0] - 1] and buf[R - 1] != buf[offs[0][1] - 1], "new backext")
    # +1/+2 rep0 miss (lazy safety, verify-only)
    need(buf[R + 1 - rec[0]] != buf[R + 1], "+1rep0")
    need(buf[R + 2 - rec[0]] != buf[R + 2], "+2rep0")
    # Q[1:] appears exactly 3x (o1+1, o1'+1, R+1)
    need(count_occ(bytes(buf), Q[1:]) == 3, "Q1 count!=3")
    return buf, dict(name=name, E=E, R=R, Q=Q.hex(), qlen=qlen, G=G, ds=ds, offs=offs)

SPECS = [
    ("A1", lambda rng: c_tie(rng, "A1", [64, 128, 192, 256], [(0, 256, 8), (1, 192, 8)])),
    ("A2", lambda rng: c_tie(rng, "A2", [64, 128, 192, 256], [(0, 256, 5), (1, 192, 8)])),
    ("A3", lambda rng: c_tie(rng, "A3", [64, 128, 192, 256], [(1, 192, 8), (2, 128, 8)])),
    ("A4", lambda rng: c_tie(rng, "A4", [64, 128, 192, 256], [(1, 192, 5), (2, 128, 8)])),
    ("B1", lambda rng: c_rep(rng, "B1", [64, 128, 192, 256], 256, 3)),
    ("B2", lambda rng: c_rep(rng, "B2", [64, 128, 192, 256], 192, 2)),
    ("B3", lambda rng: c_rep(rng, "B3", [64, 128, 192, 256], 128, 1)),
    ("B4", lambda rng: c_new(rng, "B4", [64, 128, 192, 256], 12, 64)),
    ("C1", lambda rng: c_rep(rng, "C1", [64, 128, 192], 64, 0)),
    ("C2", lambda rng: c_new(rng, "C2", [64, 128, 192, 256], 16, 64)),
    ("CTL1", lambda rng: c_rep(rng, "CTL1", [128], 128, 0, plant_len=5, fresh=True)),
    ("CTL2", lambda rng: c_rep(rng, "CTL2", [64, 128], 64, 0, plant_len=5, qlen=8, fresh=True)),
]

def main():
    man = {}
    base = 1000
    for idx, (name, fn) in enumerate(SPECS):
        ok = False
        for att in range(50):
            rng = random.Random(base + idx * 1000 + att)
            try:
                buf, m = fn(rng)
                # first-byte distinctness
                need(len({buf[0], buf[1], buf[2]}) == 3, "first3")
                m["seed"] = base + idx * 1000 + att
                m["attempt"] = att
                m["len"] = len(buf)
                with open(os.path.join(CELLS, name + ".bin"), "wb") as f:
                    f.write(bytes(buf))
                man[name] = m
                print(f"{name}: seed={m['seed']} att={att} len={len(buf)} R={m.get('R')} E={m.get('E')}")
                ok = True
                break
            except Fail as e:
                last = e
                continue
        if not ok:
            print(f"{name}: FAILED: {last}")
            sys.exit(1)
    with open(os.path.join(HERE, "manifest.json"), "w") as f:
        json.dump(man, f, indent=1)
    print("manifest.json written")

if __name__ == "__main__":
    main()
