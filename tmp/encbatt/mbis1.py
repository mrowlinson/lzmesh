import subprocess, sys
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt')
from hufx import extract
P = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo'

def oracle_q(data):
    r = subprocess.run([P + '/oracle_probe', 'enc', 'e00'], input=data,
                       capture_output=True, timeout=120)
    b = r.stdout
    if not b or b[0] != 0x01:
        return ('NONE', len(b) if b else 0)
    e = extract(b)
    if 'err' in e:
        return ('ERR', len(b))
    ol = {s: l for s, l in enumerate(e['lens']) if l}
    # identify q: maxlen + B-length (B=66 distinguishes q3 (len3) from q4 (len2))
    return (max(ol.values()), len(b), ol.get(66), ol.get(65),
            sorted(set(ol.values())))

print('b | omax oblen Blen Alen distinct')
for b in [1, 2, 3, 4, 5, 6, 8, 10, 12, 14, 16, 20, 24, 30, 40, 60, 100]:
    data = b'A' * 300 + b'B' * b + b'XYZ'
    print(b, oracle_q(data))
