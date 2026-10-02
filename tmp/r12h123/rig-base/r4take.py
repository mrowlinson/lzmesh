#!/usr/bin/env python3
# r4take.py — take-dump census + L9-vs-L5 take-identity (r4-memo bed).
# Take line: T lit_start lit_len m_start m_len d sel sb
import sys, statistics


def load(path):
    takes = []
    with open(path) as f:
        for line in f:
            if not line.startswith("T "):
                continue
            p = line.split()
            takes.append(dict(ls=int(p[1]), ll=int(p[2]), ms=int(p[3]),
                              ml=int(p[4]), d=int(p[5]), sel=int(p[6]),
                              sb=int(p[7])))
    return takes


def pct(v, n):
    return 100.0 * v / n if n else 0.0


def census(takes, outlen, tag):
    n = len(takes)
    mls = [t["ml"] for t in takes]
    lls = [t["ll"] for t in takes]
    ds = [t["d"] for t in takes]
    rep = sum(1 for t in takes if t["sel"] <= 3)
    ml_sorted = sorted(mls)
    q = statistics.quantiles(ml_sorted, n=100) if n >= 100 else [0] * 99
    ds_sorted = sorted(ds)
    dq = statistics.quantiles(ds_sorted, n=100) if n >= 100 else [0] * 99
    ll_sorted = sorted(lls)
    lq = statistics.quantiles(ll_sorted, n=100) if n >= 100 else [0] * 99
    mbytes = sum(mls)
    h1 = [t for t in takes if t["ml"] >= 7]
    h1b = sum(t["ml"] for t in h1)
    litbytes = sum(lls)
    lit64 = sum(t["ll"] for t in takes if t["ll"] >= 64)
    print(f"[{tag}] takes={n} outlen={outlen} takes_per_B={n/outlen:.6f} "
          f"B_per_take={outlen/n:.1f}")
    print(f"[{tag}] mlen mean={statistics.mean(mls):.2f} p50={q[49]} "
          f"p90={q[89]} max={max(mls)} mbytes={mbytes}")
    print(f"[{tag}] rep(sel<=3)={rep} ({pct(rep,n):.2f}%) "
          f"fresh={n-rep} ({pct(n-rep,n):.2f}%)")
    print(f"[{tag}] litrun mean={statistics.mean(lls):.2f} p50={lq[49]} "
          f"p90={lq[89]} max={max(lls)} litbytes={litbytes} "
          f"runge64_bytes={lit64} ({pct(lit64,litbytes):.2f}% of lit)")
    print(f"[{tag}] dist p50={dq[49]} p90={dq[89]} max={max(ds)} "
          f"le19={sum(1 for d in ds if d<=19)} "
          f"({pct(sum(1 for d in ds if d<=19),n):.2f}%) "
          f"le256={sum(1 for d in ds if d<=256)} "
          f"({pct(sum(1 for d in ds if d<=256),n):.2f}%) "
          f"le4K={sum(1 for d in ds if d<=4096)} "
          f"({pct(sum(1 for d in ds if d<=4096),n):.2f}%)")
    print(f"[{tag}] h1class(ml>=7) count={len(h1)} "
          f"({pct(len(h1),n):.2f}% takes) bytes={h1b} "
          f"({pct(h1b,mbytes):.2f}% mbytes)")


def identity(a, b, taga, tagb):
    # index-aligned grades + divergent list
    n = max(len(a), len(b))
    g_seg = g_dist = g_sel = 0
    divs = []
    for i in range(n):
        if i >= len(a) or i >= len(b):
            divs.append((i, a[i] if i < len(a) else None,
                         b[i] if i < len(b) else None))
            continue
        x, y = a[i], b[i]
        seg = (x["ms"] == y["ms"] and x["ml"] == y["ml"]
               and x["ll"] == y["ll"])
        if seg:
            g_seg += 1
            if x["d"] == y["d"]:
                g_dist += 1
                if x["sel"] == y["sel"]:
                    g_sel += 1
        else:
            divs.append((i, x, y))
    # dist-only divs (seg same, d/sel differ) also listed
    dextra = 0
    for i in range(min(len(a), len(b))):
        x, y = a[i], b[i]
        if (x["ms"] == y["ms"] and x["ml"] == y["ml"]
                and x["ll"] == y["ll"]
                and (x["d"] != y["d"] or x["sel"] != y["sel"])):
            dextra += 1
            divs.append((i, x, y))
    divs.sort(key=lambda t: t[0])
    print(f"[ident {taga} vs {tagb}] na={len(a)} nb={len(b)} "
          f"seg_ident={g_seg}/{n} ({pct(g_seg,n):.2f}%) "
          f"+dist={g_dist}/{n} ({pct(g_dist,n):.2f}%) "
          f"+sel={g_sel}/{n} ({pct(g_sel,n):.2f}%) "
          f"ndiv={len(divs)} (segbreak={len(divs)-dextra} "
          f"distonly={dextra})")
    import os
    cap = None if os.environ.get("R4TAKE_FULL") else 40
    for (i, x, y) in (divs if cap is None else divs[:cap]):
        print(f"  m{i}: A={fmt(x)} B={fmt(y)}")
    if cap is not None and len(divs) > cap:
        print(f"  ... +{len(divs)-cap} more")


