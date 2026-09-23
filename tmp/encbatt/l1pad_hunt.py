import subprocess,struct,random
P='/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo'
PR=P+'/probe-r4/probe_u36'
def probe(data,fn):
    open(fn,'wb').write(data)
    r=subprocess.run([PR,fn],capture_output=True,text=True,timeout=60)
    return r.stdout
def oenc(sel,data):
    r=subprocess.run([P+'/oracle_probe','enc',sel],input=data,capture_output=True,timeout=120)
    return r.stdout
def parse_lanes(blob):
    if not blob or blob[0]!=0x01: return None
    ds,bo,fo=struct.unpack_from('<IHH',blob,1)
    if len(blob)!=fo+11: return None
    modes,tc,lc,litc,dc=struct.unpack_from('<HHHHH',blob,fo)
    ib=blob[fo-1]>>3
    isz=(7*ib+5+7)//8
    idx=blob[fo-isz:fo]
    bits=''.join(format(b,'08b')[::-1] for b in idx)
    lanes=[int(bits[f*ib:(f+1)*ib][::-1] or '0',2) for f in range(7)]
    lanes.append(fo-bo-isz-sum(lanes))
    return ds,bo,fo,modes,tc,lc,litc,dc,isz,lanes
BT={(7,6):32,(7,7):96,(9,4):8,(9,5):8,(9,6):8,(9,7):72,(10,4):8,(10,5):8,(10,6):40,(10,7):40}
FN='/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/l1pad.bin'
def gen(k,n,seed):
    r=random.Random(seed); alpha=list(range(k))
    # greedy distinct-triple + no-3-in-row
    seq=[0,1]
    seen=set()
    for _ in range(n-2):
        opts=alpha[:]; r.shuffle(opts)
        done=False
        for v in opts:
            if seq[-1]==seq[-2]==v: continue
            t=(seq[-1],seq[-2],v)
            if t in seen: continue
            seen.add(t); seq.append(v); done=True; break
        if not done: return None
    # map to bytes
    mp=random.Random(seed+1).sample(range(256),k)
    return bytes(mp[v] for v in seq)
found=0
for k,n,seed in [(10,250,s) for s in range(40)]:
    data=gen(k,n,seed)
    if data is None: continue
    out=probe(data,FN)
    bitc=None; used=None
    for line in out.splitlines():
        if 'lane0 bits=' in line: bitc=[int(x.split('=')[1]) for x in line.split() if '=' in x]
        if 'lengths ok' in line: used=int(line.split('used=')[1].split()[0])
    if bitc is None: continue
    listed=[(i,(bitc[i]+7)//8,(8-(bitc[i]&7))&7) for i in range(8) if ((bitc[i]+7)//8,(8-(bitc[i]&7))&7) in BT]
    if not listed: continue
    ob=oenc('e01',data)
    pl=parse_lanes(ob)
    if pl is None:
        print('seed',seed,'listed',listed,'used',used,'oracle-multi/RAW tag=',ob[:1].hex()); continue
    ds,bo,fo,modes,tc,lc,litc,dc,isz,lanes=pl
    if tc>2 or dc!=0 or litc!=ds:
        print('seed',seed,'oracle shape tc=%d dc=%d litc=%d ds=%d (not litonly)'%(tc,dc,litc,ds)); continue
    if any((lanes[i])!=(bitc[i]+7)//8 for i in range(8)):
        print('seed',seed,'lane-size skew (lengths differ?)'); continue
    off=bo
    res=[]
    for i in range(8):
        L=lanes[i]; C=bitc[i]; m=C&7; kk=(8-m)&7
        last=ob[off+L-1]; pobs=last>>m if m else 0
        exp=BT.get((L,kk),0)
        res.append('l%d:L%dk%d:P%d(exp%d)'%(i,L,kk,pobs,exp)); off+=L
    print('seed',seed,'used',used,'E01',res); found+=1
    if found>=6: break
print('done')
