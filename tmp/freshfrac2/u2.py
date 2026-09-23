#!/usr/bin/env python3
"""u2.py — U2: lazy deferral vs greedy take, L-sweep, d in {1,8,64}.
Layout p=300: M_p (len L, dist d) at p; M_p1 (len L+8, dist 128) at p+1.
Seed-fuzz filler until parse decision at p (token out_lit0==p).
Verdict: TAKE (m0==p, dmatch==d) vs DEFER (m0==p+1, dmatch==128).
"""
import random, subprocess, sys
D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/freshfrac2"
sys.path.insert(0, D)
from ff2full import replay_full
ENC = f"{D}/ff2enc"
LOG = open(f"{D}/u2/u2b_raw.log", "w")
P = 300; D2 = 128; MARGIN = 8

D2MAP = {1: 128, 8: 128, 64: 200}

def pick(*forbid):
    v = 0
    while v in forbid: v += 1
    return v

def build(d, L, seed, margin=8, ladder=True):
    L2 = L + margin
    D2c = D2MAP[d]
    q = P + 1 - D2c
    r = random.Random(seed)
    tot = P + L2 + 2 + 16
    if d == 1:
        # d1-free filler: no equal adjacents -> no d1 accidents anywhere
        fb = bytearray()
        prev = -1
        for _ in range(tot):
            v = r.randrange(0x00, 0x1F)
            if v == prev: v = (v + 1) & 0x1F
            fb.append(v); prev = v
        b = bytearray(fb)
    else:
        F = lambda n: bytes(r.randrange(0x00, 0x20) for _ in range(n))
        b = bytearray(F(tot))
    if d == 1:
        C, E = 0xA0, 0xA1
        Fs = [0xB0 + i for i in range(7)]
        b[P - 1] = C; b[P - 2] = 0x00
        for i in range(L): b[P + i] = C
        b[P + L] = E
        for i in range(7): b[P + L + 1 + i] = Fs[i]
        for i in range(L - 1): b[q + i] = C
        b[q + L - 1] = E
        for i in range(7): b[q + L + i] = Fs[i]
        if b[q + L2] == b[P + 1 + L2]: b[q + L2] ^= 0x01
    elif d == 8:
        X = [(0xA0 + (i % 8)) for i in range(L2 + 2)]
        X[L] = 0xBB
        for i, v in enumerate(X): b[P + i] = v
        for i in range(min(L, 8)): b[P - 8 + i] = X[i]
        if b[P - 8 + L] == X[L]: b[P - 8 + L] = 0x00 if X[L] != 0 else 0x01
        for i in range(L2): b[q + i] = X[1 + i]
        if b[q + L2] == X[L2 + 1]: b[q + L2] ^= 0x01
        if b[P - 9] == b[P - 1]: b[P - 9] ^= 0x01
    elif d == 64:
        X = [0xA0 + i for i in range(L2 + 2)]
        for i, v in enumerate(X): b[P + i] = v
        for i in range(L): b[P - 64 + i] = X[i]
        if b[P - 64 + L] == X[L]: b[P - 64 + L] ^= 0x01
        for i in range(L2): b[q + i] = X[1 + i]
        if b[q + L2] == X[L2 + 1]: b[q + L2] ^= 0x01
        if b[P - 65] == b[P - 1]: b[P - 65] ^= 0x01
    else:
        raise ValueError(d)
    # flush ladder: aligns P + flushes recent with 4 distinct inserts.
    # LAST (copies final content bytes).
    if not ladder:
        return bytes(b)
    if d == 1:
        b[P - 5] = pick(b[P - 6])
        b[P - 46] = pick(b[P - 6])
        b[P - 68] = pick(b[P - 15], b[P - 16])
        b[P - 62] = pick(b[P - 10], b[P - 11])
        b[P - 21] = pick(b[P - 74])
        for i in range(5): b[P - 73 + i] = b[P - 20 + i]  # d53
        for i in range(5): b[P - 67 + i] = b[P - 15 + i]  # d52
        for i in range(5): b[P - 61 + i] = b[P - 10 + i]  # d51
        for i in range(5): b[P - 45 + i] = b[P - 5 + i]   # d40
    elif d == 8:
        # long G3 ([290,300) len10) swallows period-8 shadow@295. L<=40 only
        # (q-plant end 173+L+8 must stay < 222).
        b[290] = pick(b[289])
        b[233] = pick(b[284], b[285])
        b[227] = pick(b[279], b[280])
        b[274] = pick(b[221])
        b[249] = pick(b[289])
        for i in range(5): b[222 + i] = b[275 + i]  # G0 d53
        for i in range(5): b[228 + i] = b[280 + i]  # G1 d52
        for i in range(5): b[234 + i] = b[285 + i]  # G2 d51
        for i in range(10): b[250 + i] = b[290 + i]  # G3 d40 len10
    else:  # d64 far plants (S_p occupies near zone)
        # NOTE: byte[279] mod moved to [299]: [279] in S_p for L>43.
        b[185] = pick(b[285]); b[299] = pick(b[279])
        b[189] = pick(b[284]); b[195] = pick(b[290])
        b[199] = pick(b[289]); b[205] = pick(b[295])
        b[174] = pick(b[294])
        for i in range(5): b[180 + i] = b[280 + i]  # d100
        for i in range(5): b[190 + i] = b[285 + i]  # d95
        for i in range(5): b[200 + i] = b[290 + i]  # d90
        for i in range(5): b[175 + i] = b[295 + i]  # d120
    return bytes(b)

