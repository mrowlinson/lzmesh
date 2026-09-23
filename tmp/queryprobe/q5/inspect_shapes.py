"""inspect_shapes.py — parse-only diversity scan of minted Q1 hits (0 decodes)."""
import glob
from o5 import parse_comp, lane_heads

rows = []
for f in sorted(glob.glob('mint_*.bin')):
    b = open(f, 'rb').read()
    p = parse_comp(b)
    L0, heads, lanes, flens, payload = lane_heads(b, p)
    tags = [h & 3 for h in heads]
    odd = [h & 1 for h in heads]
    rows.append((p['len'], f, L0.hex(), ' '.join('%02x' % h for h in heads),
                 ''.join(map(str, tags)), ''.join(map(str, odd)), p['ds']))
for r in rows:
    print('len=%d ds=%d L0=%s heads=%s low2=%s bit0=%s %s' % (
        r[0], r[6], r[2], r[3], r[4], r[5], r[1]))
