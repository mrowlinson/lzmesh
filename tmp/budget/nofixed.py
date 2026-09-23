#!/usr/bin/env python3
"""nofixed.py — encoded length vs input length smoothness."""
import subprocess, os, sys
DIR="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/budget"
WALK=os.path.join(DIR,"walk")
GEN=os.path.join(DIR,"gen.py")
def gen(seed,alpha,size,path):
    subprocess.run([sys.executable,GEN,'--seed',str(seed),'--alpha',str(alpha),'--size',str(size),'--out',path],check=True,capture_output=True)
def enc_len(path):
    p=subprocess.run([WALK,path],capture_output=True,text=True)
    for line in p.stdout.splitlines():
        if line.startswith('# in_len='):
            import re
            m=re.search(r'in_len=(\d+) enc_len=(\d+)',line)
            return int(m.group(1)),int(m.group(2))
    return None,None

def sweep(center,span,step,alpha=8,seed=12345):
    print(f"=== center={center} span={span} step={step} alpha={alpha} ===")
    sizes=list(range(center-span,center+span+1,step))
    prev_in=None; prev_enc=None
    max_jump=0; max_jump_at=None
    rows=[]
    for sz in sizes:
        fn=os.path.join(DIR,f"nf_{alpha}_{sz}.bin")
        gen(seed,alpha,sz,fn)
        inn,enc=enc_len(fn)
        if prev_enc is not None:
            d_in=inn-prev_in; d_enc=enc-prev_enc
            # expected slope ~ enc/in ratio; jump = deviation?
            rows.append((sz,d_in,d_enc))
            # step detection: if d_enc >> avg slope * d_in + tolerance, flag
            # compute local slope as d_enc/d_in
            slope=d_enc/d_in if d_in else 0
            if abs(d_enc)>max_jump:
                max_jump=abs(d_enc); max_jump_at=sz
            print(f" sz={sz} enc={enc} d_in={d_in} d_enc={d_enc} slope={slope:.3f}")
        else:
            print(f" sz={sz} enc={enc} (first)")
        prev_in,prev_enc=inn,enc
    # check for steps: fixed 64K blocks would cause jump of ~block overhead at boundary?
    # Actually fixed blocks would cause encoded length step of ~? At 64K boundary, new block adds header/footer overhead (~19 bytes?) + maybe table cost (~100s?). So look for d_enc outliers.
    import statistics
    dencs=[r[2] for r in rows]
    if dencs:
        med=statistics.median(dencs)
        stdev=statistics.pstdev(dencs) if len(dencs)>1 else 0
        print(f" median d_enc={med} stdev={stdev:.1f} max_jump={max_jump} at {max_jump_at}")
        for sz,d_in,d_enc in rows:
            if abs(d_enc-med)>5*stdev and stdev>0:
                print(f"  OUTLIER sz={sz} d_enc={d_enc} vs median {med}")
            # also check slope vs global
        # global slope
        total_in=sizes[-1]-sizes[0]
        # need first and last enc
        _,e0=enc_len(os.path.join(DIR,f"nf_{alpha}_{sizes[0]}.bin"))
        _,e1=enc_len(os.path.join(DIR,f"nf_{alpha}_{sizes[-1]}.bin"))
        print(f" global slope={(e1-e0)/total_in:.4f} total_denc={e1-e0} total_din={total_in}")

if __name__=='__main__':
    for c in [65536,131072,262144,1048576]:
        sweep(c,5000,1000,alpha=8,seed=12345)
    # also alpha4 and alpha128 at 64K and 1M
    sweep(65536,5000,1000,alpha=4,seed=12345)
    sweep(1048576,10000,2000,alpha=4,seed=12345)
    sweep(65536,5000,1000,alpha=128,seed=12345)
