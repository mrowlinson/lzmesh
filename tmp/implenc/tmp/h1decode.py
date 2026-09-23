#!/usr/bin/env python3
# Throwaway: decode h1 golden HUF region -> lengths/symbols/pads.
import struct
from collections import Counter
reg = bytes.fromhex('020005007e000000c283cbde07b62fabe05b207d4fb52ab78cc6b36c76008ab416554d570e19c9bf110156f0d6103c574d3b08c2da02e32b4a2b5774b1711fb881aded36d2eb29dd0493f28aade4fde931f62d25ce78b2330046b1c8415fbb7eb00b1be331de2ef02e056e69f94d3b04433bb8821f4f3a038e5f469891071e331eaf73fef369bfc7a36e7d231794950003e31b810e32f7a69d5f06db143f22dfa1224c9742b11926b42c604317a0951247a9a7bcc2b44e88fa46e19a2d11e365524d278d45fbb18896f595235d3f4f922108e7c66385e4f6ff9f8310a20715d4cca3f9b70dc0053d789708e3b05d1ea03adaafecd25d246c88be5b286e50ad7e4e77436c4f74dde3d56836ca8174af2cd02b0c12aee7df04e3704d07f24de759eca527ffe5ef859d373e6e8f429cc626e40c783dc2d04a3ae094cffb0bcdcf78c336905f0ae378798f7407fc4fdb706a0c8ae4db8fcc368848a06124900b3db36b4969d7fa1ebabeafaae360719f30a7f90476ebb66ddb32')
assert len(reg) == 376, len(reg)
ib = reg[-1] >> 3
idxsz = max(4, (7*ib+12)//8)
print('ib=', ib, 'idxsz=', idxsz)
idx = reg[len(reg)-idxsz:]
payload = reg[:len(reg)-idxsz]
print('payload bytes=', len(payload), 'index=', idx.hex())
# fields f0..f6 ib-bits LSB-first from index base
bits = int.from_bytes(idx, 'little')
f = [(bits >> (i*ib)) & ((1 << ib)-1) for i in range(7)]
lane7 = len(payload) - sum(f)
print('lane bytes f0..6=', f, 'lane7=', lane7, 'sum=', sum(f)+lane7)
lanes = []
off = 0
for k in range(8):
    L = f[k] if k < 7 else lane7
    lanes.append(payload[off:off+L])
    off += L
print('lane0 head:', lanes[0][:12].hex())
# lane0: 33b meta (11x3b) then 32b bitmap (try no-align)
def getb(lane, p):
    return (lane[p >> 3] >> (p & 7)) & 1
def getv(lane, p, n):
    v = 0
    for i in range(n):
        v |= getb(lane, p+i) << i
    return v
meta = [getv(lanes[0], i*3, 3) for i in range(11)]
print('meta lens=', meta)
bm = getv(lanes[0], 33, 32)
print('bitmap=0x%08x pop=%d used=%d' % (bm, bin(bm).count('1'), 8*bin(bm).count('1')))
# canonical LSB-first decode tables
def build(lens):
    mx = max(lens)
    bl = [0]*(mx+1)
    for L in lens:
        if L: bl[L] += 1
    code = 0
    nxt = {}
    for L in range(1, mx+1):
        code = (code + bl[L-1]) << 1 if L > 1 else 0
        nxt[L] = code
    # fix: standard canonical
    code = 0; nc = {}
    for L in range(1, mx+1):
        code = (code + (bl[L-1] if L-1 >= 1 else 0)) * 2 if L > 1 else 0
        nc[L] = code
    codes = {}
    for s, L in enumerate(lens):
        if L:
            c = nc[L]; nc[L] += 1
            r = 0
            for i in range(L):
                r = (r << 1) | ((c >> i) & 1)
            # rbit: reverse L bits
            codes[s] = (r, L)
    return codes
mc = build(meta)
print('meta codes:', {s: (bin(c), L) for s, (c, L) in sorted(mc.items())})
# decode 48 vals round-robin
cur = [0]*8
cur[0] = 65
def dec_sym(k, codes, maxL):
    global cur
    acc = 0
    for L in range(1, maxL+1):
        acc |= getb(lanes[k], cur[k]) << (L-1)
        cur[k] += 1
        for s, (c, l) in codes.items():
            if l == L and c == acc:
                return s
    raise Exception('nodecode lane %d' % k)
vals = [dec_sym(i & 7, mc, 7) for i in range(8*bin(bm).count('1'))]
print('vals n=', len(vals), vals)
print('val freq:', sorted(Counter(vals).items()))
# scatter
lens = [0]*256
p = 0
for g in range(32):
    if bm >> g & 1:
        for j in range(8):
            lens[g*8+j] = vals[p]; p += 1
nz = [(i, l) for i, l in enumerate(lens) if l]
print('nonzero lens n=', len(nz))
print('lens by sym:', ' '.join('%02x:%d' % t for t in nz))
# kraft
k = sum(1 << (10-l) for _, l in nz)
print('kraft16=', k, 'OK' if k == 65536 else 'FAIL')
# main codes + 510 symbols
main = build(lens)
syms = [dec_sym(i & 7, main, 10) for i in range(510)]
inh = bytes.fromhex('010a040c220404201a0604212b260b09260616032314061b1b0a1a180c1c1011182701050e01050604081d1322231e17260e140f250e12011d2a082526061920070c040d030f191f0a270d131715082b021e061d180717161d010907141a0910081b1e02212428190301120d0d0e05242426172b072a1f041b0b022a0f051a011226011e0a0728080b16100527101b2b23110d22052a14280906101d0e28070d161a27100f0e191e2c1c080a13141b050309200512060413112718072204182619121c24070c1b2909022b09030328210c2b1921020b032a172329230223290501280407131f2a0201232a130c20122508071e02280611072b152c2b04170c051505030323252929081d041403052c050a1f071422262c1a0b060501160f010306181c161f05201c151102031f240b13200f181a1e0b1127020d1301270f020d07060406020429050505110a02150d092c271a23022522261f25192103240615252813181c07100b21051f090311041b29172c2408222b100207191206102c0e0a01262c2505190f02011e15130e1b0f1b111c02111d1e0a2421282b2522290a021403151f080c1801220e1216031f181c101503161d07071a241d060121202a0b1a2a2802250c170617200c140307120e24212303211604021c06041c2701200104070b040f2c062927090717201d2c15290114221e06190d16042a0312')
ok = bytes(syms) == inh
print('symbols==input:', ok)
if not ok:
    bad = sum(1 for a, b in zip(syms, inh) if a != b)
    print('mismatches=', bad)
# pads per lane
BT = {(7,6):32,(7,7):96,(9,4):8,(9,5):8,(9,6):8,(9,7):72,(10,4):8,(10,5):8,(10,6):40,(10,7):40}
tot = 0
for k in range(8):
    C = cur[k]; L = len(lanes[k]); m = C & 7; kk = (8*L-C) & 7
    if kk == 0 and C < 8*L: kk = 8
    last = lanes[k][-1]
    padbits = [(last >> b) & 1 for b in range(m, 8)] if m else []
    tot += C
    print(f'lane{k}: L={L} C={C} m={m} k={kk} last=0x{last:02x} pads={padbits} btab={BT.get((L,kk),"n/a")}')
print('total bits C=%d 8n=%d kept=%s' % (tot, 8*510, tot < 8*510))
