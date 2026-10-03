#!/usr/bin/env python3
"""r19memo -S census: u37_parse region asm/ld/st/br/bl + spill/reload."""
import re
import sys

FILES = {'tip': 'enc_tip.s', 'lo': 'enc_fuse_lo.s', 'full': 'enc_fuse_full.s'}
ASM = '/Volumes/NVME/lzmesh-cleanroom/waves/r19-memo/asm/'


def census(path):
    txt = open(path).read().split('\n')
    s = next(i for i, l in enumerate(txt) if 'Begin function lzmesh_u37_parse' in l)
    e = next(i for i, l in enumerate(txt)
             if i > s and 'Begin function' in l)
    reg = txt[s:e]
    n_asm = n_ld = n_st = n_br = n_bl = n_spill = n_reload = 0
    for ln in reg:
        m = re.match(r'^\t([a-z][a-z0-9.]*)(\s|$)', ln)
        if not m:
            continue
        op = m.group(1)
        n_asm += 1
        if op.startswith('ld'):
            n_ld += 1
        if op.startswith('st'):
            n_st += 1
        if (op == 'b' or op.startswith('b.') or op in ('bl', 'blr', 'br', 'ret')
                or op.startswith('cb') or op.startswith('tb')):
            n_br += 1
        if op in ('bl', 'blr'):
            n_bl += 1
        if '[sp' in ln:
            if op.startswith('st'):
                n_spill += 1
            elif op.startswith('ld'):
                n_reload += 1
    return {'lines': e - s, 'asm': n_asm, 'ld': n_ld, 'st': n_st, 'br': n_br,
            'bl': n_bl, 'spill': n_spill, 'reload': n_reload}


base = None
for k, f in FILES.items():
    c = census(ASM + f)
    if base is None:
        base = c
        print(f"{k}: asm={c['asm']} ld={c['ld']} st={c['st']} br={c['br']} "
              f"bl={c['bl']} spill={c['spill']} reload={c['reload']} "
              f"(file {open(ASM+f).read().count(chr(10))})")
    else:
        d = {kk: c[kk] - base[kk] for kk in c}
        print(f"{k}: asm={c['asm']} ({d['asm']:+d}) ld={c['ld']} ({d['ld']:+d}) "
              f"st={c['st']} ({d['st']:+d}) br={c['br']} ({d['br']:+d}) "
              f"bl={c['bl']} ({d['bl']:+d}) spill={c['spill']} ({d['spill']:+d}) "
              f"reload={c['reload']} ({d['reload']:+d})")
