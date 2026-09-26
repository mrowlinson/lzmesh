import subprocess, sys, struct
sys.path.insert(0,'tmp/f1')
from takedec_mb import decode_takes2
R='/Users/mrowlinson/Projects/LZMESH-cleanroom'
def enc(cli,data):
    p=subprocess.run(cli,input=data,capture_output=True,timeout=300)
    assert p.returncode==0; return p.stdout
OP=[R+'/tmp/portrepo/oracle_probe','enc','e01']; PP=[R+'/port/port_cli','enc','e01']
data=bytearray(open('tmp/verify-u/merged-hold/vectors/s18-n128-alphabet-0xe01.bin','rb').read())
o0=enc(OP,bytes(data)); p0=enc(PP,bytes(data))
base=[i for i in range(len(o0)) if o0[i]!=p0[i]]
print('base divs:',base)
spans=[(2,3,1),(10,2,1),(17,2,1),(23,2,1),(33,2,1),(41,2,1),(46,6,18),(79,2,18),(88,6,12),(104,2,12),(115,3,12),(128,2,12)]
for k in range(6,12):
    ms,ml,d=spans[k]
    for cand in [ms-1,ms]:
        if cand>=len(data): continue
        m=bytearray(data); m[cand]^=0xFF
        try: o=enc(OP,bytes(m)); p=enc(PP,bytes(m))
        except: print(f't{k} off{cand}: ENCFAIL'); continue
        try: to=decode_takes2(o)['takes']; tp=decode_takes2(p)['takes']
        except Exception as e: print(f't{k} off{cand}: TAKEDFAIL {str(e)[:40]}'); continue
        td=sum(1 for a,b in zip(to,tp) if a[:3]!=b[:3])
        dv=[i for i in range(min(len(o),len(p))) if o[i]!=p[i]]
        print(f't{k} flip@{cand} (mstart{ms} len{ml} d{d}): o{len(o)}/p{len(p)} takes o{len(to)}/p{len(tp)} tdiv={td} ndiv={len(dv)} divs={dv[:10]}')
