#!/usr/bin/env python3
"""B-TAKESHADOW offline classifier (p18-finder): exact L9 duel replay + K/LIVE.

Input: takeshadow SHLOGs (TSROW + TSHDR lines). Replays each div-round
EXACTLY per side (live + shadow) and compares round outcomes. Same outcome
-> K1-K5 kill-class; different -> TAKE-LIVE. Non-L9 -> UNCLASS.

Key invariants (verified by code-read @26dd545a, asserted in S-checks):
  I1 len=0 <=> miss for r0/h/cur/n2 (0-inits, writes-on-hit-only).
  I2 slot (rep takes) is a pure fn of (pre-take recent, dist): same take
     => same slot, so slot never affects the verdict (not logged).
  I3 eval-div (one side evaluates +2, other won a +1) => LIVE always:
     challenger-take (lr+1) vs +2/cur-take (lr+2/lr+0) differ in litrun.
  I4 same-take => same winning lane (lane->take injective incl lr/mpos).
  I5 rep-cur rounds emit nothing (no slot queries); crep=1 row => bed bug.

Self-checks (model wrong, not delete, if any fail):
  S1 live replay == logged live outcome 100% (out/lane/take/lr/mpos/step).
  S2 every emitted row has >=1 query-div.
  S3 P18TAKE div totals == 360/18/36 FULL/hold/fresh (P17 cross-check).
  S4 bed consistency: ret<=>len>0, lazy=>n1ok&curok, n2h<=>n2l>0, j4 gates.

Gate (ANSWER-p18-finder-1 A4): TAKE-LIVE=0 + UNCLASS=0 + 100% divs in K1-K5.
Margins logged per lane for parent near-tie audit (MARG lines).
"""
import re
import sys
from collections import Counter

# ---------- exact duel math (mirrors lzmesh_enc.c @26dd545a) ----------

def bitlen(v):
    return 0 if v == 0 else v.bit_length()

def cost0(d):
    return bitlen((d + 7) & 0xFFFFFFFF) + 4

def sb_of(d):
    if d <= 8:
        return 0
    return min(bitlen(d + 7) - 4, 28)

def m1_long(clen):
    return clen >= 40

# ---------- row parse ----------

RX = re.compile(
    r"TSROW lv=(\d+) pos=(\d+) out=(\d+) lane=(\d+) chaw=(\d+) crep=(\d+)"
    r" j4h=(\d+) j4b=(\d+) j4hs=(\d+) j4bs=(\d+) lazy=(\d+)"
    r" curL=(\d+),(\d+),(\d+) curS=(\d+),(\d+),(\d+) curok=(\d+)"
    r" n1r0=(\d+),(\d+) n1hL=(\d+),(\d+),(\d+) n1hS=(\d+),(\d+),(\d+) n1ok=(\d+)"
    r" n2=(\d+),(\d+) n2e=(\d+) n2h=(\d+) take=(\d+),(\d+),(\d+)"
    r" lr=(\d+) step=(\d+) rec=(\d+),(\d+),(\d+),(\d+)"
    r" pre=(\d+),(\d+),(\d+) fnv=([0-9a-f]+)")

TSHDR = re.compile(r"TSHDR fnv=([0-9a-f]+) n=(\d+) hb=(\d+) lv=(\d+)")
P18 = re.compile(r"P18TAKE q=(\d+) same=(\d+) occdiff_same=(\d+) div=(\d+)"
                 r" div1=(\d+) div5=(\d+) div9=(\d+) qcur=(\d+) qn1=(\d+)"
                 r" divcur=(\d+) divn1=(\d+) emit=(\d+) tshdr=(\d+)"
                 r" elane=(\d+),(\d+),(\d+),(\d+)")

F = ["lv", "pos", "out", "lane", "chaw", "crep", "j4h", "j4b", "j4hs",
     "j4bs", "lazy", "clr", "cll", "cld", "csr", "csl", "csd", "curok",
     "r0l", "r0d", "hlr", "hll", "hld", "hsr", "hsl", "hsd", "n1ok",
     "n2l", "n2d", "n2e", "n2h", "takel", "taked", "taker",
     "lr", "step", "rc0", "rc1", "rc2", "rc3",
     "prepos", "prelen", "prelr"]

