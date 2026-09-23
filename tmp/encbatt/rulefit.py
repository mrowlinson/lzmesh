import subprocess, random, collections
from hufx import extract
P='/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo'
PL=P+'/probe-r4/probe_lim'
PO=P+'/probe-r4/probe_obj'
def w23(u):
    if u<=3: return 4
    if u<=7: return 5
    if u<=15: return 6
    return 7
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
FN='/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/rulefit.bin'
s1=s2=tot=0
miss1=[]; miss2=[]
for t in list(range(60)):
    n,k,alpha=cfgs[t]
    r=random.Random(5000+t)
    w=[r.random()**2 for _ in range(k)]
    totw=sum(w); w=[x/totw for x in w]
    data=bytes(r.choices(alpha,weights=w,k=n))
    ol=oracle(data)
    if ol is None: continue
    pl=portq(data,FN)
    co=costs(data,FN)
    used=len(ol)
    umax=max(pl[10].values())
    feas=[q for q in range(2,11) if co[q] is not None]
    def obj(q): return co[q][0]+8*co[q][2]
    # R1: ladder w23-2..w23
    q0=w23(used)
    lad1=[q for q in (q0-2,q0-1,q0) if q in feas]
    # R2: ladder umax-2..umax
    lad2=[q for q in (umax-2,umax-1,umax) if q in feas]
    tot+=1
    if lad1:
        b1=min(lad1,key=lambda q:(obj(q),q))
        if pl[b1]==ol: s1+=1
        else: miss1.append((t,used,umax,q0,lad1,b1,[q for q in range(2,11) if pl[q]==ol]))
    if lad2:
        b2=min(lad2,key=lambda q:(obj(q),q))
        if pl[b2]==ol: s2+=1
        else: miss2.append((t,used,umax,lad2,b2,[q for q in range(2,11) if pl[q]==ol]))
print('tot=%d R1=%d R2=%d'%(tot,s1,s2))
print('R1 miss:',miss1)
print('R2 miss:',miss2)
