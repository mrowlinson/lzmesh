#!/usr/bin/env python3
"""pack6f Task1-remainder: S3.3 index round-trip + h6 dist/suffix decode (throwaway).
Parses Q11-ANSWERS Appendix A FULL hex ONLY. Carve FULL[9:-11].
S3.3 L223-244: index at END, ib=last>>3, size=max(4,(7*ib+12)>>3),
7 LSB-first fields lane0..6, ib in top5 of last byte, middle bits zero.
S3.11: dsym=(sb<<3)|low3; d=(8<<sb)+low3+8*suffix-7; suffix lane i%8 LSB-first.
"""
import re, sys

Q11 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/q11/Q11-ANSWERS.md"
txt = open(Q11).read()
vecs = []
for m in re.finditer(r"### (\w+).*?out=(\d+).*?\nmodes=.*?bo=(\d+)\s*fo=(\d+).*?\nFULL: ([0-9a-f]+)",
                     txt, re.S):
    vecs.append(dict(name=m.group(1), out=int(m.group(2)), bo=int(m.group(3)),
                     fo=int(m.group(4)), full=bytes.fromhex(m.group(5))))
print(f"parsed {len(vecs)} vectors")
fails = 0
for v in vecs:
    name, bo, fo, full = v["name"], v["bo"], v["fo"], v["full"]
    if name == "l2":
        print("l2: RAW skip"); continue
    region = full[bo:fo]
    ib = region[-1] >> 3
    size = max(4, (7*ib+12) >> 3)
    payload = len(region) - size
    idx = region[payload:]
    iv = int.from_bytes(idx, "little")
    L = [(iv >> (f*ib)) & ((1 << ib) - 1) for f in range(7)]
    # re-encode: fields + ib top5, middle zero
    enc = 0
    for f in range(7):
        enc |= (L[f] << (f*ib))
    enc |= (ib << (size*8 - 5))
    # middle bits must be zero in observed
    mid = iv ^ enc
    ok_rt = (enc.to_bytes(size, "little") == idx)
    ok_mid = (mid == 0)
    if not (ok_rt and ok_mid):
        fails += 1
    print(f"{name}: ib={ib} size={size} L07={L} L7={payload-sum(L)} "
          f"rt={'OK' if ok_rt else 'FAIL'} midzero={'OK' if ok_mid else 'FAIL mid=%x' % mid}")

# h6 dist decode: pre=[9,68)=59B = 51 lit + 1 tok + 6 len + 1 dist
h6 = [v for v in vecs if v["name"] == "h6"][0]
full = h6["full"]
pre = full[9:68]
lits, tok, lens6, dist = pre[0:51], pre[51:52], pre[52:58], pre[58:59]
print(f"\nh6 pre split: lits={lits.hex()} tok={tok.hex()} len={lens6.hex()} dist={dist.hex()}")
dsym = dist[0]
sb, low3 = dsym >> 3, dsym & 7
print(f"h6 dsym=0x{dsym:02x} sb={sb} low3={low3}")
# suffix: dc=1 -> 1 distance, slot0 -> lane0, sb bits LSB-first from lane0 bit0
region = full[68:73]
lane0 = region[0:1]
print(f"h6 region={region.hex()} lane0={lane0.hex()}")
suf = 0
for i in range(sb):
    bit = (lane0[0] >> i) & 1
    suf |= (bit << i)
d = (8 << sb) + low3 + 8*suf - 7
print(f"h6 suffix bits (LSB-first, {sb}b) = {suf} -> d={d}")
C0 = sb  # lane0 coded bits = suffix only (no HUF headers chained)
m0, k0 = C0 % 8, (8 - C0 % 8) % 8
fb = lane0[0]
databits = fb & ((1 << m0) - 1) if m0 else 0
pad = fb >> m0 if m0 else fb
print(f"h6 lane0: C={C0} m={m0} k={k0} fb=0x{fb:02x} data=0x{databits:x} padfield=0x{pad:x} "
      f"padbit0={pad & 1} (expect 1: dc=1 lane0 assigned, S5.6 L584-586)")
# tok decode: token=(lit<<6)|(sel<<3)|len
t = tok[0]
print(f"h6 tok=0x{t:02x} lit={t>>6} sel={(t>>3)&7} len={t&7}")
print(f"fails={fails}")
sys.exit(1 if fails else 0)
