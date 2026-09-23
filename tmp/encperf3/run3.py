#!/usr/bin/env python3
"""run3.py — own batch driver (encode both, walk, diff, replay, log).
usage: run3.py <matrix_name> <input1> [input2 ...]
writes matrices/<name>.csv + logs/<name>.log, out/*.e05/e09.bin
trials=7 default.
"""
import sys, os, subprocess, hashlib, csv, time

EP="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encperf3"
sys.path.insert(0, EP)
from hdec3 import replay_stream

def sha(b): return hashlib.sha256(b).hexdigest()[:16]

def run_ep(sel, inp, outp, trials=7):
    r=subprocess.run([f"{EP}/ep3", sel, inp, outp, str(trials)],
        capture_output=True, text=True, timeout=120)
    # parse "sel=... in=... out=... rt=... trials=.. min=.. med=.. mean=.. max=.."
    d={}
    for tok in r.stdout.strip().split():
        if '=' in tok:
            k,v=tok.split('=',1); d[k]=v
    d['raw']=r.stdout.strip()
    return d

def walk_one(path):
    r=subprocess.run(["python3", f"{EP}/walk3.py", path],
        capture_output=True, text=True, timeout=60)
    return r.stdout.strip().replace("\n"," | ")

def diff_one(a,b):
    r=subprocess.run(["python3", f"{EP}/diff_tok3.py", a, b],
        capture_output=True, text=True, timeout=120)
    return r.stdout.strip().replace("\n"," | ")

def main():
    name=sys.argv[1]; inputs=sys.argv[2:]
    csvp=f"{EP}/matrices/{name}.csv"; logp=f"{EP}/logs/{name}.log"
    os.makedirs(f"{EP}/matrices",exist_ok=True); os.makedirs(f"{EP}/logs",exist_ok=True)
    rows=[]
    with open(logp,'w') as lf:
        lf.write(f"# {name} {time.asctime()} trials=7\n")
        for inp in inputs:
            base=os.path.basename(inp).replace(".bin","")
            o5=f"{EP}/out/{base}.e05.bin"; o9=f"{EP}/out/{base}.e09.bin"
            try:
                e5=run_ep("e05",inp,o5); e9=run_ep("e09",inp,o9)
                b5=open(o5,'rb').read() if os.path.exists(o5) else b''
                b9=open(o9,'rb').read() if os.path.exists(o9) else b''
                s5=sha(b5); s9=sha(b9)
                verdict="IDENT" if b5==b9 else "DIFFER"
                delta=len(b9)-len(b5)
                trat=f"{int(e9.get('min',1))/max(1,int(e5.get('min',1))):.3f}" if e5.get('min') and e9.get('min') else "?"
                w5=walk_one(o5); w9=walk_one(o9)
                df=diff_one(o5,o9)
                # replay
                try:
                    orig=open(inp,'rb').read()
                    r5,_i,_l=replay_stream(b5); ok5=(r5==orig)
                    r9,_i2,_l2=replay_stream(b9); ok9=(r9==orig)
                    rp=f"{ok5}/{ok9}"
                except Exception as e:
                    rp=f"FAIL:{e}"
                lf.write(f"== {base} ==\nE05 {e5.get('raw','?')} sha={s5}\nE09 {e9.get('raw','?')} sha={s9}\nverdict={verdict} delta={delta} trat={trat} replay={rp}\nW5: {w5}\nW9: {w9}\nDIFF: {df}\n\n")
                lf.flush()
                inb=os.path.getsize(inp)
                rows.append([base,inb,e5.get('out','?'),s5,e5.get('min','?'),e9.get('out','?'),s9,e9.get('min','?'),verdict,delta,trat,rp])
                print(f"{base}: {verdict} d={delta} {e5.get('out')}v{e9.get('out')} replay={rp}",flush=True)
            except Exception as e:
                print(f"{base}: ERROR {e}",flush=True)
                lf.write(f"== {base} == ERROR {e}\n")
    with open(csvp,'w',newline='') as f:
        w=csv.writer(f)
        w.writerow(["name","inb","e05_out","e05_sha","e05_min","e09_out","e09_sha","e09_min","verdict","delta","trat","replay"])
        w.writerows(rows)
    print(f"wrote {csvp} + {logp}")

if __name__=="__main__":
    main()
