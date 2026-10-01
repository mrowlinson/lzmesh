#!/usr/bin/env python3
# summarize.py — cells.csv + TSVs -> per-rep means with run-spread, per-byte table.
import csv, glob, os, statistics
from collections import defaultdict
P='tmp/p22pmu'; N=262144
rows=list(csv.DictReader(open(f'{P}/cells.csv')))
per=defaultdict(list)  # (mode,side,metric)->[per-rep...]
for r in rows:
    per[(r['mode'],r['side'],r['metric'])].append(float(r['sum'])/int(r['reps']))
print('=== PMU per-rep means (3 runs) + spread% = (max-min)/mean ===')
for mode in ['bottlenecks','l1d','branch','call']:
    print(f'--- {mode} ---')
    mets=sorted({m for (mo,s,m) in per if mo==mode})
    print('%-22s %3s %15s %15s %15s %8s'%('metric','n','port','orc','nolazy','spread'))
    for m in mets:
        line='%-22s'%m
        for s in ['port','orc','nolazy']:
            v=per.get((mode,s,m),[])
            if not v: line+=' %15s'%'--'
            else:
                mu=statistics.mean(v); sp=100*(max(v)-min(v))/mu if mu else 0
                line+=' %15.4g'%mu
                if s=='port': pline=sp
        print(line)
print()
print('=== per input byte (means) ===')
for mode in ['l1d','branch','call']:
    print(f'--- {mode} ---')
    mets=sorted({m for (mo,s,m) in per if mo==mode})
    print('%-22s %12s %12s %12s %10s'%('metric/B','port','orc','nolazy','port/orc'))
    for m in mets:
        pv=statistics.mean(per[(mode,'port',m)])
        ov=statistics.mean(per[(mode,'orc',m)]) if (mode,'orc',m) in per else None
        nv=statistics.mean(per[(mode,'nolazy',m)]) if (mode,'nolazy',m) in per else None
        print('%-22s %12.4g %12.4g %12s %10s'%(m,pv/N,ov/N if ov else 0,nv/N if nv else '--','%.2f'%(pv/ov) if ov else '--'))
print()
print('=== bottlenecks stall split (fraction of slots, mean of runs) ===')
for s in ['port','orc','nolazy']:
    tot={}; 
    for m in ['useful','delivery','discarded','processing']:
        v=per.get(('bottlenecks',s,m),[])
        if v: tot[m]=statistics.mean(v)
    S=sum(tot.values())
    print(s,' '.join('%s=%.3f'%(k,tot[k]/S) for k in ['useful','delivery','discarded','processing']),'rowsum=%.0f'%S)
print()
print('=== cycles cross-check across modes (per-rep mean) ===')
for s in ['port','orc','nolazy']:
    print(s, {mo: '%.4g'%statistics.mean(per[(mo,s,'cycle')]) for mo in ['bottlenecks','l1d','branch','call'] if (mo,s,'cycle') in per})
print()
print('=== wall ns/rep medians from TSVs (per run) ===')
for tag in sorted(glob.glob(f'{P}/tsv/*.tsv')):
    ns=[]
    for ln in open(tag):
        p=ln.rstrip().split('\t')
        if len(p)==6: ns.append(int(p[5]))
    ns.sort()
    print('%-24s n=%4d med=%9d min=%9d'%(os.path.basename(tag)[:-4],len(ns),ns[len(ns)//2],ns[0]) if ns else tag)
