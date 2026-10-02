#!/usr/bin/env python3
# r6join.py -- L1 both-hit oracle transfer + take-identity census (r6-memo).
# usage: r6join.py <duel5-L1.log> <tk-port> <tk-orc>
import re, sys

BH_RE = re.compile(r"R5BH pos=(\d+) replen=(\d+) repdist=(\d+) hashlen=(\d+) hashdist=(\d+)")

def load_bh(path):
    out = []
    for line in open(path):
        m = BH_RE.search(line)
        if m:
            out.append(tuple(int(x) for x in m.groups()))
    return out

def load_takes(path):
    tk = []
    for line in open(path):
        if not line.startswith("T "):
            continue
        p = line.split()
        tk.append(dict(ls=int(p[1]), ll=int(p[2]), ms=int(p[3]),
                      ml=int(p[4]), d=int(p[5]), sel=int(p[6]), sb=int(p[7])))
    return tk

def covering(tk, pos):
    for t in tk:
        if t["ms"] <= pos < t["ms"] + t["ml"]:
            return t
    return None

def main():
    log, tkp, tko = sys.argv[1], sys.argv[2], sys.argv[3]
    bhs = load_bh(log)
    pt = load_takes(tkp)
    ot = load_takes(tko)
    print("bh=%d port_takes=%d orc_takes=%d" % (len(bhs), len(pt), len(ot)))
    # overall take-identity: join on ms
    om = {}
    for t in ot:
        om.setdefault(t["ms"], []).append(t)
    y = na = n = 0
    for t in pt:
        c = om.get(t["ms"])
        if not c:
            na += 1
            continue
        n += 1
        if any((t["ll"], t["ml"], t["d"]) == (u["ll"], u["ml"], u["d"]) for u in c):
            y += 1
    print("take_ident ms-joined: n=%d Y=%d NA(ms-miss)=%d" % (n, y, na))
    # both-hit transfer
    yy = nn = naa = 0
    for (pos, rl, rd, hl, hd) in bhs:
        p = covering(pt, pos)
        o = covering(ot, pos)
        if p is None or o is None:
            naa += 1
            print("BH pos=%d rep=%d@%d hash=%d@%d TAKE-NA p=%s o=%s" % (
                pos, rl, rd, hl, hd,
                ("ms=%d,ml=%d,d=%d" % (p["ms"], p["ml"], p["d"])) if p else "NONE",
                ("ms=%d,ml=%d,d=%d" % (o["ms"], o["ml"], o["d"])) if o else "NONE"))
            continue
        same = (p["ll"], p["ml"], p["d"]) == (o["ll"], o["ml"], o["d"])
        if same:
            yy += 1
        else:
            nn += 1
            print("BH pos=%d rep=%d@%d hash=%d@%d DIVERGE p=(ll=%d,ml=%d,d=%d,ms=%d) o=(ll=%d,ml=%d,d=%d,ms=%d)" % (
                pos, rl, rd, hl, hd, p["ll"], p["ml"], p["d"], p["ms"],
                o["ll"], o["ml"], o["d"], o["ms"]))
    print("bh_transfer: Y=%d DIVERGE=%d NA=%d" % (yy, nn, naa))

if __name__ == "__main__":
    main()
