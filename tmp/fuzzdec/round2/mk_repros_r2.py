#!/usr/bin/env python3
"""Extract smallest R2 repro per class + live-verify vs frozen pair."""
import base64, hashlib, json, os, subprocess
R1='/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec'; R2=R1+'/round2'
O=[R2+'/bin/oracle_probe.frozen']; P=[R2+'/bin/port_cli.frozen']
RD=R2+'/repros'; os.makedirs(RD,exist_ok=True)
def run(argv,sel,data,ds):
    e=dict(os.environ,DECODE_SIZE=str(ds))
    p=subprocess.run(argv+['dec',sel],input=data,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=60,env=e)
    return (p.returncode,p.stdout)
pool={}
for s in ['%02d'%i for i in range(8)]:
    for line in open('%s/shard%s.pool.jsonl'%(R1,s)):
        r=json.loads(line); pool[(s,r['input'],r['selector'])]=r
picks={  # name -> (shard,input,sel,mut_idx or None)
 'R2R1-diff-valid':  ('02','s05-n4096-sparse','0xe05',None),
 'R2R2-diff-mut':    ('00','s00-n4097-period','0xe09',20),
 'R2R3-asym-valid':  ('00','s01-n33-period','0xe01',None),
 'R2R4-asym-mut':    ('00','s00-n129-period','0xe01',40),
 'R2R5-reverse-mut': ('00','s01-n100-sparse','0xe00',13),
}
mani=[]
for name,(s,i,sel,m) in picks.items():
    pr=pool[(s,i,sel)]; raw=pr['raw_len']; ds=raw+1024
    if m is None:
        data=base64.b64decode(pr['stream_b64']); prov='pool shard%s %s %s'% (s,i,sel)
    else:
        v='%s/shard%s/vectors/%s-%s-m%d.bin'%(R2,s,i,sel,m)
        data=open(v,'rb').read(); prov='mutant %s (op+seed in shard%s vector meta)'%(v.split('/')[-1],s)
    fn='%s-%s-%s-%s.bin'%(name,i,sel,'valid' if m is None else 'm%d'%m)
    open(RD+'/'+fn,'wb').write(data)
    cs=sel.split('x')[-1]
    orc,oo=run(O,cs,data,ds); prc,po=run(P,cs,data,ds)
    if orc==0 and prc==0: got='both-ok '+('EQUAL' if oo==po else 'DIFF olen=%d plen=%d'% (len(oo),len(po)))
    else: got='oracle=%s port=%s'%({0:'ok',10:'refused'}.get(orc,'rc%d'%orc),{0:'ok',10:'refused'}.get(prc,'rc%d'%prc))
    meta=dict(name=name,file=fn,shard=s,input=i,selector=sel,mut_idx=m,raw_len=raw,
              stream_len=len(data),sha16=hashlib.sha256(data).hexdigest()[:16],
              head=data[:24].hex(),provenance=prov,verify=got)
    json.dump(meta,open(RD+'/'+fn+'.meta','w'),indent=2)
    mani.append(meta)
    print('%s raw=%d len=%d %s sha=%s'%(name,raw,len(data),got,meta['sha16']))
json.dump(mani,open(RD+'/manifest.json','w'),indent=2)
print('repros in',RD)