def fmt(t):
    if t is None:
        return "<END>"
    return (f"ls={t['ls']} ll={t['ll']} ms={t['ms']} ml={t['ml']} "
            f"d={t['d']} sel={t['sel']}")


def pos_identity(a, b, taga, tagb):
    # position-anchored: key by m_start; take0 (ml==0) keyed by ls
    def key(t):
        return t["ms"] if t["ml"] > 0 else -t["ls"] - 1
    da = {}
    for i, t in enumerate(a):
        da.setdefault(key(t), []).append((i, t))
    db = {}
    for i, t in enumerate(b):
        db.setdefault(key(t), []).append((i, t))
    ka, kb = set(da), set(db)
    common = ka & kb
    full = seg = distonly = 0
    segbreak = []
    for k in sorted(common):
        x = da[k][0][1]
        y = db[k][0][1]
        if x["ml"] == y["ml"] and x["ll"] == y["ll"]:
            seg += 1
            if x["d"] == y["d"]:
                if x["sel"] == y["sel"]:
                    full += 1
                else:
                    distonly += 1
            else:
                distonly += 1
        else:
            segbreak.append((k, da[k][0][0], x, db[k][0][0], y))
    aonly = sorted(ka - kb)
    bonly = sorted(kb - ka)
    npos = len(ka | kb)
    print(f"[posident {taga} vs {tagb}] npos={npos} "
          f"seg_ident={seg}/{npos} ({pct(seg,npos):.2f}%) "
          f"+dist+sel={full}/{npos} ({pct(full,npos):.2f}%) "
          f"distonly={distonly} segbreak={len(segbreak)} "
          f"Aonly={len(aonly)} Bonly={len(bonly)}")
    print(f"  A-takes-ident-share: {full}/{len(a)} "
          f"({pct(full,len(a)):.2f}%) "
          f"B-takes-ident-share: {full}/{len(b)} ({pct(full,len(b)):.2f}%)")
    import os as _os
    _cap = None if _os.environ.get("R4TAKE_FULL") else 15
    _ao = aonly if _cap is None else aonly[:_cap]
    _bo = bonly if _cap is None else bonly[:_cap]
    _sb = segbreak if _cap is None else segbreak[:_cap]
    for k in _ao:
        i, x = da[k][0]
        print(f"  Aonly m{i}: {fmt(x)}")
    for k in _bo:
        i, y = db[k][0]
        print(f"  Bonly m{i}: {fmt(y)}")
    for (k, i, x, j, y) in _sb:
        print(f"  segbreak A:m{i}={fmt(x)} B:m{j}={fmt(y)}")
    if _cap is not None and (len(aonly) > _cap or len(bonly) > _cap
                             or len(segbreak) > _cap):
        print(f"  ... capped (Aonly={len(aonly)} Bonly={len(bonly)} "
              f"segbreak={len(segbreak)})")


if __name__ == "__main__":
    # usage: r4take.py <outlen> <tag:path> [tag:path ...] [--ident A B]
    argv = sys.argv[1:]
    idents = []
    skip = set()
    for i, a in enumerate(argv):
        if a == "--ident":
            idents.append((argv[i+1], argv[i+2]))
            skip.add(i+1)
            skip.add(i+2)
    args = [a for i, a in enumerate(argv)
            if a != "--ident" and i not in skip]
    beds = {}
    for a in args:
        if a.startswith("--"):
            continue
        if ":" not in a:
            outlen = int(a)
            continue
        tag, path = a.split(":", 1)
        beds[tag] = (path, outlen)
    for tag, (path, outlen) in beds.items():
        census(load(path), outlen, tag)
    import os as _os2
    for (ta, tb) in idents:
        if not _os2.environ.get("R4TAKE_NOIDX"):
            identity(load(beds[ta][0]), load(beds[tb][0]), ta, tb)
        pos_identity(load(beds[ta][0]), load(beds[tb][0]), ta, tb)
