#!/usr/bin/env python3
# sep1: band-width decomposition for R24 tL5d stack arm (B1P2+PGO) + pgoonly.
# Q: what drives the OV band width? what would narrow it?
import os, glob, statistics as st

MIB = 1024 * 1024

def load(armdir):
    # -> {(corpus,level,op): {(run,rep): ns}}
    out = {}
    for runf in sorted(glob.glob(os.path.join(armdir, 'run*.tsv'))):
        run = int(''.join(c for c in os.path.basename(runf) if c.isdigit()))
        rows = [l.split('\t') for l in open(runf) if not l.startswith('#')]
        # 24 cells x 7 reps in file order; track rep index per cell
        seen = {}
        for r in rows:
            corp, lvl, op = r[0], int(r[1]), r[2]
            key = (corp, lvl, op)
            rep = seen.get(key, 0) + 1
            seen[key] = rep
            ns = int(r[5])
            if ns <= 0:
                continue
            raw = int(r[3]) if op == 'enc' else int(r[4])
            mibs = raw / ns * 1e9 / MIB
            out.setdefault(key, {})[(run, rep)] = mibs
    return out

def pooled(d):
    v = sorted(d.values())
    n = len(v)
    q = lambda p: v[min(n - 1, int(p * n))]
    return st.median(v), q(0.1), q(0.9), n

def report(name, base, opt, cells):
    print(f'=== {name} ===')
    for key in cells:
        corp, lvl, op = key
        b, o = base.get(key, {}), opt.get(key, {})
        bm, blo, bhi, bn = pooled(b)
        om, olo, ohi, onn = pooled(o)
        up = (om - bm) / bm * 100
        sep = 'SEP' if (olo > bhi or ohi < blo) else 'OV'
        print(f'{corp[:4]}-L{lvl}{op[0]}: base {bm:.2f} ({blo:.2f}-{bhi:.2f}) opt {om:.2f} ({olo:.2f}-{ohi:.2f}) {up:+.1f}% {sep} n={bn}/{onn}')
        # per-rep medians
        for arm, d, tag in ((b, b, 'base'), (o, o, 'opt')):
            byrep = {}
            for (run, rep), v in d.items():
                byrep.setdefault(rep, []).append(v)
            meds = [st.median(byrep[r]) for r in sorted(byrep)]
            print(f'  {tag} repmed: ' + ' '.join(f'{m:.1f}' for m in meds))
        # per-run medians
        for d, tag in ((b, 'base'), (o, 'opt')):
            byrun = {}
            for (run, rep), v in d.items():
                byrun.setdefault(run, []).append(v)
            meds = [(r, st.median(byrun[r])) for r in sorted(byrun)]
            print(f'  {tag} runmed: ' + ' '.join(f'r{r}={m:.1f}' for r, m in meds))
        # drop-rep1
        b1 = {k: v for k, v in b.items() if k[1] != 1}
        o1 = {k: v for k, v in o.items() if k[1] != 1}
        bm1, blo1, bhi1, _ = pooled(b1)
        om1, olo1, ohi1, _ = pooled(o1)
        up1 = (om1 - bm1) / bm1 * 100
        sep1 = 'SEP' if (olo1 > bhi1 or ohi1 < blo1) else 'OV'
        print(f'  drop1: base {bm1:.2f} ({blo1:.2f}-{bhi1:.2f}) opt {om1:.2f} ({olo1:.2f}-{ohi1:.2f}) {up1:+.1f}% {sep1}')
        print(f'  width: base {bhi-blo:.1f}->{bhi1-blo1:.1f} opt {ohi-olo:.1f}->{ohi1-olo1:.1f} | opt-lo src: {sorted(o.items(), key=lambda kv: kv[1])[:4]}')
        print(f'  base-hi src: {sorted(b.items(), key=lambda kv: -kv[1])[:4]}')
        # paired diffs
        common = sorted(set(b) & set(o))
        diffs = [(o[k] - b[k]) / b[k] * 100 for k in common]
        diffs.sort()
        pos = sum(1 for d in diffs if d > 0)
        print(f'  paired: med {st.median(diffs):+.1f}% p10 {diffs[3]:+.1f} p90 {diffs[-4]:+.1f} pos {pos}/{len(diffs)}')
        print()

ROOT = '<r24tL5d-extract>'
CELLS = [('text-256k.bin', 5, 'dec'), ('text-256k.bin', 1, 'dec'), ('text-256k.bin', 9, 'dec')]
stack_b = load(ROOT + '/ab-gate/ab-pgo/bbase')
stack_o = load(ROOT + '/ab-gate/ab-pgo/bnew')
report('STACK ab-gate/ab-pgo (base-std vs B1P2+PGO)', stack_b, stack_o, CELLS)
pg_b = load(ROOT + '/ab-pgoonly/ab-pgoonly/bbase')
pg_o = load(ROOT + '/ab-pgoonly/ab-pgoonly/bnew')
report('PGOONLY ab-pgoonly (base-std vs base-PGO)', pg_b, pg_o, CELLS)
