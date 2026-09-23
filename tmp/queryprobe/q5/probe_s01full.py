"""probe_s01full.py — FULL L0[6]+L0[4] on s01ctx-n100 + T=1 s01ctx hunt (530)."""
import glob
from o5 import dec, parse_comp, lane_heads
import o5

# (1) parse-only scan for T=1 s01ctx (inactive head with bit2)
for f in sorted(glob.glob('mint_s01ctx-*.bin')):
    b = open(f,'rb').read(); p = parse_comp(b)
    L0, heads, lanes, flens, payload = lane_heads(b, p)
    inact2 = [k+1 for k in range(7) if (heads[k] & 3) == 0 and (heads[k] & 4)]
    act = [k+1 for k in range(7) if (heads[k] & 3) != 0]
    print('%s L0=%s heads=%s act=%s T-heads=%s' % (f, L0.hex(),
          ' '.join('%02x' % h for h in heads), act, inact2), flush=True)

# (2) FULL sweeps on n100
b = open('mint_s01ctx-n100.bin','rb').read(); raw = open('mint_s01ctx-n100.raw','rb').read()
n = len(raw)
a6 = [v for v in range(256)
      if dec(0xE00, b[:17]+bytes([v])+b[18:], n+16)[0] != 0]
print('FULL L0[6] n=%d: %s' % (len(a6), ' '.join('%02x' % v for v in a6)), flush=True)
a4 = [v for v in range(256)
      if dec(0xE00, b[:15]+bytes([v])+b[16:], n+16)[0] != 0]
print('FULL L0[4] n=%d odd=%d zero=%s' % (len(a4),
      sum(1 for v in a4 if v & 1), (0 in a4)), flush=True)
open('res_s01full.txt','w').write(
    'L06 n=%d: %s\nL04 n=%d odd=%d zero=%s: %s\n' % (len(a6),
    ' '.join('%02x' % v for v in a6), len(a4), sum(1 for v in a4 if v & 1),
    (0 in a4), ' '.join('%02x' % v for v in a4)))
print('decodes=', o5.ORACLE_DECODES)
