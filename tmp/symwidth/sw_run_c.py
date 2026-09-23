#!/usr/bin/env python3
import subprocess,sys
sys.path.insert(0,'/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/symwidth')
from sw_parse import parse_enc,parse_comp,tok_info
from sw_gen_c import gen_c
def run_c(target_d, n, tag, pool=None):
    in_path=f"/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/symwidth/in_{tag}.bin"
    enc_path=f"/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/symwidth/enc_{tag}.bin"
    logf=f"/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/symwidth/log_{tag}.txt"
    gen_c(target_d,n,in_path,pool)
    r=subprocess.run(["/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/symwidth/sw_enc","system","file",in_path,enc_path],capture_output=True,text=True)
    open(logf,'w').write(f"CMD file target={target_d} n={n}\nSTDOUT:{r.stdout}\nSTDERR:{r.stderr}\nEXIT:{r.returncode}\n")
    print(f"[{tag}] {r.stdout.strip()} exit={r.returncode}")
    if r.returncode==10:
        print(f"[{tag}] HOST-LIMIT"); open(logf,'a').write("HOST-LIMIT\n"); return
    if r.returncode!=0:
        print(f"[{tag}] ENC-FAIL"); return
    p=parse_enc(enc_path)
    open(logf,'a').write(f"WALK blocks={len(p['blocks'])} err={p.get('err')}\n")
    if p.get('err') or len(p['blocks'])!=1:
        print(f"[{tag}] WALK-FAIL"); return
    blk=p['blocks'][0]
    c=parse_comp(p['bytes'],blk)
    if c.get('err'):
        print(f"[{tag}] PARSE-FAIL {c['err']}"); open(logf,'a').write(f"PARSE-FAIL {c['err']}\n"); return
    # find target in dists
    dsyms=c['dsyms_raw']; dists=c.get('dists',[]); sufs=c.get('sufs',[])
    # expected RAW dsym via formula
    v=target_d+7
    import math
    sb=math.floor(math.log2(v))-3
    low=v&7
    exp_dsym=(sb<<3)|low
    exp_suf=(v>>3)&((1<<sb)-1) if sb>0 else 0
    found=None
    for k,dd in enumerate(dists):
        if dd==target_d:
            found=(k,dsyms[k],dsyms[k]>>3,dsyms[k]&7,sufs[k])
            break
    # modes
    modes=f"ml{c['ml']} mt{c['mt']} mlen{c['mlen']} md{c['md']} flags{c['flags']:04x} tc{c['tc']} lc{c['lc']} litc{c['litc']} dc{c['dc']}"
    if found:
        k,ds,sb2,low2,suf2=found
        same="SAME" if (ds==exp_dsym and suf2==exp_suf) else "DIFF"
        detail=f"idx{k} dsym0x{ds:02x} sb{sb2} low{low2} suf{suf2} dist{target_d} exp-dsym0x{exp_dsym:02x} sb{sb} suf{exp_suf} {same} {modes} lane{c.get('lane_lens')} ib{c.get('ib')} region{c.get('region_len')}"
        verdict=f"HUFF-{same}" if c['md']==2 else f"NONHUFF-{same}"
        print(f"[{tag}] {verdict} {detail}")
        open(logf,'a').write(f"{verdict} {detail}\nFULL dsyms={dsyms}\ndists={dists}\nsufs={sufs}\n")
    else:
        print(f"[{tag}] NO-TARGET dists[:10]={dists[:10]} dc={len(dists)} {modes}")
        open(logf,'a').write(f"NO-TARGET dists={dists}\n")
if __name__=="__main__":
    run_c(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3])
