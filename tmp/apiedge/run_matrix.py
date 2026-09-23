#!/usr/bin/env python3
"""run_matrix.py — fork-per-case driver for apiedge_one. Each case = fresh process + timeout."""
import subprocess, os, sys, time, csv, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
BIN = os.path.join(HERE, "apiedge_one")
OUTDIR = os.path.join(HERE, "out")
os.makedirs(OUTDIR, exist_ok=True)

TIMEOUT = 10

def run_case(name, args, outfile_expect=None):
    cmd = [BIN] + args
    t0=time.time()
    try:
        p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=TIMEOUT)
        dt=time.time()-t0
        rc=p.returncode
        crashed = rc != 0 and rc not in (0,)  # non-zero may be crash or clean error; distinguish signal
        # signal detection: returncode <0 => signal; on macOS shell 139 etc not seen here (direct exec gives -11)
        sig = -rc if rc<0 else 0
        issig = rc<0
        out = p.stdout.decode(errors="replace")
        err = p.stderr.decode(errors="replace")[:2000]
        # parse RET
        ret=None
        for line in out.splitlines():
            if line.startswith("RET="):
                try: ret=int(line.split("=",1)[1])
                except: pass
        return {"name":name,"cmd":" ".join(cmd),"rc":rc,"sig":sig,"issig":issig,"timeout":False,
                "dt":round(dt,3),"ret":ret,"out":out.strip(),"err":err.strip()}
    except subprocess.TimeoutExpired as e:
        dt=time.time()-t0
        return {"name":name,"cmd":" ".join(cmd),"rc":"TIMEOUT","sig":0,"issig":False,"timeout":True,
                "dt":round(dt,3),"ret":None,"out":"","err":"TIMEOUT"}

results=[]
def add(r):
    results.append(r)
    sig = f" SIG={r['sig']}" if r.get("issig") else ""
    to = " TIMEOUT" if r.get("timeout") else ""
    print(f"{r['name']}: rc={r['rc']}{sig}{to} ret={r['ret']} dt={r['dt']}s", flush=True)
    if r['rc']!=0 and not r.get("timeout"):
        # show first lines
        print(f"  out: {r['out'][:500]}", flush=True)
        if r['err']: print(f"  err: {r['err'][:500]}", flush=True)

def parse_kv(out, key):
    for line in out.splitlines():
        if line.startswith(key+"="):
            return line.split("=",1)[1]
    return None

# 0. scratch sizes
add(run_case("scratch_sizes",["scratch_sizes"]))

# 1. baselines
for pat in ["A","B","R"]:
    fp=os.path.join(OUTDIR,f"baseline_{pat}.bin")
    add(run_case(f"enc_baseline_{pat}",["enc_baseline",pat,"4096",fp]))

# read exact for A
def get_ret(name):
    for r in results:
        if r["name"]==name: return r["ret"]
    return None
exact_A = get_ret("enc_baseline_A")
exact_B = get_ret("enc_baseline_B")
exact_R = get_ret("enc_baseline_R")
print(f"exact_A={exact_A} exact_B={exact_B} exact_R={exact_R}", flush=True)

blobA=os.path.join(OUTDIR,"baseline_A.bin")
blobB=os.path.join(OUTDIR,"baseline_B.bin")

# decode baselines (large dst)
for blob,name in [(blobA,"A"),(blobB,"B")]:
    fp=os.path.join(OUTDIR,f"dec_{name}_full.bin")
    add(run_case(f"dec_baseline_{name}",["dec_baseline",blob,"65536",fp]))

# 2. encode NULL / zero matrix
add(run_case("enc_dst_null_big",["enc_dst_null","65536","4096"]))
add(run_case("enc_dst_null_0src",["enc_dst_null","65536","0"]))
add(run_case("enc_dst_null_d0",["enc_dst_null","0","4096"]))
add(run_case("enc_dst_null_d0s0",["enc_dst_null","0","0"]))

add(run_case("enc_src_null_big",["enc_src_null","4096","65536"]))
add(run_case("enc_src_null_s0",["enc_src_null","0","65536"]))
add(run_case("enc_src_null_d0",["enc_src_null","4096","0"]))
add(run_case("enc_src_null_s0d0",["enc_src_null","0","0"]))

