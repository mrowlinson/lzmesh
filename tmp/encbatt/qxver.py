import json, glob, os
C = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/qxcache'
def w23(u, m):
    w = 34 - (32 - (u - 1).bit_length()) if u > 1 else 1
    return min(w, m)
nbad = ntot = 0
for f in sorted(glob.glob(C + '/*.json')):
    tag = os.path.basename(f)[:-5]
    info = json.load(open(f))
    Q = {}
    for line in open('%s/%s.qx' % (C, tag)):
        p = line.split()
        if line.startswith('Q q=') and 'qm=' in p[2]:
            q = int(p[1].split('=')[1]); qm = int(p[2].split('=')[1])
            if 'tot=' in line:
                kv = dict(x.split('=') for x in p[3:] if '=' in x)
                Q[(q, qm)] = int(kv['tot'])
    # port choice: sym q=10 (w23(256,10)), meta qm=w23(11,5)=5 w/ doubling
    qm = 5
    while (10, qm) not in Q and qm > 1:
        qm -= 1
    pt = Q.get((10, qm))
    ntot += 1
    if pt != info['pblen']:
        nbad += 1
        print('%s pblen=%d probe(10,%d)=%s' % (tag, info['pblen'], qm, pt))
print('tot=%d bad=%d' % (ntot, nbad))
