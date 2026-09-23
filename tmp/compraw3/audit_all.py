"""audit_all — walk all .lz + re-encode match check (temp out, no overwrite)."""
import sys, os, glob, subprocess, hashlib
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw3")
from c3lib import walk, ROOT, ENC
logs = os.path.join(ROOT, "logs")
bins = sorted(glob.glob(os.path.join(logs, "*.bin")))
n=0; walkfail=0; multiblk=0; matchfail=0; enczero=0; raw=0; comp=0
tmp = os.path.join(logs, "_audit_tmp.lz")
for b in bins:
    base = os.path.splitext(os.path.basename(b))[0]
    lz = os.path.join(logs, base + ".lz")
    if not os.path.exists(lz):
        print(f"MISSING_LZ {base}")
        continue
    with open(lz,"rb") as f:
        enc=f.read()
    if len(enc)==0:
        enczero+=1
    w=walk(enc)
    if not w["ok"]:
        walkfail+=1
        print(f"WALKFAIL {base} {w}")
    if len(w["blocks"])!=1:
        multiblk+=1
        print(f"MULTI {base} n={len(w['blocks'])}")
    else:
        if w["blocks"][0]["tag"]==0x00: raw+=1
        else: comp+=1
    # match check via re-encode to tmp (algo? infer from tag? default e05, but some tags e01/e09)
    # infer algo from tag suffix or log? simplest: try e05,e01,e09, pick one whose enc==saved lz, check match
    with open(b,"rb") as f:
        indata=f.read()
    matched=False
    for algo in ["e05","e01","e09","e00"]:
        p=subprocess.run([ENC,algo,b,tmp],capture_output=True,text=True)
        if p.returncode!=0: continue
        # parse enc= match=
        kv={}
        for tok in p.stdout.strip().split():
            if "=" in tok:
                k,v=tok.split("=",1); kv[k]=v
        with open(tmp,"rb") as f:
            reenc=f.read()
        if reenc==enc:
            matched=True
            if kv.get("match")!="1":
                matchfail+=1
                print(f"MATCHFAIL {base} algo={algo} {p.stdout.strip()}")
            break
    if not matched:
        # algo not in 4? or nondeterministic? report
        print(f"NOMATCH_ALGO {base} (re-enc mismatch all 4 algos)")
    n+=1
print(f"AUDIT n={n} raw={raw} comp={comp} walkfail={walkfail} multi={multiblk} matchfail={matchfail} enczero={enczero}")
print("DONE_AUDIT")
