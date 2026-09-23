import struct, sys, os
D = os.path.dirname(os.path.abspath(__file__))
def r32(x):
    return 0 if x == 0 else ((x + 31) & ~31)
def B(i):
    return 16384 if i == 0 else (32768 if i == 1 else 62448)
def walk(p):
    b = open(p, "rb").read()
    pos, i, out, dss = 0, 0, [], []
    while True:
        if pos >= len(b):
            return out, "TRUNC", dss
        tag = b[pos]
        if tag == 0xFF:
            out.append(("END", pos, 1))
            pos += 1
            break
        if tag == 0x00:
            (ds,) = struct.unpack_from("<I", b, pos + 1)
            out.append(("RAW", pos, 5 + ds, ds))
            dss.append(ds)
            pos += 5 + ds
            i += 1
        elif tag == 0x01:
            ds, bo, fo = struct.unpack_from("<IHH", b, pos + 1)
            totlen = fo + 10
            fl, tc, lc, litc, dc = struct.unpack_from("<HHHHH", b, pos + fo)
            s = tc + lc + lc * 0 + litc + 5 * dc  # sum
            tot = r32(tc) + r32(lc) + r32(litc) + r32(dc) + r32(4 * dc) + 2576
            over = s - B(i)
            out.append(("COMP", pos, totlen, ds, bo, fo, fl, tc, lc, litc, dc, s, over, tot))
            dss.append(ds)
            pos += totlen
            i += 1
        else:
            return out, f"BADTAG {tag:#x} at {pos}", dss
    trail = "OK" if pos == len(b) else f"TRAIL pos={pos} len={len(b)}"
    return out, trail, dss
for name in sys.argv[1:] or ["fa1.lz", "fb1.lz", "fa2.lz", "fb2.lz", "fa3.lz", "fb3.lz"]:
    p = name if os.path.isabs(name) else os.path.join(D, name)
    try:
        out, trail, dss = walk(p)
    except Exception as e:
        print(f"== {name}: EXC {e!r}")
        continue
    nblk = sum(1 for r in out if r[0] in ("RAW", "COMP"))
    splits, acc = [], 0
    for ds in dss[:-1]:
        acc += ds
        splits.append(acc)
    print(f"== {name}: blocks={nblk} splits={splits} ds={dss} sum={sum(dss)} {trail}")
    bi = 0
    for r in out:
        if r[0] == "RAW":
            print(f"  b{bi} RAW ds={r[3]} len={r[2]}")
            bi += 1
        elif r[0] == "COMP":
            _, _, ln, ds, bo, fo, fl, tc, lc, litc, dc, s, over, tot = r
            print(f"  b{bi} COMP ds={ds} len={ln} bo={bo} fo={fo} flags={fl:#06x} "
                  f"tc={tc} lc={lc} lit={litc} dc={dc} sum={s} B={B(bi)} over={over:+d} tot={tot}")
            bi += 1
