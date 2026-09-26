#!/usr/bin/env python3
"""M2T-tail Q2 lag-ladder: plant 19801-head (H=20) at 12 downstream Q's
(takebacks ~2-40). First-HIT = drain-lag (was-queued=stored). All-DARK =
never-stored. Black-box enc-only. ZERO port/src."""
import sys
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/hint-m2t")
from m2t_q6v2 import enc, mb_takes
OP = [R + "/tmp/portrepo/oracle_probe", "enc"]
V = R + "/tmp/verify-s/head-full/vectors/s10-n100000-alphabet-0xe09.bin"

def key4(t):
    return (t[0], t[1], t[2], t[3])

def main():
    data = bytes(open(V, "rb").read())
    To, _ = mb_takes(enc(OP, "e09", data))
    Q = 19807; SRC = 19801; H = 20
    h = bytes(data[SRC:SRC + H])
    assert data.find(h) == SRC and data.find(h, SRC + 1) == -1, "head not unique"
    qi = next(i for i, t in enumerate(To) if t[0] + t[1] == Q)
    cands = []
    for i, t in enumerate(To):
        m = t[0]
        if t[1] == 0 and m > Q + 7 and bytes(data[m:m + H]) != h:
            if any(u[0] < m < u[0] + u[1] + u[2] for u in To):
                continue
            cands.append((i - qi, m))
        if len(cands) >= 26:
            break
    print(f"Q={Q} SRC={SRC} H={H} qi={qi} cands(takeback,Qp)={cands}")
    for tb, Qp in cands[12:]:
        m = bytearray(data); m[Qp:Qp + H] = h; m = bytes(m)
        o2 = enc(OP, "e09", m); T2, e2 = mb_takes(o2)
        pre2 = [key4(t) for t in T2 if t[0] + t[1] < Qp]
        pre0 = [key4(t) for t in To if t[0] + t[1] < Qp]
        at = [t for t in T2 if t[0] + t[1] == Qp]
        cov = [(t[0], t[1], t[2], t[3]) for t in T2 if t[0] < Qp < t[0] + t[1] + t[2]]
        if cov:
            v = "COVERED"
        elif not at:
            v = "DARK"
        elif any(t[3] == Qp - SRC for t in at):
            v = "HIT"
        else:
            v = "OTHER"
        print(f"tb={tb} Qp={Qp}: {v} preok={pre2 == pre0} "
              f"at={[(t[0], t[1], t[2], t[3]) for t in at]} cov={cov} want={Qp - SRC} de={e2}")

if __name__ == "__main__":
    main()