def parse_logs(paths):
    rows, tshdr, p18 = [], {}, []
    for p in paths:
        with open(p, errors="replace") as f:
            for line in f:
                m = RX.search(line)
                if m:
                    g = m.groups()
                    r = {k: int(v) for k, v in zip(F, g[:len(F)])}
                    r["fnv"] = g[len(F)]
                    r["src"] = p
                    rows.append(r)
                    continue
                m = TSHDR.search(line)
                if m:
                    tshdr[m.group(1)] = (int(m.group(2)), int(m.group(3)),
                                        int(m.group(4)))
                    continue
                m = P18.search(line)
                if m:
                    p18.append(tuple(int(x) for x in m.groups()) + (p,))
    return rows, tshdr, p18

# ---------- per-side replay ----------

def duel_detail(ln, cdist, r0l, hh, hl, hd, n2l):
    """Lane outcomes + margins for one side. Returns dict."""
    c0 = cost0(cdist)
    force = (r0l >= 3 and r0l >= ln)
    mlhs = 4 * (ln - r0l) + 4
    r0win = bool(r0l > 0 and (force or mlhs < c0))
    sbm = 4 * (hl - ln) - (sb_of(hd) - sb_of(cdist)) - 4 if hh else None
    hwin = bool(hh and sbm is not None and sbm > 0)
    jl = 4 * (ln - n2l) + 8
    p2win = bool(n2l >= 3 and jl < c0)
    return {"r0win": r0win, "force": force, "mlhs": mlhs, "c0": c0,
            "hwin": hwin, "sbm": sbm, "p2win": p2win, "jlhs": jl}

def replay_side(r, side):
    """Replay side 'L'/'S'. Returns (outcome, detail).

    outcome: ('take', mpos, lr, len, dist, rep, lane)
           | ('skip', pos, lr, step)
    detail: duel_detail dict when lazy ran, else None.
    """
    S = (side == "S")
    P, LR = r["prepos"], r["prelr"]
    if S:
        have, clen, cdist = r["csr"], r["csl"], r["csd"]
        j4h, j4b = r["j4hs"], r["j4bs"]
    else:
        have, clen, cdist = r["clr"], r["cll"], r["cld"]
        j4h, j4b = r["j4h"], r["j4b"]
    pos, ln, lr = P - j4b, clen + j4b, LR - j4b
    if not have:
        step = 1 + (lr >> 8)
        return (("skip", pos, lr, step), None)
    if m1_long(clen) or j4h:
        return (("take", pos, lr, ln, cdist, 0, 0), None)
    if S:
        hh, hl, hd = r["hsr"], r["hsl"], r["hsd"]
    else:
        hh, hl, hd = r["hlr"], r["hll"], r["hld"]
    d = duel_detail(ln, cdist, r["r0l"], hh, hl, hd, r["n2l"])
    if d["r0win"]:
        return (("take", pos + 1, lr + 1, r["r0l"], r["r0d"], 1, 1), d)
    if d["hwin"]:
        return (("take", pos + 1, lr + 1, hl, hd, 0, 2), d)
    if d["p2win"]:
        return (("take", pos + 2, lr + 2, r["n2l"], r["n2d"], 1, 3), d)
    return (("take", pos, lr, ln, cdist, 0, 0), d)


def same_outcome(a, b):
    if a[0] != b[0]:
        return False
    if a[0] == "skip":
        return a[1] == b[1] and a[2] == b[2] and a[3] == b[3]
    return a[1:] == b[1:]


