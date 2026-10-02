#!/usr/bin/env python3
"""R2-ENC9 FULL byte prescreen: variant-vs-base over battery FULL inputs.

Bytes-only, load-robust. Reuses port/tests/battery/battery.py corpus
generation (same seeds => same bytes). DIV=0 here ==> oracle-battery
NEW=0/FIXED=0 trivially (variant == base on every cell).
"""
import argparse, concurrent.futures, hashlib, json, os, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'port', 'tests', 'battery'))
import battery as B  # noqa: E402  (corpus_for_seed reuse)


def run_cli(cli, sel, data, timeout):
    try:
        p = subprocess.run([cli, 'enc', sel], input=data, capture_output=True,
                           timeout=timeout)
        return p.returncode, p.stdout
    except subprocess.TimeoutExpired:
        return 'TIMEOUT', b''


def one(args, base, new, sel, iid, data, timeout):
    brc, bout = run_cli(base, sel, data, timeout)
    nrc, nout = run_cli(new, sel, data, timeout)
    if brc != nrc:
        return (iid, sel, f'RC {brc} vs {nrc}', len(bout), len(nout), '', '')
    if brc != 0:
        return None  # matched refusal/crash parity (rc equal, nonzero)
    if bout != nout:
        return (iid, sel, 'DIV', len(bout), len(nout),
                hashlib.sha256(bout).hexdigest()[:16],
                hashlib.sha256(nout).hexdigest()[:16])
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--base', required=True)
    ap.add_argument('--new', required=True)
    ap.add_argument('--seeds', type=int, default=17)
    ap.add_argument('--seed-offset', type=int, default=0)
    ap.add_argument('--selectors', default='e00,e01,e05,e09')
    ap.add_argument('--jobs', type=int, default=8)
    ap.add_argument('--timeout', type=int, default=120)
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    sels = [f'{int(x, 16):x}' for x in a.selectors.split(',')]
    cells = []
    for seed in range(a.seed_offset, a.seed_offset + a.seeds):
        for iid, data in B.corpus_for_seed(seed, 'full'):
            for sel in sels:
                cells.append((seed, sel, iid, data))
    t0 = time.time()
    divs, done = [], [0]
    with concurrent.futures.ThreadPoolExecutor(max_workers=a.jobs) as ex:
        futs = {ex.submit(one, a, a.base, a.new, sel, iid, data, a.timeout):
                (iid, sel) for _, sel, iid, data in cells}
        for f in concurrent.futures.as_completed(futs):
            done[0] += 1
            if done[0] % 2000 == 0:
                print(f'... {done[0]}/{len(cells)} div={len(divs)}',
                      flush=True)
            r = f.result()
            if r:
                divs.append(r)
    with open(os.path.join(a.out, 'div.tsv'), 'w') as fh:
        fh.write('input\tselector\tkind\tbase_len\tnew_len\tbase_sha16\tnew_sha16\n')
        for r in sorted(divs):
            fh.write('\t'.join(str(x) for x in r) + '\n')
    summ = {'cells': len(cells), 'div': len(divs),
            'seconds': round(time.time() - t0, 1),
            'base': a.base, 'new': a.new, 'seeds': a.seeds,
            'seed_offset': a.seed_offset, 'selectors': a.selectors}
    json.dump(summ, open(os.path.join(a.out, 'summary.json'), 'w'), indent=1)
    print(json.dumps(summ))
    return 1 if divs else 0


if __name__ == '__main__':
    sys.exit(main())
