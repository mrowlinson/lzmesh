#!/usr/bin/env python3
"""R3 preview: redrive R2 61 now-DIFF valid rows vs frozen R3 pair."""
import base64, json, os, subprocess
R1='/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec'; R3=R1+'/round3'
O=[R3+'/bin/oracle_probe.frozen']; P=[R3+'/bin/port_cli.frozen']
def run(argv,sel,data,ds):
    e=dict(os.environ,DECODE_SIZE=str(ds))
    p=subprocess.run(argv+['dec',sel],input=data,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=60,env=e)
    return (p.returncode,p.stdout)
pool={}
for s in ['%02d'%i for i in range(8)]:
    for line in open('%s/shard%s.pool.jsonl'%(R1,s)):
        r=json.loads(line); pool[(s,r['input'],r['selector'])]=r
diff61=[]
for s in ['%02d'%i for i in range(8)]:
    for line in open('%s/round2/shard%s/findings.jsonl'%(R1,s)):
        r=json.loads(line)
        if r['bucket']=='DEC_DIFF' and r.get('check')=='DEC_VALID':
            diff61.append((s,r['input'],r['selector']))
print('R2 DIFF61 rows:',len(diff61))
from collections import Counter
c=Counter(); ex=[]
for (s,i,sel) in sorted(diff61):
    pr=pool[(s,i,sel)]; data=base64.b64decode(pr['stream_b64']); ds=pr['raw_len']+1024
    cs=sel.split('x')[-1]
    orc,oo=run(O,cs,data,ds); prc,po=run(P,cs,data,ds)
    if orc==0 and prc==0 and oo==po: c['both-ok-equal']+=1
    elif orc==0 and prc==0: c['both-ok-DIFF-STILL']+=1; ex.append((s,i,sel,len(oo),len(po)))
    else: c['o%d/p%d'%(orc,prc)]+=1; ex.append((s,i,sel,orc,prc))
print(dict(c))
for e in ex: print('EX',e)
