import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from q5lib import *
import random
def alpha(n, a, seed):
    rnd = random.Random(seed); return bytes(rnd.randrange(a) for _ in range(n))
rows=[]
for kind in ('rand','alpha16'):
    for N in (18000,25000,32000,40000,50000,60000):
        for trial in range(2):
            seed=0xA000+N+trial*0x1000+(0 if kind=='rand' else 0x77)
            if kind=='rand': data=bytearray(xorshift64star(seed,N))
            else: data=bytearray(alpha(N,16,seed))
            P=N-4000; K=70; DD=64
            Q=xorshift64star(0x1CE,70)
            for q in (P-DD,P):
                ga=xorshift64star(seed^(0x6A000+q),64); gb=xorshift64star(seed^(0x6B000+q),64)
                data[q-64:q]=ga; data[q+K:q+K+64]=gb
            for q in (P-DD,P): data[q:q+K]=Q
            data=bytes(data)
            name='mb-%s-%d-%d'%(kind,N,trial)
            kv,enc=run_enc(name,data)
            blks=walk_blocks(enc); nbc=len([b for b in blks if b['tag']!=0xFF])
            ro=0;bi=None;brel=None
            for idx,b in enumerate(blks):
                if b['tag']==0xFF: break
                if ro<=P<ro+b['raw']: bi=idx;brel=P-ro;break
                ro+=b['raw']
            take='?';det=''
            if nbc==1 and blks[0]['tag']==0: take='RAWFB'
            else:
                try:
                    sol,rec,tot=solve_stream(enc); opos=0
                    for blk in sol:
                        if blk.get('raw') or blk['sol'].get('huffman'):
                            if blk.get('raw'): opos+=blk['blk']['raw']
                            else: det='HUFF';break
                            continue
                        for e in blk['sol']['events']:
                            opos=e['out']
                            if opos-e['mlen']<=P<opos and e['mlen']>=4: take=True;det='S(d%d,L%d)'%(e['d'],e['mlen']);break
                        if take is True: break
                    if take=='?': take=False;det='LIT'
                except Exception as ex: take='SOLVFAIL';det=str(ex)[:40]
            rows.append((kind,N,trial,P,kv['enc'],nbc,bi,brel,take,det))
            print('%s N=%d t=%d P=%d enc=%s nb=%d bi=%s brel=%s take=%s %s'%(kind,N,trial,P,kv['enc'],nbc,bi,brel,take,det),flush=True)
open('logs/q5-multiblock.log','w').write('\n'.join('%s N=%d t=%d P=%d enc=%s nb=%d bi=%s brel=%s take=%s %s'%r for r in rows)+'\n')
