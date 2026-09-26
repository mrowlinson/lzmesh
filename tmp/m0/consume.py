import subprocess, sys, struct, hashlib
sys.path.insert(0,'tmp/f1')
from takedec_mb import decode_takes2
R='/Users/mrowlinson/Projects/LZMESH-cleanroom'
def enc(cli,data):
    p=subprocess.run(cli,input=data,capture_output=True,timeout=300)
    assert p.returncode==0,(cli,p.stderr[:200]); return p.stdout
def dec(cli,data):
    p=subprocess.run(cli,input=data,capture_output=True,timeout=300)
    assert p.returncode==0,(cli,p.stderr[:200]); return p.stdout
OP=[R+'/tmp/portrepo/oracle_probe','enc','e01']; PP=[R+'/port/port_cli','enc','e01']
DP=[R+'/port/port_cli','dec','e01']; DOP=[R+'/tmp/portrepo/oracle_probe','dec','e01']
data=open('tmp/verify-u/merged-hold/vectors/s18-n128-alphabet-0xe01.bin','rb').read()
o=enc(OP,data); p=enc(PP,data)
print('BED-C1-repro: n=%d o%d/%s p%d/%s IDENT=%s'%(len(data),len(o),hashlib.sha256(o).hexdigest()[:16],len(p),hashlib.sha256(p).hexdigest()[:16],o==p))
do=decode_takes2(o); dp=decode_takes2(p)
print('modes:',do['modes'],'counts:',do['counts'])
to=do['takes']; tp=dp['takes']
print('takes o%d p%d div=%d'%(len(to),len(tp),sum(1 for a,b in zip(to,tp) if a[:3]!=b[:3])))
for i,t in enumerate(to): print('  t%d run%d len%d d%d new%d slot%d'%(i,t[0],t[1],t[2],t[3],t[4]))
divs=[i for i in range(len(o)) if o[i]!=p[i]]
print('divs:',[(d,'o%02x/p%02x'%(o[d],p[d]),'xor%02x'%(o[d]^p[d])) for d in divs])
ds,bo,fo=struct.unpack_from('<IHH',o,1)
print('hdr: ds%d bo%d fo%d'%(ds,bo,fo))
# port-decode oracle bytes
try:
    dpo=dec(DP,o); print('port-dec(oracle)==input:',dpo==data)
except Exception as e: print('port-dec(oracle) FAIL:',str(e)[:80])
try:
    dpp=dec(DP,p); print('port-dec(port)==input:',dpp==data)
except Exception as e: print('port-dec(port) FAIL:',str(e)[:80])
# take spans (cpos model: cpos starts 1)
cpos=1; spans=[]
for t in to:
    run,mlen=t[0],t[1]; mstart=cpos+run; spans.append((mstart,mlen,t[2])); cpos=mstart+mlen
print('spans:',spans)
