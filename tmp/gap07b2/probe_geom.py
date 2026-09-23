#!/usr/bin/env python3
"""probe_geom — header-level walk of B2 enc files (own code, read-only on enc/).
No huffman decode; framing + footers + lane-index geometry only.
Writes: logs/geom.log (per-block rows), prints aggregate verdicts.
"""
import math
import os

G = os.path.dirname(os.path.abspath(__file__))
ENC = G + "/enc"
PLAN = ["v01", "v02", "v03", "run16", "run21", "run22", "run23", "run100",
        "run1000", "v08", "v14", "v15", "v16", "v17", "v18", "v18b", "v19",
        "v20", "v21", "v22", "v23", "v24p", "v24px", "v30a", "v30b8",
        "v30b9", "v31"] + ["h%02d" % i for i in range(1, 25)] + \
    ["v10-e00", "v10-e01", "v10-e05", "v10-e09"]


def u16(b, o):
    return b[o] | (b[o + 1] << 8)


def u32(b, o):
    return b[o] | (b[o + 1] << 8) | (b[o + 2] << 16) | (b[o + 3] << 24)


rows = []
fails = []
with open(G + "/logs/geom.log", "w") as f:
    for cid in PLAN:
        p = ENC + "/%s.lz" % cid
        b = open(p, "rb").read()
        n = len(b)
        pos = 0
        nb = 0
        while True:
            tag = b[pos]
            if tag == 0xFF:
                f.write("END %s nblocks=%d term=%d/%d\n" % (cid, nb, pos, n))
                if pos != n - 1:
                    fails.append((cid, "framing"))
                break
            if tag == 0x00:
                ds = u32(b, pos + 1)
                f.write("RAW %s b=%d off=%d ds=%d esz=%d\n" %
                        (cid, nb, pos, ds, ds + 5))
                rows.append((cid, nb, "raw", ds, ds + 5, None))
                pos += 5 + ds
                nb += 1
                continue
            assert tag == 0x01, (cid, pos)
            ds = u32(b, pos + 1)
            bo = u16(b, pos + 5)
            fo = u16(b, pos + 7)
            rem = n - pos
            bend = pos + fo + 10
            blk = b[pos:bend]
            flags = u16(b, pos + fo)
            tc = u16(b, pos + fo + 2)
            lc = u16(b, pos + fo + 4)
            lic = u16(b, pos + fo + 6)
            dc = u16(b, pos + fo + 8)
            modes = "".join(str((flags >> (3 * k)) & 7) for k in range(4))
            resv = (flags >> 12) & 15
            # C-checks header-level
            c = []
            if not (fo < ds):
                c.append("C6")
            if not (fo + 10 < rem):
                c.append("C7")
            if tc == 0 or tc > ds:
                c.append("C8/9")
            if lc > ds or lic > ds or dc > tc:
                c.append("C10-12")
            if bo < 9 or bo > fo:
                c.append("C4/5")
            # lane geometry
            region = blk[bo:fo]
            ib = None
            laneb = None
            ibf = "-"
            if len(region) == 0:
                ibf = "empty"
            else:
                ib = region[-1] >> 3
                rsz = len(region)
                isz = max(4, (7 * ib + 12) // 8) if 1 <= ib <= 23 else -1
                if not (1 <= ib <= 23):
                    c.append("S3.3.a")
                elif not (rsz > isz):
                    c.append("S3.3.b")
                else:
                    payload = region[:rsz - isz]
                    idx = region[rsz - isz:]
                    laneb = []
                    for li in range(7):
                        bit = li * ib
                        val = 0
                        for kk in range(ib):
                            bp = bit + kk
                            if bp // 8 < len(idx):
                                val |= ((idx[bp // 8] >> (bp % 8)) & 1) << kk
                        laneb.append(val)
                    starts = [0]
                    for li in range(7):
                        starts.append(starts[-1] + laneb[li])
                    if any(s > len(payload) for s in starts):
                        c.append("S3.3.d")
                    lane7 = len(payload) - starts[7]
                    if lane7 < 0:
                        c.append("S3.3.d7")
                    else:
                        laneb.append(lane7)
                        mx = max(laneb)
                        ibf = "ib=%d mx=%d ok=%d" % (
                            ib, mx, 1 if ib == math.floor(math.log2(mx)) + 1
                            else 0)
                        if mx >= 1 and ib != math.floor(math.log2(mx)) + 1:
                            c.append("S3.3.e")
            if c:
                fails.append((cid, nb, c))
            f.write("BLK %s b=%d off=%d ds=%d esz=%d bo=%d fo=%d "
                    "flags=%04x resv=%x modes=%s tok=%d len=%d lit=%d "
                    "dist=%d geom=%s chk=%s\n" %
                    (cid, nb, pos, ds, fo + 10, bo, fo, flags, resv,
                     modes, tc, lc, lic, dc,
                     ("lanes=" + str(laneb) + " " + ibf) if laneb else ibf,
                     ",".join(c) if c else "ok"))
            rows.append((cid, nb, "comp", ds, fo + 10, dc))
            pos = bend
            nb += 1

print("fails:", fails if fails else "NONE")
# V25: v23 block sizes
v23 = [(ds, esz) for (cid, nb, t, ds, esz, dc) in rows if cid == "v23"]
print("v23 blocks(ds,esz):", v23)
# V26: E00 dist_c census
e00 = [(cid, nb, dc) for (cid, nb, t, ds, esz, dc) in rows
       if cid in ("v10-e00", "h17", "h18", "h23", "h24")]
print("e00 dist_c:", e00, "allzero=",
      all(dc == 0 for _, _, dc in e00))
# resv bits census
print("nblocks total:", len(rows))
