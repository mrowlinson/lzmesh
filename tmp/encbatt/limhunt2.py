import subprocess, random
from hufx import extract
P='/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo'
PL=P+'/probe-r4/probe_lim'
def oracle(data):
    r=subprocess.run([P+'/oracle_probe','enc','e00'],input=data,capture_output=True,timeout=120)
    b=r.stdout
    if not b or b[0]!=0x01: return None,None
    e=extract(b)
    if 'err' in e: return None,None
    return {s:l for s,l in enumerate(e['lens']) if l}, b
def portq(data,fn):
    open(fn,'wb').write(data)
    r=subprocess.run([PL,fn],capture_output=True,text=True,timeout=120)
    out={}; used=None
    for line in r.stdout.splitlines():
        if line.startswith('n='): used=int(line.split('used=')[1])
        if line.startswith('q'):
            q=int(line[1:line.index(':')]); body=line.split('r=')[1]
            if body.startswith('0'): out[q]=None
            else:
                d={}
                for tok in body.split()[1:]:
                    s,l=tok.split(':'); d[int(s)]=int(l)
                out[q]=d
    return used,out
random.seed(99)
FN='/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/limhunt.bin'
rows=[]
for t in range(60):
    n=random.choice([60,100,150,250,400,700,1200])
    k=random.choice([3,4,5,6,8,10,14,20])
    alpha=random.sample(range(256),k)
    r=random.Random(5000+t)
    w=[r.random()**2 for _ in range(k)]
    tot=sum(w); w=[x/tot for x in w]
    data=bytes(r.choices(alpha,weights=w,k=n))
    ol,blob=oracle(data)
    if ol is None: continue
    used,pl=portq(data,FN)
    match=[q for q in range(2,11) if pl[q]==ol]
    import collections
    fq=collections.Counter(data)
    mx=max(fq.values())
    rows.append((t,n,used,mx,match,sorted(ol.values())))
for t,n,used,mx,match,ms in sorted(rows,key=lambda x:(x[2],x[1])):
    flag='' if match else '  <-- NOMATCH'
    print('t=%d n=%4d used=%2d maxf=%4d match=%s multi=%s%s'%(t,n,used,mx,match,ms,flag))