def classify(r):
    """Returns (class, detail)."""
    if r["lv"] != 9:
        return ("UNCLASS", "non-L9")
    if r["crep"]:
        return ("UNCLASS", "rep-cur-round")
    if not r["curok"]:
        return ("UNCLASS", "no-cur-query")
    L, dL = replay_side(r, "L")
    S, dS = replay_side(r, "S")
    if L is None or S is None:
        return ("UNCLASS", "replay-None")
    laneL = L[6] if L[0] == "take" else -2
    if dL is not None and dS is not None:
        eL = (not dL["r0win"]) and (not dL["hwin"])
        eS = (not dS["r0win"]) and (not dS["hwin"])
        laneS = S[6] if S[0] == "take" else -2
        if eL != eS and (laneL in (1, 2) or laneS in (1, 2)):
            return ("LIVE-evaldiv", f"laneL={laneL} laneS={laneS}")
    if not same_outcome(L, S):
        return ("LIVE", f"L={L[1:]} S={S[1:]}")
    if L[0] == "skip":
        return ("UNCLASS", "both-skip-with-divs??")
    divs = []
    if (r["clr"], r["cll"], r["cld"]) != (r["csr"], r["csl"], r["csd"]):
        divs.append("cur")
    if r["n1ok"] and (r["hlr"], r["hll"], r["hld"]) != \
            (r["hsr"], r["hsl"], r["hsd"]):
        divs.append("n1")
    if not divs:
        return ("UNCLASS", "no-query-div-in-row")
    lane = laneL
    out = []
    for d in divs:
        if d == "cur":
            if lane == 1:
                out.append("K1")
            elif lane == 3:
                out.append("K4")
            elif lane == 2:
                hq_same = ((r["hlr"], r["hll"], r["hld"]) ==
                           (r["hsr"], r["hsl"], r["hsd"]))
                out.append("K5" if (r["n1ok"] and hq_same)
                           else "UNCLASS-hq")
            elif lane == 0:
                out.append("UNCLASS-cur0")
            else:
                out.append("UNCLASS-lane%d" % lane)
        else:
            if lane == 1:
                out.append("K2")
            elif lane in (0, 3):
                out.append("K3")
            else:
                out.append("UNCLASS-h2")
    if any(x.startswith("LIVE") for x in out):
        return ("LIVE", "+".join(out))
    bad = [x for x in out
           if x not in ("K1", "K2", "K3", "K4", "K5")]
    if bad:
        return ("UNCLASS", "+".join(out))
    return ("+".join(sorted(set(out))), f"lane={lane}")


def tier_of(path):
    if "hold" in path:
        return "hold"
    if "fresh" in path:
        return "fresh"
    return "full"


