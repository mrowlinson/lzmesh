"""Q25 sweep: uniform + skewed textures -> oracle e01 encodes + footers.
Black-box oq only. Writes rows JSON to q25/."""
import sys, os, json, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import oq

E01 = 0xE01
HERE = os.path.dirname(os.path.abspath(__file__))

def gen_uniform(u, n, f):
    r = random.Random('q25u%dn%df%d' % (u, n, f))
    return bytes(r.randrange(u) for _ in range(n))

def gen_sk1(n, f):
    bag = []
    for s in range(7):
        bag += [s] * 200
    for s in range(7, 44):
        bag += [s] * 10
    r = random.Random('q25sk1n%df%d' % (n, f))
    r.shuffle(bag)
    return bytes(bag[:n])

def run_cell(name, data):
    try:
        blob = oq.encode(data, E01)
    except Exception as e:
        return {'name': name, 'err': 'enc-fail %s' % e}
    if blob is None:
        return {'name': name, 'err': 'enc-none'}
    pc = oq.parse_comp(blob)
    if isinstance(pc, str):
        return {'name': name, 'err': 'parse %s' % pc, 'blen': len(blob)}
    v = oq.verdict(blob, E01, len(data))
    row = {'name': name, 'n': len(data), 'blen': len(blob),
           'status': v[0], 'rt': v[1], **pc}
    if v[0] == 'ok' and v[1] == len(data):
        row['rt_ok'] = True
    else:
        row['rt_ok'] = False
    # keep output hex only for single-block COMP (len check)
    if pc.get('end_ok') and blob[:1] == b'\x01':
        row['out_hex'] = blob.hex()
    return row

def main():
    specs = []
    # home-ish: uniform u=128 n=1770 f0-24
    for f in range(25):
        specs.append(('U-u128n1770-f%d' % f, gen_uniform(128, 1770, f)))
    # away: u=96/160/192 n=1770 f0-9
    for u in (96, 160, 192):
        for f in range(10):
            specs.append(('U-u%dn1770-f%d' % (u, f), gen_uniform(u, 1770, f)))
    # extra u128 f25-49
    for f in range(25, 50):
        specs.append(('U-u128n1770-f%d' % f, gen_uniform(128, 1770, f)))
    # lastL9 hunters: u=160/192 more seeds + bigger n
    for u in (160, 192):
        for f in range(10, 40):
            specs.append(('U-u%dn1770-f%d' % (u, f), gen_uniform(u, 1770, f)))
    for u in (160, 192, 224):
        for f in range(40, 60):
            specs.append(('U-u%dn4000-f%d' % (u, f), gen_uniform(u, 4000, f)))
    # skewed sk1 family
    for f in range(500, 620):
        specs.append(('S-sk1f%d' % f, gen_sk1(1770, f)))
    rows = []
    for name, data in specs:
        rows.append(run_cell(name, data))
    with open(os.path.join(HERE, 'sweep25.json'), 'w') as fh:
        json.dump(rows, fh)
    ok = sum(1 for r in rows if r.get('rt_ok'))
    print('cells=%d rt_ok=%d' % (len(rows), ok))
    # census: L00 candidates tc==1 dc==0 lit-HUF single-HUF
    l00 = [r for r in rows if r.get('tc') == 1 and r.get('dc') == 0
           and r.get('m1') == 2 and r.get('m2') != 2 and r.get('m3') != 2
           and r.get('m4') != 2 and r.get('rt_ok')]
    print('L00-single-HUF-dc0:', len(l00))
    for r in l00[:40]:
        print(r['name'], 'tc=%s lc=%s litc=%s dc=%s modes=%s' % (
            r['tc'], r['lc'], r['litc'], r['dc'], r['modes']))

if __name__ == '__main__':
    main()
