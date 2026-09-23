import sys, struct
from hufx import extract, lanes_of, bitstr, canon
blob = open(sys.argv[1],'rb').read()
inp = open(sys.argv[2],'rb').read()
e = extract(blob)
d = lanes_of(blob)
lens = e['lens']
codes = canon(lens, 10)
dec = {}
for s, c in codes.items(): dec[(lens[s], c)] = s
lbits = [bitstr(x) for x in d['lanes']]
pos = e['pos'][:]
syms = []
for i in range(len(inp)):
    k = i & 7; p = pos[k]; acc = 0; found = None
    for ln in range(1, 11):
        if p >= len(lbits[k]): break
        if lbits[k][p] == '1': acc |= (1 << (ln - 1))
        p += 1
        if (ln, acc) in dec: found = dec[(ln, acc)]; break
    if found is None:
        print('DECODE-FAIL at symbol', i); sys.exit(1)
    syms.append(found); pos[k] = p
ok = bytes(syms) == inp
print('decoded-symbols:', len(syms), 'MATCH' if ok else 'MISMATCH')
if not ok:
    for i,(a,b) in enumerate(zip(syms, inp)):
        if a != b: print('first mismatch at', i, a, b); break
