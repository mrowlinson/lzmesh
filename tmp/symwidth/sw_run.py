#!/usr/bin/env python3
import subprocess,sys,os
sys.path.insert(0,'/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/symwidth')
from sw_parse import parse_enc,parse_comp,tok_info
def run_u1(L,d,tag):
    enc=f"/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/symwidth/enc_{tag}.bin"
    logf=f"/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/symwidth/log_{tag}.txt"
    r=subprocess.run(["/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/symwidth/sw_enc","system","u1",str(L),str(d),enc],capture_output=True,text=True)
    open(logf,'w').write(f"CMD u1 L={L} d={d}\nSTDOUT:{r.stdout}\nSTDERR:{r.stderr}\nEXIT:{r.returncode}\n")
    print(f"[{tag}] {r.stdout.strip()} exit={r.returncode}")
    if r.returncode==10:
        print(f"[{tag}] HOST-LIMIT"); open(logf,'a').write("HOST-LIMIT\n"); return {"tag":tag,"verdict":"HOST-LIMIT"}
    if r.returncode!=0:
        print(f"[{tag}] ENC-FAIL"); return {"tag":tag,"verdict":"ENC-FAIL"}
    p=parse_enc(enc)
    open(logf,'a').write(f"WALK blocks={len(p['blocks'])} err={p.get('err')} total={p.get('total')} size={p.get('size')}\n")
    if p.get('err') or len(p['blocks'])!=1:
        print(f"[{tag}] WALK-FAIL {p.get('err')}"); return {"tag":tag,"verdict":"WALK-FAIL"}
    blk=p['blocks'][0]
    if blk['type']!='comp':
        print(f"[{tag}] NOT-COMP {blk}"); open(logf,'a').write(f"BLK {blk}\n"); return {"tag":tag,"verdict":"NOT-COMP"}
    c=parse_comp(p['bytes'],blk)
    if c.get('err'):
        print(f"[{tag}] PARSE-FAIL {c['err']}"); open(logf,'a').write(f"PARSE-FAIL {c['err']}\n"); return {"tag":tag,"verdict":"PARSE-FAIL"}
    # analyze
    toks=c['toks']; dsyms=c['dsyms_raw']; dists=c.get('dists',[]); sufs=c.get('sufs',[])
    # find new-dist tokens
    infos=[tok_info(t) for t in toks] if isinstance(toks,list) else []
    nd_idx=[i for i,ti in enumerate(infos) if ti['nd']==1]
    # map distances to nd tokens in order
    verdict="?"
    detail=""
    if len(nd_idx)!=len(dists):
        # dc should equal nd count? Actually dc<=tc, at most one per token, but could be fewer if some nd? No, each nd consumes one distance, so dc should == nd count. Check.
        detail=f"ndcount={len(nd_idx)} dc={len(dists)} MISMATCH"
        verdict="MISMATCH"
    else:
        # find token matching L and d
        found=False
        for k,ti_idx in enumerate(nd_idx):
            ti=infos[ti_idx]; dist=dists[k] if k < len(dists) else None
            m=ti['m']
            if dist==d and m==L:
                found=True
                dsym=dsyms[k]; sb=dsym>>3; low=dsym&7; suf=sufs[k]
                detail=f"t{ti_idx}=0x{toks[ti_idx]:02x} m{L} dsym0x{dsym:02x} sb{sb} low{low} suf{suf} dist{d} lane{c.get('lane_lens')} ib{c.get('ib')} region{c.get('region_len')} enc={p.get('size')} in={r.stdout.split('in=')[1].split()[0] if 'in=' in r.stdout else '?'}"
                verdict="MATCH"
                break
        if not found:
            # check literal shape? tc2 dc0?
            if c['dc']==0:
                verdict="LITERAL"; detail=f"toks={[hex(t) for t in toks]} dc0"
            else:
                verdict="NO-TARGET"; detail=f"nd={nd_idx} dists={dists} toks={[hex(t) for t in toks]}"
    print(f"[{tag}] {verdict} {detail}")
    open(logf,'a').write(f"BLK {blk}\nCOMP flags={c['flags']:04x} tc={c['tc']} lc={c['lc']} litc={c['litc']} dc={c['dc']} ml={c['ml']} mt={c['mt']} mlen={c['mlen']} md={c['md']}\nTOKS {toks} {infos}\nDSYM {dsyms} SUF {sufs} DIST {dists}\nLANE {c.get('lane_lens')} ib={c.get('ib')} region={c.get('region_len')} br={c.get('br_len')}\nVERDICT {verdict} {detail}\n")
    return {"tag":tag,"verdict":verdict,"detail":detail,"comp":c}
if __name__=="__main__":
    import sys
    # args: L d tag
    L=int(sys.argv[1]); d=int(sys.argv[2]); tag=sys.argv[3]
    run_u1(L,d,tag)
