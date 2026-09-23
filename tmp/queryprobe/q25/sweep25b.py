"""Q25b: lastL-10 hunter batch + non-L00 row-(b) pool. Appends sweep25b.json."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sweep25 import gen_uniform, gen_sk1, run_cell, HERE

def main():
    specs = []
    for f in range(60, 100):
        specs.append(('U-u224n4000-f%d' % f, gen_uniform(224, 4000, f)))
    for u in (192, 224):
        for f in range(100, 120):
            specs.append(('U-u%dn6000-f%d' % (u, f), gen_uniform(u, 6000, f)))
    for f in range(620, 700):
        specs.append(('S-sk1f%d' % f, gen_sk1(1770, f)))
    rows = [run_cell(n, d) for n, d in specs]
    json.dump(rows, open(os.path.join(HERE, 'sweep25b.json'), 'w'))
    ok = sum(1 for r in rows if r.get('rt_ok'))
    print('cells=%d rt_ok=%d' % (len(rows), ok))
    l00 = [r for r in rows if r.get('tc') == 1 and r.get('dc') == 0
           and r.get('m1') == 2 and r.get('m2') != 2 and r.get('m3') != 2
           and r.get('m4') != 2 and r.get('rt_ok')]
    non = [r for r in rows if r.get('tc', 0) > 1 and r.get('dc') == 0
           and r.get('m1') == 2 and r.get('m2') != 2 and r.get('m3') != 2
           and r.get('m4') != 2 and r.get('rt_ok') and 'out_hex' in r]
    print('L00:', len(l00), 'nonL00-single-HUF-dc0:', len(non))
    for r in non[:20]:
        print(r['name'], 'tc=%s litc=%s' % (r['tc'], r['litc']))

if __name__ == '__main__':
    main()
