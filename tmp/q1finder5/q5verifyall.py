import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from q5lib import *
n=0; bad=[]
for op in sorted(glob.glob('out/*.lz')):
    name = op[4:-3]
    ip = 'inputs/%s.bin'%name
    if not os.path.exists(ip): continue
    data=open(ip,'rb').read(); enc=open(op,'rb').read()
    try:
        ok,info,got,want = verify_stream(enc,data)
    except Exception as e:
        bad.append((name,'EXC '+str(e)[:70])); continue
    n+=1
    if not ok: bad.append((name,'MISMATCH %s'%info))
print('verified %d files, bad %d'%(n,len(bad)))
for b in bad[:20]: print(b)
