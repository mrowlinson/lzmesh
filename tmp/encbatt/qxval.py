import subprocess, json, glob, os, sys
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt')
from hufx import extract
P = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo'
CS = ['/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/qxcache',
      '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/qxcache2']
fixed = regress = stilldiff = stillident = 0
fixlist = []
reglist = []
import itertools
for f in sorted(itertools.chain(*[glob.glob(C + '/*.json') for C in CS])):
    C = os.path.dirname(f)
    tag = os.path.basename(f)[:-5]
    info = json.load(open(f))
    data = open('%s/%s.bin' % (C, tag), 'rb').read()
    was_ident = info['ident'] if 'qxcache2' not in C else tag.startswith('r-')
    r = subprocess.run([P + '/port_cli', 'enc', 'e00'], input=data,
                       capture_output=True, timeout=120)
    pb = r.stdout
    ol = {int(k): v for k, v in info['olens'].items()}
    oml = {int(k): v for k, v in info['omlens'].items()}
    now_ident = False
    if pb and pb[0] == 0x01:
        e = extract(pb)
        if 'err' not in e:
            pl = {s: l for s, l in enumerate(e['lens']) if l}
            pml = {s: l for s, l in enumerate(e['mlens']) if l}
            now_ident = (pl == ol and pml == oml and len(pb) == info['oblen'])
    if was_ident and now_ident:
        stillident += 1
    elif was_ident and not now_ident:
        regress += 1
        reglist.append(tag)
    elif not was_ident and now_ident:
        fixed += 1
        fixlist.append(tag)
    else:
        stilldiff += 1
print('FIXED=%d REGRESS=%d STILLDIFF=%d STILLIDENT=%d' % (fixed, regress, stilldiff, stillident))
print('fix:', fixlist)
print('regress:', reglist)
