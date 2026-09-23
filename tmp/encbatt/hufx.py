import subprocess,struct
P='/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo'
def rev(code,ln):
    r=0
    for _ in range(ln): r=(r<<1)|(code&1); code>>=1
    return r
def canon(lens,maxlen):
    code=0; prev=0; codes={}
    for ln in range(1,maxlen+1):
        for s,l in enumerate(lens):
            if l!=ln: continue
            code<<=(ln-prev); prev=ln
            codes[s]=rev(code,ln); code+=1
    return codes
def lanes_of(blob):
    ds,bo,fo=struct.unpack_from('<IHH',blob,1)
    modes,tc,lc,litc,dc=struct.unpack_from('<HHHHH',blob,fo)
    ib=blob[fo-1]>>3; isz=(7*ib+5+7)//8
    idx=blob[fo-isz:fo]
    bits=''.join(format(b,'08b')[::-1] for b in idx)
    L=[int(bits[f*ib:(f+1)*ib][::-1] or '0',2) for f in range(7)]
    L.append(fo-bo-isz-sum(L))
    out=[]; off=bo
    for x in L: out.append(blob[off:off+x]); off+=x
    return dict(ds=ds,bo=bo,fo=fo,modes=modes,tc=tc,lc=lc,litc=litc,dc=dc,lanes=out)
def bitstr(bs): return ''.join(format(b,'08b')[::-1] for b in bs)
def extract(blob):
    d=lanes_of(blob); lb=d['lanes']
    b0=bitstr(lb[0])
    mlens=[int(b0[i*3:i*3+3][::-1],2) for i in range(11)]
    bm=int(b0[33:65][::-1],2)
    mcodes=canon(mlens,5)
    # decode lens: group g set -> 8 vals from lanes i%8
    pos=[0]*8
    # skip meta+bitmap in lane0
    pos[0]=65
    lens=[0]*256
    # deal order: vals dealt i%8; within lane sequential. decode val i from lane i%8
    # need per-lane bit cursors; lane0 starts at 65
    lbits=[bitstr(x) for x in lb]
    # build decode map: (len,leval)->sym
    dec={}
    for s,c in mcodes.items(): dec[(mlens[s],c)]=s
    groups=[g for g in range(32) if bm>>g &1]
    used=len(groups)*8
    vals=[]
    # vals dealt round-robin: val i in lane i%8, sequential within lane.
    # decode in deal order per lane: lane k holds vals k,k+8,...
    per=[[] for _ in range(8)]
    for i in range(used): per[i&7].append(i)
    for k in range(8):
        p=pos[k]
        for i in per[k]:
            acc=0; found=None
            for ln in range(1,6):
                if p>=len(lbits[k]): break
                if lbits[k][p]=='1': acc|=(1<<(ln-1))
                p+=1
                if (ln,acc) in dec: found=dec[(ln,acc)]; break
            if found is None: return {'err':'valdecode','mlens':mlens,'bm':bm}
            vals.append((i,found))
        pos[k]=p
    vals.sort()
    v=[x[1] for x in vals]
    for gi,g in enumerate(groups):
        for j in range(8): lens[g*8+j]=v[gi*8+j]
    return {'mlens':mlens,'bm':bm,'used':used,'lens':lens,'pos':pos}
if __name__=='__main__':
    import sys
    blob=open(sys.argv[1],'rb').read()
    e=extract(blob)
    if 'err' in e: print('ERR',e); sys.exit(1)
    print('mlens:',e['mlens'],'bm=%08x used=%d'%(e['bm'],e['used']))
    nz=[(s,l) for s,l in enumerate(e['lens']) if l]
    print('n-nz:',len(nz))
    for s,l in sorted(nz,key=lambda x:(x[1],x[0]))[:40]: print(' sym=%3d len=%d'%(s,l))
