#!/usr/bin/env python3
"""sweep.py — run walk over many sizes/alphas, collect CSV."""
import subprocess, os, re, sys
DIR="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/budget"
WALK=os.path.join(DIR,"walk")
GEN=os.path.join(DIR,"gen.py")
def gen(seed,alpha,size,path,mode='bytes'):
    subprocess.run([sys.executable,GEN,'--seed',str(seed),'--alpha',str(alpha),'--size',str(size),'--out',path,'--mode',mode],check=True,capture_output=True)
def walk(path):
    p=subprocess.run([WALK,path],capture_output=True,text=True)
    return p.stdout
def parse(out):
    blocks=[]
    meta={}
    for line in out.splitlines():
        if line.startswith('# in_len='):
            m=re.search(r'in_len=(\d+) enc_len=(\d+)',line); meta['in']=int(m.group(1)); meta['enc']=int(m.group(2))
        elif re.match(r'\d+,0x',line):
            parts=line.split(',')
            idx=int(parts[0]); tag=parts[1]; off=int(parts[2]); ds=parts[3]
            ds=int(ds); bo=parts[4]; fo=parts[5]; el=int(parts[6])
            blocks.append((idx,tag,off,ds,bo,fo,el))
        elif 'sum_decoded=' in line:
            m=re.search(r'nblocks=(\d+) sum_decoded=(\d+) in_len=(\d+) match=(\d) walk_ok=(\d)',line)
            if m: meta.update(nblocks=int(m.group(1)),sumd=int(m.group(2)),match=int(m.group(4)),walkok=int(m.group(5)))
        elif 'decode_ret=' in line:
            m=re.search(r'decode_ret=(\d+) expect=(\d+) roundtrip=(\d)',line)
            if m: meta.update(dec=int(m.group(1)),rt=int(m.group(3)))
        elif 'terminator_at=' in line:
            meta['term']=line.strip()
    return blocks,meta

if __name__=='__main__':
    import argparse
    ap=argparse.ArgumentParser()
    ap.add_argument('--seed',type=int,default=12345)
    ap.add_argument('--alphas',type=str,default='4')
    ap.add_argument('--sizes',type=str,default='100000,200000,500000,1000000')
    ap.add_argument('--mode',type=str,default='bytes')
    ap.add_argument('--out',type=str,default='sweep.csv')
    a=ap.parse_args()
    alphas=[int(x) for x in a.alphas.split(',')]
    sizes=[int(x) for x in a.sizes.split(',')]
    rows=[]
    for al in alphas:
        for sz in sizes:
            fn=os.path.join(DIR,f"sweep_s{a.seed}_a{al}_{sz}.bin")
            gen(a.seed,al,sz,fn,mode=a.mode)
            out=walk(fn)
            blocks,meta=parse(out)
            print(f"alpha={al} size={sz} enc={meta.get('enc')} nblocks={meta.get('nblocks')} walkok={meta.get('walkok')} rt={meta.get('rt')}")
            for (idx,tag,off,ds,bo,fo,el) in blocks:
                print(f"  blk{idx} {tag} off={off} ds={ds} bo={bo} fo={fo} el={el}")
                rows.append((al,sz,meta.get('enc'),idx,tag,off,ds,bo,fo,el))
            # verify
            if meta.get('walkok')!=1 or meta.get('rt')!=1:
                print("  !! WALK OR ROUNDTRIP FAIL"); print(out)
    import csv
    with open(os.path.join(DIR,a.out),'w',newline='') as f:
        w=csv.writer(f); w.writerow(['alpha','total','enc_len','idx','tag','off','ds','bo','fo','el'])
        w.writerows(rows)
    print("wrote",a.out)
