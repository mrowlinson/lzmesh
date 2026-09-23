#!/usr/bin/env python3
"""Re-drive R1 valid-asym rows that agreed in R2: prove both-ok-equal closure."""
import base64, json, os, subprocess
R1='/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec'; R2=R1+'/round2'
O=[R2+'/bin/oracle_probe.frozen']; P=[R2+'/bin/port_cli.frozen']
def run(argv,sel,data,ds):
    e=dict(os.environ,DECODE_SIZE=str(ds))
    p=subprocess.run(argv+['dec',sel],input=data,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=60,env=e)
    return (p.returncode,p.stdout)
pool={}
for s in ['%02d'%i for i in range(8)]:
    for line in open('%s/shard%s.pool.jsonl'%(R1,s)):
        r=json.loads(line); pool[(s,r['input'],r['selector'])]=r
r1=set()
for s in ['%02d'%i for i in range(8)]:
    for line in open('%s/shard%s/findings.jsonl'%(R1,s)):
        r=json.loads(line)
        if r['bucket']=='DEC_ZERO_ASYM' and r.get('check')=='DEC_VALID':
            r1.add((s,r['input'],r['selector']))
r2f=set()
for s in ['%02d'%i for i in range(8)]:
    for line in open('%s/shard%s/findings.jsonl'%(R2,s)):
        r=json.loads(line)
        if r.get('check')=='DEC_VALID': r2f.add((s,r['input'],r['selector']))
todo=sorted(r1-r2f)
print('redrive rows:',len(todo))
from collections import Counter
c=Counter(); ex=[]
for (s,i,sel) in todo:
    pr=pool[(s,i,sel)]; data=base64.b64decode(pr['stream_b64']); ds=pr['raw_len']+1024
    cs=sel.split('x')[-1]
    orc,oo=run(O,cs,data,ds); prc,po=run(P,cs,data,ds)
    if orc==0 and prc==0 and oo==po: c['both-ok-equal']+=1
    elif orc==0 and prc==0: c['both-ok-DIFF?!']+=1; ex.append((s,i,sel))
    else: c['o%d/p%d'%(orc,prc)]+=1; ex.append((s,i,sel,orc,prc))
print(dict(c))
for e in ex[:10]: print('EX',e)
