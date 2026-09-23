import subprocess,struct,random,sys
P='/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo'
PR=P+'/probe-r4/probe_u36'
def bitc_of(data,fn):
    open(fn,'wb').write(data)
    r=subprocess.run([PR,fn],capture_output=True,text=True,timeout=60)
    bitc=None
    for line in r.stdout.splitlines():
        if 'lane0 bits=' in line:
            bitc=[int(x.split('=')[1]) for x in line.split() if '=' in x]
    return bitc
def oenc(data):
    r=subprocess.run([P+'/oracle_probe','enc','e00'],input=data,capture_output=True,timeout=120)
    return r.stdout
def parse_lanes(blob):
    if not blob or blob[0]!=0x01: return None
    ds,bo,fo=struct.unpack_from('<IHH',blob,1)
    if len(blob)!=fo+11: return None
    modes,tc,lc,litc,dc=struct.unpack_from('<HHHHH',blob,fo)
    if not(modes==0x4a or (modes&0x3f)==0x0a): pass
    ib=blob[fo-1]>>3
    isz=(7*ib+5+7)//8
    idx=blob[fo-isz:fo]
    bits=''.join(format(b,'08b')[::-1] for b in idx)
    lanes=[int(bits[f*ib:(f+1)*ib][::-1] or '0',2) for f in range(7)]
    pay=sum(lanes)
    tot=fo-bo-isz
    lanes.append(tot-pay)
    return ds,bo,fo,modes,tc,lc,litc,dc,isz,lanes
BT={(7,6):32,(7,7):96,(9,4):8,(9,5):8,(9,6):8,(9,7):72,(10,4):8,(10,5):8,(10,6):40,(10,7):40}
random.seed(5)
rows=[]
for t in range(220):
    n=random.choice([43,44,45,50,60,80,100,150,200,300,500,800])
    k=random.choice([2,2,2,3,4])
    alpha=random.sample(range(256),k)
    r=random.Random(1000+t)
    data=bytes(r.choice(alpha) for _ in range(n))
    bitc=bitc_of(data,'/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/btab_hunt.bin')
    if bitc is None: continue
    ob=oenc(data)
    pl=parse_lanes(ob)
    if pl is None: continue
    ds,bo,fo,modes,tc,lc,litc,dc,isz,lanes=pl
    if tc>2 or dc!=0: continue
    # verify lane sizes match port bitc
    ok=True
    for i in range(8):
        if (bitc[i]+7)//8!=lanes[i]: ok=False
    if not ok: continue
    off=bo
    for i in range(8):
        L=lanes[i]; C=bitc[i]; m=C&7; kk=(8-m)&7
        last=ob[off+L-1]; pobs=last>>m if m else 0
        exp=BT.get((L,kk),0)
        rows.append((L,kk,last,m,pobs,exp))
        off+=L
from collections import Counter
print('lanes:',len(rows))
agree=sum(1 for r in rows if r[4]==r[5])
print('P_obs==BTAB(L,k):',agree,'/',len(rows))
listed=[r for r in rows if r[5]!=0]
print('listed lanes:',len(listed))
c=Counter((r[0],r[1],r[4],r[5]) for r in listed)
for k in sorted(c): print('L=%d k=%d P_obs=%d BTAB=%d n=%d' % (k+(c[k],)))
un=[r for r in rows if r[5]==0 and r[4]!=0]
print('unlisted-nonzero:',len(un))
c2=Counter((r[0],r[1],r[4]) for r in un)
for k in sorted(c2)[:15]: print('UNL L=%d k=%d P_obs=%d n=%d' % (k+(c2[k],)))
