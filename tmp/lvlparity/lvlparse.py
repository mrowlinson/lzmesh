#!/usr/bin/env python3
"""lvlparse — matrix + clusters + first-diff + block-parse. reads runs.log + enc/*.bin only."""
import os, struct, collections

ROOT="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/lvlparity"
LOG=ROOT+"/runs.log"; ENC=ROOT+"/enc"

def parse_blocks(b):
    blocks=[]; pos=0; n=len(b)
    while pos < n:
        tag=b[pos]
        if tag==0xFF:
            blocks.append({"tag":0xFF,"pos":pos,"len":1}); pos+=1; break
        elif tag==0x00:
            if pos+5>n: blocks.append({"tag":0,"pos":pos,"err":"trunc-hdr"}); break
            sz=struct.unpack_from('<I',b,pos+1)[0]
            blocks.append({"tag":0,"pos":pos,"decoded":sz,"len":5+sz}); pos+=5+sz
        elif tag==0x01:
            if pos+9>n: blocks.append({"tag":1,"pos":pos,"err":"trunc-hdr"}); break
            dec=struct.unpack_from('<I',b,pos+1)[0]
            bit=struct.unpack_from('<H',b,pos+5)[0]
            foot=struct.unpack_from('<H',b,pos+7)[0]
            blk={"tag":1,"pos":pos,"decoded":dec,"bit_off":bit,"foot_off":foot,"len":foot+10}
            if pos+foot+10<=n:
                fl,tc,lc,lic,dc=struct.unpack_from('<HHHHH',b,pos+foot)
                blk.update({"flags":fl,"tcnt":tc,"lcnt":lc,"litcnt":lic,"dcnt":dc,
                    "mode_lit":fl&7,"mode_tok":(fl>>3)&7,"mode_len":(fl>>6)&7,"mode_dis":(fl>>9)&7,
                    "res":(fl>>12)&15,"byte_region":bit-9,"bitstream":foot-bit})
            else:
                blk["err"]="trunc-foot"
            blocks.append(blk); pos+=foot+10
        else:
            blocks.append({"tag":tag,"pos":pos,"err":f"badtag-{tag:02x}"}); break
    blocks.append({"_trail":n-pos})
    return blocks

def load_runs():
    rows=[]
    for line in open(LOG):
        if line.startswith("#") or not line.strip(): continue
        if line.startswith("cell\t"): continue
        p=line.rstrip("\n").split("\t")
        if len(p)<11 or p[2]=="ERR": rows.append({"cell":p[0],"level":p[1],"err":p[2] if len(p)>2 else "ERR"})
        else:
            rows.append({"cell":p[0],"level":p[1],"in_len":int(p[2]),"enc_len":int(p[3]),"dec_len":int(p[4]),
                "mok":int(p[5]),"fnv_in":p[6],"fnv_enc":p[7],"fnv_dec":p[8],"ess":p[9],"dss":p[10]})
    return rows