def main():
    args = sys.argv[1:]
    exp = {}
    if args and args[0].startswith("--expect-div="):
        f, h, r = args.pop(0).split("=", 1)[1].split(",")
        exp = {"full": int(f), "hold": int(h), "fresh": int(r)}
    paths = args
    rows, tshdr, p18 = parse_logs(paths)
    n = len(rows)
    s1, s2, s4 = [], [], []
    kcnt = Counter()
    live, unclass, marg = [], [], []
    divs = Counter()
    for tier in ("full", "hold", "fresh"):
        divs[tier] = 0
    for prow in p18:
        divs[tier_of(prow[-1])] += prow[3]
    for i, r in enumerate(rows):
        if r["curok"]:
            if (r["clr"] > 0) != (r["cll"] > 0):
                s4.append(("cur-retlen", i))
            if (r["csr"] > 0) != (r["csl"] > 0):
                s4.append(("curS-retlen", i))
        if r["n1ok"]:
            if (r["hlr"] > 0) != (r["hll"] > 0):
                s4.append(("n1-retlen", i))
            if (r["hsr"] > 0) != (r["hsl"] > 0):
                s4.append(("n1S-retlen", i))
        if r["lv"] == 9 and r["lazy"] and not r["j4h"] and not r["n1ok"]:
            s4.append(("lazy-no-n1ok", i))
        if r["lv"] == 9 and r["lazy"] and not r["curok"]:
            s4.append(("lazy-no-curok", i))
        if (r["n2h"] > 0) != (r["n2l"] > 0):
            s4.append(("n2-havelen", i))
        if (r["j4h"] > 0) != (r["j4b"] > 0):
            s4.append(("j4-hb", i))
        if (r["j4hs"] > 0) != (r["j4bs"] > 0):
            s4.append(("j4S-hb", i))
        hasdiv = (r["curok"] and (r["clr"], r["cll"], r["cld"]) !=
                  (r["csr"], r["csl"], r["csd"])) or \
            (r["n1ok"] and (r["hlr"], r["hll"], r["hld"]) !=
             (r["hsr"], r["hsl"], r["hsd"]))
        if not hasdiv:
            s2.append(i)
        if r["lv"] != 9 or r["crep"] or not r["curok"]:
            cls0, det0 = classify(r)
            unclass.append((i, det0, cls0))
            continue
        L, dL = replay_side(r, "L")
        S, dS = replay_side(r, "S")
        if r["out"] == 1:
            if L[0] != "take" or L[1] != r["pos"] or L[2] != r["lr"] or \
                    L[3] != r["takel"] or L[4] != r["taked"] or \
                    L[5] != r["taker"] or L[6] != r["lane"]:
                s1.append(("take-self", i, L[1:], r["pos"], r["lr"],
                           r["takel"], r["taked"], r["taker"], r["lane"]))
        else:
            if L[0] != "skip" or L[1] != r["pos"] or L[2] != r["lr"]:
                s1.append(("skip-self", i))
            exs = L[3]
            nn = tshdr.get(r["fnv"], (None,))[0]
            if nn is not None and L[1] + exs > nn:
                exs = nn - L[1]
            if exs != r["step"]:
                s1.append(("skip-step", i, exs, r["step"]))
        cls, det = classify(r)
        if cls == "LIVE" or cls == "LIVE-evaldiv":
            live.append((i, det, r["fnv"], r["prepos"]))
        elif cls.startswith("UNCLASS"):
            unclass.append((i, det, cls))
        else:
            for k in cls.split("+"):
                kcnt[k] += 1
        if L[0] == "take" and S[0] == "take" and L[6] in (1, 2, 3) and \
                dL is not None:
            if L[6] == 1:
                marg.append(("r0", dL["force"], dL["mlhs"], dL["c0"], i))
            elif L[6] == 2:
                marg.append(("h", dL["sbm"], None, None, i))
            else:
                marg.append(("p2", dL["jlhs"], dL["c0"], r["n2l"], i))
        if not cls.startswith(("LIVE", "UNCLASS")) and dL is not None \
                and dS is not None:
            # full duel detail per side (winning + losing margins)
            marg.append(("det", i, cls,
                         (dL["r0win"], dL["mlhs"], dL["c0"], dL["force"]),
                         (dS["r0win"], dS["mlhs"], dS["c0"], dS["force"]),
                         (dL["hwin"], dL["sbm"]), (dS["hwin"], dS["sbm"]),
                         (dL["p2win"], dL["jlhs"], dL["c0"]),
                         (dS["p2win"], dS["jlhs"], dS["c0"]), r["n2l"]))
    print(f"CLS rows={n} tshdr={len(tshdr)} p18agg={len(p18)}")
    print(f"CLS S1-fails={len(s1)} {s1[:5]}")
    print(f"CLS S2-nodiv={len(s2)} {s2[:5]}")
    print(f"CLS S4-fails={len(s4)} {s4[:8]}")
    print(f"CLS div-by-tier={dict(divs)}")
    print(f"CLS K={dict(kcnt)}")
    print(f"CLS LIVE={len(live)} {live[:8]}")
    print(f"CLS UNCLASS={len(unclass)} {unclass[:8]}")
    nt = {"r0": 0, "h": 0, "p2": 0}
    tot = Counter()
    for m in marg:
        if m[0] not in ("r0", "h", "p2"):
            continue
        tot[m[0]] += 1
        if m[0] == "r0" and not m[1] and (m[3] - m[2]) <= 2:
            nt["r0"] += 1
        if m[0] == "h" and m[1] is not None and m[1] <= 2:
            nt["h"] += 1
        if m[0] == "p2" and (m[2] - m[1]) <= 2:
            nt["p2"] += 1
    print(f"CLS marg-n={dict(tot)} near-tie<={nt}")
    for m in marg[:12]:
        print("  MARG", m)
    s3 = {t: divs[t] for t in exp if divs[t] != exp[t]}
    print(f"CLS S3-divcross={s3 if s3 else ('OK' if exp else 'SKIP')}")
    ok = (not s1) and (not s2) and (not s4) and (not live) and \
        (not unclass) and (not s3)
    print("CLS-VERDICT", "GREEN" if ok else "RED")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()

