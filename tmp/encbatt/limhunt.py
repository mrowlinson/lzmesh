import subprocess, random
from hufx import extract
P='/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo'
PL=P+'/probe-r4/probe_lim'
def oracle_lens(data):
    r=subprocess.run([P+'/oracle_probe','enc','e00'],input=data,capture_output=True,timeout=120)
    b=r.stdout
    if not b or b[0]!=0x01: return None
    e=extract(b)
    if 'err' in e: return None
    return e
def port_lens_by_q(data,fn):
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
    # skewed freqs via random weights
    w=[r.random()**2 for _ in range(k)]
    tot=sum(w); w=[x/tot for x in w]
    data=bytes(r.choices(alpha,weights=w,k=n))
    e=oracle_lens(data)
    if e is None: continue
    ol={s:l for s,l in enumerate(e['lens']) if l}
    used,pl=port_lens_by_q(data,FN)
    match=[q for q in range(2,11) if pl[q]==ol]
    # also meta: oracle mlens vs port meta solve? (mfreq from oracle vals)
    omax=max(ol.values())
    rows.append((used,omax,match,sorted(ol.values())))
for used,omax,match,ms in sorted(rows):
    print('used=%2d omax=%d match_q=%s multi=%s'%(used,omax,match,ms))