def main():
    rows=load_runs()
    cells=sorted({r["cell"] for r in rows if "err" not in r or True})
    levels=[f"E0{i:X}" for i in range(10)]
    sweep=["E0A","E0B","E0C","E0D","E0E","E0F"]
    # matrix
    bycell={c:{} for c in cells}
    for r in rows:
        if "err" in r: bycell[r["cell"]][r["level"]]="ERR"
        else: bycell[r["cell"]][r["level"]]=r
    with open(ROOT+"/MATRIX.md","w") as f:
        f.write("# byte-identity matrix (enc_len / fnv_enc short8)\n\n")
        f.write("| cell | "+" | ".join(levels)+" | in_len |\n")
        f.write("|---|---|---|---|---|---|---|---|---|---|---|---|\n")
        for c in sorted(bycell):
            vals=[]
            in_len="?"
            for lv in levels:
                r=bycell[c].get(lv)
                if r is None: vals.append("—")
                elif r=="ERR": vals.append("ERR")
                else:
                    in_len=str(r["in_len"]); vals.append(f"{r['enc_len']}/{r['fnv_enc'][:8]}")
            f.write(f"| {c} | "+" | ".join(vals)+f" | {in_len} |\n")
    # clusters per cell
    with open(ROOT+"/CLUSTERS.txt","w") as f:
        for c in sorted(bycell):
            groups=collections.defaultdict(list)
            for lv in levels:
                r=bycell[c].get(lv)
                key="ERR" if (r is None or r=="ERR") else f"{r['enc_len']}:{r['fnv_enc']}"
                groups[key].append(lv)
            parts=[f"[{','.join(v)}]={k[:24]}" for k,v in sorted(groups.items(), key=lambda x:x[1])]
            f.write(f"{c} nclus={len(groups)} {' '.join(parts)}\n")
    # MOK summary
    mok_bad=[r for r in rows if "err" not in r and (r["mok"]!=1 or r["enc_len"]==0)]
    with open(ROOT+"/MOK.txt","w") as f:
        f.write(f"total_rows={len(rows)} mok_bad={len(mok_bad)}\n")
        for r in mok_bad: f.write(str(r)+"\n")
    # selector sweep
    with open(ROOT+"/SELECTORS.txt","w") as f:
        for c in ("LIT-07","M-09","C-03"):
            for lv in sweep:
                r=bycell.get(c,{}).get(lv)
                if r is None: s="MISSING"
                elif r=="ERR": s="ERR"
                else: s="enc=%d mok=%d fnv=%s" % (r['enc_len'], r['mok'], r['fnv_enc'][:8])
                f.write("%s %s: %s\n" % (c, lv, s))
    # divergence detail
    with open(ROOT+"/DIVERGE.md","w") as f:
        f.write("# divergence cells: first-diff + block-parse\n\n")
        for c in sorted(bycell):
            reps={}
            for lv in levels:
                r=bycell[c].get(lv)
                if r is None or r=="ERR" or r["enc_len"]==0: continue
                p=f"{ENC}/{c}_{lv}.bin"
                try: reps[lv]=open(p,"rb").read()
                except: pass
            uniq={}
            for lv,b in reps.items():
                uniq.setdefault(b,[]).append(lv)
            if len(uniq)<=1:
                continue
            f.write(f"## {c} groups={len(uniq)}\n")
            for b,lvs in sorted(uniq.items(), key=lambda x:x[1]):
                f.write(f"- [{','.join(lvs)}] len={len(b)}\n")
            # first diff offset across group representatives
            blist=list(uniq.keys())
            minlen=min(len(x) for x in blist)
            fo=None
            for i in range(minlen):
                if any(x[i]!=blist[0][i] for x in blist[1:]): fo=i; break
            if fo is None and len({len(x) for x in blist})>1: fo=minlen
            f.write(f"first_diff_off={fo}\n")
            if fo is not None:
                for b,lvs in sorted(uniq.items(), key=lambda x:x[1]):
                    s=max(0,fo-8); e=min(len(b),fo+16)
                    f.write(f"  [{','.join(lvs)}] off {s}..{e}: {b[s:e].hex(' ')}\n")
            # block parse per group rep
            for b,lvs in sorted(uniq.items(), key=lambda x:x[1]):
                blks=parse_blocks(b)
                f.write(f"  blocks [{','.join(lvs)}]: ")
                desc=[]
                for blk in blks:
                    if "_trail" in blk: desc.append(f"trail={blk['_trail']}")
                    elif blk.get("tag")==0xFF: desc.append(f"END@{blk['pos']}")
                    elif blk.get("tag")==0: desc.append(f"RAW@{blk['pos']}[dec={blk.get('decoded')},len={blk.get('len')}]")
                    elif blk.get("tag")==1:
                        if "err" in blk and "flags" not in blk: desc.append(f"CMP@{blk['pos']}[{blk['err']}]")
                        else: desc.append(f"CMP@{blk['pos']}[dec={blk['decoded']} bit={blk['bit_off']} foot={blk['foot_off']} flags={blk['flags']:04x}(L{blk['mode_lit']}T{blk['mode_tok']}N{blk['mode_len']}D{blk['mode_dis']}r{blk['res']}) tc={blk['tcnt']} lc={blk['lcnt']} lit={blk['litcnt']} dc={blk['dcnt']} byreg={blk['byte_region']} bits={blk['bitstream']}]")
                    else: desc.append(str(blk))
                f.write("; ".join(desc)+"\n")
            f.write("\n")
    # block-parse all cells L5 lane for appendix (first block summary)
    with open(ROOT+"/BLOCKS_L5.txt","w") as f:
        for c in sorted(bycell):
            r=bycell[c].get("E05")
            if r is None or r=="ERR" or r["enc_len"]==0:
                f.write(f"{c}: no-E05\n"); continue
            b=open(f"{ENC}/{c}_E05.bin","rb").read()
            f.write(f"{c}: {parse_blocks(b)}\n")
    open(ROOT+"/CHECKPOINT-parse.done","w").write("parse done\n")
    print("parse done")

if __name__=="__main__": main()