for alg in ["e00","e01","e05","e09"]:
    for sm in ["null","valid"]:
        for ds in ["65536","0"]:
            fp=os.path.join(OUTDIR,f"enc_s0_{alg}_{sm}_{ds}.bin")
            # only write outfile when ds large (else no file)
            args=["enc_srcsize0",alg,sm,ds]+([fp] if ds=="65536" else [])
            add(run_case(f"enc_srcsize0_{alg}_{sm}_d{ds}",args))

add(run_case("enc_dstsize0_valid_4k",["enc_dstsize0","valid","4096"]))
add(run_case("enc_dstsize0_null_4k",["enc_dstsize0","null","4096"]))
add(run_case("enc_dstsize0_valid_0",["enc_dstsize0","valid","0"]))
add(run_case("enc_dstsize0_null_0",["enc_dstsize0","null","0"]))

# 3. scratch compare encode
for pat in ["A","B","R"]:
    for mode in ["null","explicit"]:
        fp=os.path.join(OUTDIR,f"enc_scratch_{pat}_{mode}.bin")
        add(run_case(f"enc_scratch_{pat}_{mode}",["enc_scratch",mode,pat,"4096",fp]))

# 4. encode dstsize exact ladder (A 4096)
if exact_A:
    for ds in [0,1,exact_A//2,exact_A-1,exact_A,exact_A+1,exact_A+64,65536]:
        if ds<0: continue
        fp=os.path.join(OUTDIR,f"enc_ladder_A_{ds}.bin")
        args=["enc_dstsize",str(ds),"A","4096"]+([fp] if ds>=exact_A else [])
        add(run_case(f"enc_ladder_A_{ds}",args))
# also B ladder exact-1/exact/+1
if exact_B:
    for ds in [exact_B-1,exact_B,exact_B+1]:
        fp=os.path.join(OUTDIR,f"enc_ladder_B_{ds}.bin")
        args=["enc_dstsize",str(ds),"B","4096"]+([fp] if ds>=exact_B else [])
        add(run_case(f"enc_ladder_B_{ds}",args))

# 5. overlap / unaligned encode
for k in ["same","dst_plus1024","dst_plus1","src_plus1024"]:
    add(run_case(f"enc_overlap_{k}",["enc_overlap",k,"4096"]))
for k in ["src1","dst1","both1","src3dst7"]:
    fp=os.path.join(OUTDIR,f"enc_unaligned_{k}.bin")
    add(run_case(f"enc_unaligned_{k}",["enc_unaligned",k,"A","4096",fp]))

# 6. selector ratios (supplementary, B 8192 text-ish + R 8192)
for pat in ["B","R","A"]:
    for alg in ["e00","e01","e05","e09"]:
        fp=os.path.join(OUTDIR,f"enc_sel_{pat}_{alg}.bin")
        add(run_case(f"enc_selector_{pat}_{alg}",["enc_selector",alg,pat,"8192",fp]))

# 7. decode NULL/zero
add(run_case("dec_dst_null_big",["dec_dst_null",blobA,"65536"]))
add(run_case("dec_dst_null_0",["dec_dst_null",blobA,"0"]))
# dec_src_null combos
blen_A = os.path.getsize(blobA) if os.path.exists(blobA) else 100
for fs,ds in [(blen_A,65536),(0,65536),(blen_A,0),(0,0)]:
    add(run_case(f"dec_src_null_fs{fs}_d{ds}",["dec_src_null",str(fs),str(ds)]))
for alg in ["e00","e01","e05","e09"]:
    for sm in ["null","valid"]:
        for ds in ["65536","0"]:
            add(run_case(f"dec_srcsize0_{alg}_{sm}_d{ds}",["dec_srcsize0",alg,sm,ds]))
add(run_case("dec_dstsize0_valid",["dec_dstsize0",blobA,"valid"]))
add(run_case("dec_dstsize0_null",["dec_dstsize0",blobA,"null"]))

# 8. decode scratch compare
for mode in ["null","explicit"]:
    fp=os.path.join(OUTDIR,f"dec_scratch_{mode}.bin")
    add(run_case(f"dec_scratch_{mode}",["dec_scratch",blobA,mode,"65536",fp]))

# 9. decode dstsize ladder (A: truth 4096)
for ds in [0,1,2048,4095,4096,4097,8192,65536]:
    fp=os.path.join(OUTDIR,f"dec_ladder_A_{ds}.bin")
    args=["dec_dstsize",blobA,str(ds)]+([fp] if ds in (4095,4096,4097,8192) else [])
    add(run_case(f"dec_ladder_A_{ds}",args))

# 10. overlap / unaligned decode
for k in ["same","dst_plus1"]:
    add(run_case(f"dec_overlap_{k}",["dec_overlap",blobA,k]))
for k in ["src1","dst1","both1"]:
    fp=os.path.join(OUTDIR,f"dec_unaligned_{k}.bin")
    add(run_case(f"dec_unaligned_{k}",["dec_unaligned",blobA,k,"65536",fp]))

# 11. decode selector ignored?
for alg in ["e00","e01","e05","e09"]:
    add(run_case(f"dec_selector_{alg}",["dec_selector",blobA,alg,"65536"]))

# 12. garbage 100
for i in range(100):
    add(run_case(f"dec_garbage_{i:03d}",["dec_garbage",str(i),"65536"]))

# write csv
csvpath=os.path.join(HERE,"results.csv")
with open(csvpath,"w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=["name","cmd","rc","sig","issig","timeout","dt","ret","out","err"])
    w.writeheader()
    for r in results: w.writerow(r)
print(f"WROTE {csvpath} rows={len(results)}", flush=True)

# byte-compare checks
import filecmp
def cmp_files(a,b):
    try:
        if not (os.path.exists(a) and os.path.exists(b)): return "MISSING"
        return "IDENTICAL" if filecmp.cmp(a,b,shallow=False) else "DIFFER"
    except Exception as e:
        return f"ERR:{e}"

print("=== BYTE-COMPARE ===", flush=True)
for pat in ["A","B","R"]:
    a=os.path.join(OUTDIR,f"enc_scratch_{pat}_null.bin")
    b=os.path.join(OUTDIR,f"enc_scratch_{pat}_explicit.bin")
    print(f"enc_scratch_{pat} null-vs-explicit: {cmp_files(a,b)}", flush=True)
print(f"dec_scratch null-vs-explicit: {cmp_files(os.path.join(OUTDIR,'dec_scratch_null.bin'),os.path.join(OUTDIR,'dec_scratch_explicit.bin'))}", flush=True)
for k in ["src1","dst1","both1","src3dst7"]:
    print(f"enc_unaligned_{k} vs baseline_A: {cmp_files(os.path.join(OUTDIR,f'enc_unaligned_{k}.bin'),blobA)}", flush=True)
for k in ["src1","dst1","both1"]:
    print(f"dec_unaligned_{k} vs dec_A_full: {cmp_files(os.path.join(OUTDIR,f'dec_unaligned_{k}.bin'),os.path.join(OUTDIR,'dec_A_full.bin'))}", flush=True)
# ladder exact file vs baseline
if exact_A:
    print(f"enc_ladder_A_exact vs baseline_A: {cmp_files(os.path.join(OUTDIR,f'enc_ladder_A_{exact_A}.bin'),blobA)}", flush=True)
    print(f"enc_ladder_A_exact+1 vs baseline_A: {cmp_files(os.path.join(OUTDIR,f'enc_ladder_A_{exact_A+1}.bin'),blobA)}", flush=True)
# decode ladders: prefix check
def is_prefix(small, full):
    try:
        a=open(small,'rb').read(); b=open(full,'rb').read()
        return a==b[:len(a)]
    except Exception as e:
        return f"ERR:{e}"
full=os.path.join(OUTDIR,"dec_A_full.bin")
for ds in [4095,4096,4097,8192]:
    p=os.path.join(OUTDIR,f"dec_ladder_A_{ds}.bin")
    if os.path.exists(p) and os.path.exists(full):
        print(f"dec_ladder_A_{ds} prefix-of-full: {is_prefix(p,full)} len={os.path.getsize(p)}", flush=True)
# srcsize0 files
for alg in ["e00","e01","e05","e09"]:
    for sm in ["null","valid"]:
        p=os.path.join(OUTDIR,f"enc_s0_{alg}_{sm}_65536.bin")
        if os.path.exists(p):
            print(f"enc_s0_{alg}_{sm} size={os.path.getsize(p)} hex={open(p,'rb').read()[:16].hex(' ')}", flush=True)
