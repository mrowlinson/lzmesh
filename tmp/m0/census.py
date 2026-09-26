import subprocess, sys, struct, hashlib
sys.path.insert(0,'tmp/f1')
from takedec_mb import decode_takes2
R='/Users/mrowlinson/Projects/LZMESH-cleanroom'
def enc(cli,data):
    p=subprocess.run(cli,input=data,capture_output=True,timeout=300)
    assert p.returncode==0,(cli,p.stderr[:200])
    return p.stdout
def split(b):
    off=0; out=[]
    while off<len(b):
        t=b[off]
        if t==0xFF: out.append(b[off:off+1]); off+=1; break
        if t==0x00:
            ds=struct.unpack_from('<I',b,off+1)[0]; out.append(b[off:off+5+ds]); off+=5+ds; continue
        ds,bo,fo=struct.unpack_from('<IHH',b,off+1); out.append(b[off:off+fo+11]); off+=fo+11
    return out
def alltakes(b):
    t=[]
    for blk in split(b):
        if blk[0]==0x01:
            try: t+=decode_takes2(blk)['takes']
            except Exception as e: t.append(('DECFAIL',str(e)[:60]))
        elif blk[0]==0x00: t.append(('STORE',len(blk)-5))
    return t
def run(key,sel,vdir):
    data=open(f'{vdir}/{key}-0x{sel}.bin','rb').read()
    o=enc([R+'/tmp/portrepo/oracle_probe','enc',sel],data)
    p=enc([R+'/port/port_cli','enc',sel],data)
    to=alltakes(o); tp=alltakes(p)
    n=min(len(to),len(tp))
    divs=[i for i in range(n) if (to[i][:3] if isinstance(to[i],tuple) else to[i])!=(tp[i][:3] if isinstance(tp[i],tuple) else tp[i])]
    f=next((i for i in range(min(len(o),len(p))) if o[i]!=p[i]),min(len(o),len(p)))
    nd=sum(1 for i in range(min(len(o),len(p))) if o[i]!=p[i])+abs(len(o)-len(p))
    print(f'{key} {sel} n={len(data)} o{len(o)}/{hashlib.sha256(o).hexdigest()[:16]} p{len(p)}/{hashlib.sha256(p).hexdigest()[:16]} IDENT={o==p}')
    print(f'  takes o{len(to)}/p{len(tp)} ndivtakes={len(divs)} first={divs[:6]} fdiv={f} ndivbytes={nd}')
    for i in divs[:4]: print(f'   t{i} o={to[i][:4] if isinstance(to[i],tuple) else to[i]} p={tp[i][:4] if isinstance(tp[i],tuple) else tp[i]}')
    if o!=p: print(f'   ctx o={o[max(0,f-4):f+8].hex()} p={p[max(0,f-4):f+8].hex()}')
if __name__=='__main__':
    v=sys.argv[1] if len(sys.argv)>1 else R+'/tmp/verify-u/merged-full/vectors'
    for key,sel in [('s07-n4095-alphabet','e01'),('s11-n4097-alphabet','e01')]:
        run(key,sel,v)
