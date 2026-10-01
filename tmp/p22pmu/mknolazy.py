#!/usr/bin/env python3
# mknolazy.py — P22-PMU: regenerate enc_nolazy.c (Vnolazy-equivalent COPY).
# Same 1-anchor transform as P21 mkablate.py v_nolazy; port/ untouched.
import os
HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.abspath(os.path.join(HERE, '..', '..'))
src = open(os.path.join(WT, 'port', 'src', 'lzmesh_enc.c')).read()
old = '        if (chave && !cis_rep && !lzmesh_m1_long_take(level, clen)'
assert src.count(old) == 1, 'anchor x%d' % src.count(old)
src = src.replace(old, '        if (0 && chave && !cis_rep && !lzmesh_m1_long_take(level, clen) /* P22-PMU nolazy */', 1)
open(os.path.join(HERE, 'enc_nolazy.c'), 'w').write(src)
print('enc_nolazy.c written; build: cc -O2 -std=c11 -Iport/include -o tmp/p22pmu/port_loop_nolazy tmp/p22pmu/port_loop.c tmp/p22pmu/enc_nolazy.c port/src/lzmesh_dec.c')
