import subprocess, random, collections, math
from hufx import extract
P='/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo'
PL=P+'/probe-r4/probe_lim'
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
random.seed(99)
cfgs=[]
for t in range(60):
    n=random.choice([60,100,150,250,400,700,1200])
    k=random.choice([3,4,5,6,8,10,14,20])
    alpha=random.sample(range(256),k)
    cfgs.append((n,k,alpha))
FN='/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/limfeat.bin'
print('t n used umax lim | H nsmall1 nsmall2 maxf topfrac | freqdesc')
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
    if len(match)!=1: continue
    fq=collections.Counter(data)
    fs=sorted(fq.values(),reverse=True)
    H=-sum((f/n)*math.log2(f/n) for f in fs)
    umax=max(pl[10].values())
    print('t=%d n=%d used=%d umax=%d lim=%d | H=%.2f n1=%d n12=%d maxf=%d tf=%.2f | %s'%(t,n,len(fs),umax,match[0],H,sum(1 for f in fs if f==1),sum(1 for f in fs if f<=2),fs[0],fs[0]/n,fs))
