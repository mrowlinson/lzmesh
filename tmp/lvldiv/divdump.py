#!/usr/bin/env python3
"""divdump.py — first-diff + block parses + token compare for cell pairs. usage: divdump.py CELL LVL LVL..."""
import sys
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/lvldiv')
from divparse import walk, parse_cmp, decode_tok, first_diff, hexctx, expand_rep

ROOT = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/lvldiv'

def show(cell, lv):
    p = f'{ROOT}/enc/{cell}.{lv}.bin'
    b = open(p, 'rb').read()
    print(f'--- {cell} {lv} len={len(b)} fnv8ish={__import__("hashlib").sha256(b).hexdigest()[:8]}')
    blks, end, st = walk(b)
    print(f'walk={st} end={end} nblk={len(blks)}')
    for kind, pos, adv, f in blks:
        if kind == 'raw':
            print(f'  raw@{pos} dec={f["decoded_size"]} adv={adv}')
            continue
        try:
            c = parse_cmp(b, pos, f)
        except Exception as ex:
            print(f'  cmp@{pos} PARSE-FAIL {ex} hdr={f}'); continue
        print(f'  cmp@{pos} dec={f["decoded_size"]} bit={c["bit"]} foot={c["foot"]} region={c["region"]} flags={c["flags"]:04x} modes={c["modes"]} tc={c["tc"]} lc={c["lc"]} litc={c["litc"]} dc={c["dc"]} curok={c["cur_ok"]}')
        for k in ('lit', 'tok', 'len', 'dst'):
            v = c['got'][k]
            if v is None:
                print(f'    {k}: HUF'); continue
            if k == 'tok':
                toks = expand_rep(v, c['tc']) if c['modes']['tok'] == 1 else v
                print(f'    tok raw={v.hex()[:64]} n={len(toks)}')
                for i, x in enumerate(toks[:16]):
                    print(f'      t{i}={x:02x} {decode_tok(x)}')
                if len(toks) > 16: print(f'      … +{len(toks)-16} more')
            elif k == 'len':
                vv = expand_rep(v, c['lc']) if c['modes']['len'] == 1 else v
                print(f'    len: {vv.hex()[:96]} n={len(vv)}')
            elif k == 'dst':
                vv = expand_rep(v, c['dc']) if c['modes']['dst'] == 1 else v
                print(f'    dst syms: {vv.hex()[:96]} n={len(vv)}')
            else:
                print(f'    lit: n={len(v)} head={v[:16].hex()}')
    return b

if __name__ == '__main__':
    cell = sys.argv[1]; lvs = sys.argv[2:]
    bs = {}
    for lv in lvs:
        bs[lv] = show(cell, lv)
    for i in range(len(lvs)):
        for j in range(i + 1, len(lvs)):
            a, b_ = bs[lvs[i]], bs[lvs[j]]
            o = first_diff(a, b_)
            print(f'first-diff {lvs[i]}-vs-{lvs[j]}: off={o} ' + (hexctx(a, o - 4) + ' VS ' + hexctx(b_, o - 4) if o >= 0 else 'IDENTICAL'))
