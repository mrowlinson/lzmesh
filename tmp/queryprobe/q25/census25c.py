"""Q25c: non-L00 detail (tok modes, unlisted-P smear) + tc=3/4 bracket hunt."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from decode25 import decode_cell, BTAB, HERE
from sweep25 import gen_uniform, gen_sk1, run_cell

def issingle(r):
    return (r.get('m1') == 2 and r.get('m2') != 2 and r.get('m3') != 2
            and r.get('m4') != 2 and r.get('rt_ok') and 'out_hex' in r)

def main():
    rows = json.load(open(os.path.join(HERE, 'sweep25.json')))
    rows += json.load(open(os.path.join(HERE, 'sweep25b.json')))
    non = [r for r in rows if r.get('tc', 0) > 1 and r.get('dc') == 0 and issingle(r)]
    print('non cells:', len(non))
    for r in non:
        try:
            d = decode_cell(r)
        except AssertionError as e:
            print(r['name'], 'tc=%s FAIL %s' % (r['tc'], str(e)[:60]))
            continue
        unl = [ln['P'] for ln in d['lanes']
               if (ln['lastL'], ln['k']) not in BTAB]
        lst = [(ln['lane'], ln['lastL'], ln['k'], ln['P']) for ln in d['lanes']
               if (ln['lastL'], ln['k']) in BTAB]
        from collections import Counter
        print('%s tc=%d m1=%d m2=%d m3=%d m4=%d litc=%d maxl=%d listed=%s unlistedP=%s' % (
            r['name'], r['tc'], r['m1'], r['m2'], r['m3'], r['m4'], r['litc'],
            d['maxl'], lst, sorted(Counter(unl).items())))
    # bracket hunt: textures likely to yield tc=2..6 dc=0
    specs = []
    for u in (128, 160, 192, 224):
        for f in range(200, 240):
            specs.append(('U-u%dn6000-f%d' % (u, f), gen_uniform(u, 6000, f)))
    for u in (96, 128, 160):
        for f in range(200, 230):
            specs.append(('U-u%dn8000-f%d' % (u, f), gen_uniform(u, 8000, f)))
    for f in range(700, 760):
        specs.append(('S-sk1f%d' % f, gen_sk1(1770, f)))
    prows = [run_cell(n, d) for n, d in specs]
    json.dump(prows, open(os.path.join(HERE, 'sweep25c.json'), 'w'))
    from collections import Counter
    tc = Counter((r.get('tc'), r.get('dc'), r.get('m1')) for r in prows
                 if r.get('rt_ok'))
    print('hunt cells=%d' % len(prows))
    for k in sorted(tc, key=str):
        print('  tc=%s dc=%s m1=%s n=%d' % (k + (tc[k],)))
    targ = [r for r in prows if r.get('dc') == 0 and issingle(r)
            and r.get('tc') in (2, 3, 4, 5, 6)]
    print('bracket pool tc2-6 single-HUF dc0:', len(targ))
    for r in targ:
        print(' ', r['name'], 'tc=%s litc=%s m2=%s' % (r['tc'], r['litc'], r['m2']))

if __name__ == '__main__':
    main()
