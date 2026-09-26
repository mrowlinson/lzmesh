import subprocess, sys
sys.path.insert(0,'tmp/f1')
from takedec_mb import decode_takes2
R='/Users/mrowlinson/Projects/LZMESH-cleanroom'
def enc(cli,data):
    p=subprocess.run(cli,input=data,capture_output=True,timeout=300)
    assert p.returncode==0; return p.stdout
OP=[R+'/tmp/portrepo/oracle_probe','enc','e01']; PP=[R+'/port/port_cli','enc','e01']
data=bytes(open('tmp/verify-u/merged-hold/vectors/s18-n128-alphabet-0xe01.bin','rb').read())
print('n o/p ntakes tdiv ndiv divs')
for n in range(64,129,2):
    d=data[:n]
    o=enc(OP,d); p=enc(PP,d)
    try: to=decode_takes2(o)['takes']; tp=decode_takes2(p)['takes']
    except Exception as e: print(n,'TAKEDFAIL',str(e)[:40]); continue
    td=sum(1 for a,b in zip(to,tp) if a[:3]!=b[:3])
    dv=[i for i in range(min(len(o),len(p))) if o[i]!=p[i]]
    flag='' if (o==p) else '  <-- DIV'
    print(f'{n} {len(o)}/{len(p)} {len(to)}/{len(tp)} tdiv={td} ndiv={len(dv)} {dv}{flag}')
