#!/usr/bin/env python3
"""dbg2 — own lane/header bit inspector (gap07b2)."""
import sys

enc = open(sys.argv[1], "rb").read()
pos = 0
assert enc[pos] == 1
ds = int.from_bytes(enc[1:5], "little")
bo = int.from_bytes(enc[5:7], "little")
fo = int.from_bytes(enc[7:9], "little")
blk = enc[pos:pos + fo + 10]
region = blk[bo:fo]
ib = region[-1] >> 3
rsz = len(region)
isz = max(4, (7 * ib + 12) // 8)
payload = region[:rsz - isz]
idx = region[rsz - isz:]
laneb = []
for li in range(7):
    v = 0
    for kk in range(ib):
        bp = li * ib + kk
        v |= ((idx[bp // 8] >> (bp % 8)) & 1) << kk
    laneb.append(v)
starts = [0]
for li in range(7):
    starts.append(starts[-1] + laneb[li])
laneb.append(len(payload) - starts[7])
starts = starts[:8]
print("ds=%d bo=%d fo=%d ib=%d rsz=%d isz=%d payload=%d" %
      (ds, bo, fo, ib, rsz, isz, len(payload)))
print("laneb=", laneb, "starts=", starts)


def bits(lane, frm, cnt):
    o = []
    for j in range(frm, frm + cnt):
        by = starts[lane] + j // 8
        o.append((payload[by] >> (j % 8)) & 1)
    return o


print("lane0[0..96]=", bits(0, 0, 96))
print("lane0[65..96]=", bits(0, 65, 32))
for L in range(8):
    print("lane%d[0..16]=" % L, bits(L, 0, 16))
# meta + gbm from lane0
b0 = bits(0, 0, 65)
meta = []
for s in range(11):
    meta.append(b0[3 * s] | (b0[3 * s + 1] << 1) | (b0[3 * s + 2] << 2))
gbm = 0
for j in range(32):
    gbm |= b0[33 + j] << j
print("meta=", meta, "gbm=%08x" % gbm)
# H-B: lengths = next 8 lane0 bits as raw? no — meta-coded. With meta=[1,1],
# each length = 1 bit. lane0-only: bits 65..72:
print("H-B lane0-only 8 bits:", bits(0, 65, 8))
# round-robin first bits (current hypothesis):
print("RR first bits:", [bits(L, 0, 1)[0] for L in range(8)])