def enc(data):
    open(f"{D}/u2b.bin", "wb").write(data)
    subprocess.run([ENC, "enc", "0xE05", f"{D}/u2b.bin", f"{D}/u2b.enc"],
                   capture_output=True, text=True)
    return open(f"{D}/u2b.enc", "rb").read()

def decide(encb):
    out, info = replay_full(encb)
    if out is None: return f"REPLAY:{info}", "", -1
    for e in info:
        if e[0] == "raw": return "RAW", "", -1
        _, toks, _ = e
        for t in toks:
            if "ti" not in t: continue
            if t["out_lit0"] == P:
                m0 = t["out_m0"]
                inf = (f"tok{t['ti']}={t['tok']}/{'n' if t['new'] else 'r'+str(t['rep'])}"
                       f"/d{t['dist']}/m{m0}+{t['match_len']}/l{t['lit_run']}")
                if m0 == P: return "TAKE", inf, t["dist"]
                if m0 == P + 1: return "DEFER", inf, t["dist"]
                return f"OTHER(m0={m0})", inf, t["dist"]
    return "NOALIGN", "", -1

def recent_at_P(info):
    recent = [1, 1, 1, 1]
    for e in info:
        if e[0] == "raw": continue
        _, toks, _ = e
        for t in toks:
            if "ti" not in t: continue
            if t["out_lit0"] >= P: return recent
            sel = 4 if t["new"] else t["rep"]
            for j in range(min(sel, 3), 0, -1): recent[j] = recent[j - 1]
            recent[0] = t["dist"]
    return recent

def decide_full(encb, orig=None):
    """returns (verdict, info, dist, is_new, recent_at_P)."""
    out, info = replay_full(encb)
    if out is None: return f"REPLAY:{info}", "", -1, -1, []
    if orig is not None and out != orig:
        return "REPLAY:MISMATCH", "", -1, -1, []
    for e in info:
        if e[0] == "raw": return "RAW", "", -1, -1, []
        _, toks, _ = e
        for t in toks:
            if "ti" not in t: continue
            if t["out_lit0"] == P:
                m0 = t["out_m0"]
                inf = (f"tok{t['ti']}={t['tok']}/{'n' if t['new'] else 'r'+str(t['rep'])}"
                       f"/d{t['dist']}/m{m0}+{t['match_len']}/l{t['lit_run']}")
                rec = recent_at_P(info)
                if m0 == P: return "TAKE", inf, t["dist"], t["new"], rec
                if m0 == P + 1: return "DEFER", inf, t["dist"], t["new"], rec
                return f"OTHER(m0={m0})", inf, t["dist"], t["new"], rec
    return "NOALIGN", "", -1, -1, []

def build_nocomp(d, L, seed, margin=8, ladder=True):
    b = bytearray(build(d, L, seed, margin, ladder))
    q = P + 1 - D2MAP[d]
    r = random.Random(1000 + seed)
    for i in range(L + margin):
        v = r.randrange(0x1F)
        if d == 1 and v == b[q + i - 1]: v = (v + 1) & 0x1F
        b[q + i] = v
    return bytes(b)

def slot_of(rec, d):
    try: return f"rep{rec.index(d)}"
    except ValueError: return "new"

def main():
    print("d L verdict pairs info", flush=True)
    for d in [1, 8, 64]:
        Lmax = 61 if d == 1 else (41 if d == 8 else 46)
        for L in range(3, Lmax):
            pairs = []  # (seed, verdict, pinfo, ninfo)
            Sad = D2MAP[d]
            for seed in range(300):
                if len(pairs) >= 5: break
                dt = build(d, L, seed)
                vp, infp, ddp, nwp, recp = decide_full(enc(dt), dt)
                if vp not in ("TAKE", "DEFER"): continue
                if slot_of(recp, d) != "new": continue  # M_p must be fresh
                dn = build_nocomp(d, L, seed)
                vn, infn, ddn, nwn, recn = decide_full(enc(dn), dn)
                if vn not in ("TAKE", "DEFER"): continue
                if slot_of(recn, d) != "new": continue
                if vn != "TAKE" or ddn != d:
                    pairs.append((seed, f"ODD(nocomp={vn}/{ddn})", infp, infn))
                    continue
                if vp == "TAKE" and ddp == d:
                    pairs.append((seed, "NOLAZY", infp, infn))
                elif vp == "DEFER":
                    pairs.append((seed, "LAZY", infp, infn))
                else:
                    pairs.append((seed, f"ODD(planted={vp}/{ddp})", infp, infn))
            nl = sum(1 for p in pairs if p[1] == "LAZY")
            nn = sum(1 for p in pairs if p[1] == "NOLAZY")
            if not pairs:
                line = f"{d} {L} FAIL-nopair"
            elif nl == len(pairs):
                s, _, pi, ni = pairs[0]
                line = f"{d} {L} LAZY {nl}/{len(pairs)} seed={s} P:{pi} N:{ni}"
            elif nn == len(pairs):
                s, _, pi, ni = pairs[0]
                line = f"{d} {L} NOLAZY {nn}/{len(pairs)} seed={s} P:{pi} N:{ni}"
            else:
                det = " ".join(f"s{s}:{v}" for s, v, _, _ in pairs)
                line = f"{d} {L} MIXED LAZY={nl} NOLAZY={nn} {det} | eg P:{pairs[0][2]} N:{pairs[0][3]}"
            print(line, flush=True); LOG.write(line + "\n")
    LOG.close()

if __name__ == "__main__":
    main()
