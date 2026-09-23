import subprocess, random, collections
from hufx import extract
P='/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo'
PL=P+'/probe-r4/probe_lim'
PO=P+'/probe-r4/probe_obj'
def oracle(data):
    r=subprocess.run([P+'/oracle_probe','enc','e00'],input=data,capture_output=True,timeout=120)
    b=r.stdout
    if not b or b[0]!=0x01: return None
    e=extract(b)
    if 'err' in e: return None
    return {s:l for s,l in enumerate(e['lens']) if l}
def portq(data,fn):
    open(fn,'wb').write(data)
    r=subprocess.run([PL,fn],capture_output=True,text=True,timeout=120)
    out={}
    for line in r.stdout.splitlines():
        if line.startswith('q'):
            q=int(line[1:line.index(':')]); body=line.split('r=')[1]
            if body.startswith('0'): out[q]=None
            else:
                d={}
                for tok in body.split()[1:]:
                    s,l=tok.split(':'); d[int(s)]=int(l)
                out[q]=d
    return out
def costs(data,fn):
    open(fn,'wb').write(data)
    r=subprocess.run([PO,fn],capture_output=True,text=True,timeout=120)
    out={}
    for line in r.stdout.splitlines():
        if line.startswith('M q'):
            p=line.split(); q=int(p[1][1:])
            if 'FAIL' in line: out[q]=None
            else:
                kv=dict(x.split('=') for x in p[2:])
                out[q]=(int(kv['data']),int(kv['maxlen']),int(kv['distinct']))
    return out
random.seed(99)
cfgs=[]
for t in range(60):
    n=random.choice([60,100,150,250,400,700,1200])
    k=random.choice([3,4,5,6,8,10,14,20])
    alpha=random.sample(range(256),k)
    cfgs.append((n,k,alpha))
FN='/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/objfit.bin'
Ks=range(1,17)
score={K:[0,0] for K in Ks}  # K -> [hit, tot] on binding cases
nb=0
for t in range(60):
    n,k,alpha=cfgs[t]
    r=random.Random(5000+t)
    w=[r.random()**2 for _ in range(k)]
    tot=sum(w); w=[x/tot for x in w]
    data=bytes(r.choices(alpha,weights=w,k=n))
    ol=oracle(data)
    if ol is None: continue
    pl=portq(data,FN)
    match=[q for q in range(2,11) if pl[q]==ol]
    if len(match)!=1: continue  # binding only
    qs=match[0]
    co=costs(data,FN)
    nb+=1
    for K in Ks:
        best=min((q for q in range(2,11) if co[q] is not None),
                 key=lambda q:(co[q][0]+K*co[q][2], q))
        score[K][1]+=1
        if best==qs: score[K][0]+=1
print('binding cases:',nb)
for K in Ks: print('K=%2d: %d/%d'%(K,score[K][0],score[K][1]))
