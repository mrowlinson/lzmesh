"""Scan Random(s) seeds for Q25 anchor signatures to infer seed mapping."""
import sys, random
sys.path.insert(0, '..')
sys.path.insert(0, '.')
import oq
from decode26 import trueparse

BTAB = {(7, 6): 32, (7, 7): 96, (9, 4): 8, (9, 5): 8, (9, 6): 8, (9, 7): 72}

found_L0a = []
found_T2 = []
for s in range(400):
    r = random.Random(s)
    d = bytes(r.randrange(128) for _ in range(1770))
    b = oq.encode(d, 0xE01)
    c = trueparse(b)
    if 'err' in c:
        continue
    ks = [(e['lastL'], e['k'], e['P']) for e in c['lanekeys']]
    if ks[0] == (7, 6, 32) and ks[1] == (7, 7, 96):
        found_L0a.append(s)
    n77 = sum(1 for x in ks if x == (7, 7, 96))
    if c['tc'] == 2 and n77 == 4:
        ok = all((x[0], x[1]) in BTAB and BTAB[(x[0], x[1])] == x[2]
                 or ((x[0], x[1]) not in BTAB and x[2] == 0) for x in ks)
        if ok:
            found_T2.append(s)
print('L0a-shape seeds:', found_L0a)
print('T2-shape seeds:', found_T2)
