#!/usr/bin/env python3
"""deep3: byte-region accounting disambiguates len/lit order. RAW=c, REPEAT=1, HUFFMAN/empty=0."""
import os, struct, collections
ROOT=os.path.dirname(os.path.abspath(__file__))
IN_DIR=os.path.join(ROOT,"inputs"); OUT_DIR=os.path.join(ROOT,"outputs")
def r_u32le(b,o): return struct.unpack_from('<I',b,o)[0]
def r_u16le(b,o): return struct.unpack_from('<H',b,o)[0]
def walk(s):
    n=len(s); pos=0; blocks=[]
    while True:
        tag=s[pos]
        if tag==0xFF: return blocks
        elif tag==0x00:
            ds=r_u32le(s,pos+1); end=pos+5+ds; blocks.append(("raw",pos,end,ds,None,None)); pos=end
        elif tag==0x01:
            ds=r_u32le(s,pos+1); bo=r_u16le(s,pos+5); fo=r_u16le(s,pos+7); end=pos+fo+10
            blocks.append(("comp",pos,end,ds,bo,fo)); pos=end
        else: raise ValueError("badtag")
files=sorted(f for f in os.listdir(OUT_DIR) if f.endswith(".bin"))
hyp_ok=0; hyp_bad=[]; swap_ok=0; swap_bad=[]
for fn in files:
    enc=open(os.path.join(OUT_DIR,fn),"rb").read()
    for typ,s,e,ds,bo,fo in walk(enc):
        if typ!="comp": continue
        fpos=s+fo
        flags=r_u16le(enc,fpos)
        slots=[r_u16le(enc,fpos+2+i*2) for i in range(4)]
        modes=[flags&7,(flags>>3)&7,(flags>>6)&7,(flags>>9)&7]  # lit,tok,len,dist
        # hypothesis: tok=s0,len=s1,lit=s2,dist=s3 -> order by substream idx 0..3 = lit,tok,len,dist
        # counts_hyp[0]=lit=s2, [1]=tok=s0, [2]=len=s1, [3]=dist=s3
        ch=[slots[2],slots[0],slots[1],slots[3]]
        # swap len/lit: len=s2,lit=s1 -> c[0]=s1,[1]=s0,[2]=s2,[3]=s3
        cs=[slots[1],slots[0],slots[2],slots[3]]
        def pred(c):
            tot=0
            for i in range(4):
                m=c[i] if False else None
            ssum=0
            for i in range(4):
                m=modes[i]; cc=c[i]
                if cc==0: continue
                if m==0: ssum+=cc
                elif m==1: ssum+=1
                elif m==2: pass
                else: ssum+=999999
            return ssum
        region=bo-9
        ph=pred(ch); ps=pred(cs)
        if ph==region: hyp_ok+=1
        else: hyp_bad.append((fn,ph,region,flags,ch,modes))
        if ps==region: swap_ok+=1
        else: swap_bad.append((fn,ps,region))
print(f"comp_total={hyp_ok+len(hyp_bad)} hyp_ok={hyp_ok} hyp_bad={len(hyp_bad)} swap_ok={swap_ok} swap_bad={len(swap_bad)}")
for fn,ph,rg,fl,ch,mo in hyp_bad[:10]:
    print(f"hypBAD {fn} pred={ph} region={rg} flags={fl:#06x} counts_lit_tok_len_dist={ch} modes={mo}")
for fn,ps,rg in swap_bad[:5]:
    print(f"swapBAD sample {fn} pred={ps} region={rg}")
# also: cases where hyp and swap predictions differ (discriminating blocks)
# count blocks where ch!=cs (i.e., s1!=s2) and modes of lit/len differ in a way that changes sum
diff_blocks=0
for fn in files:
    enc=open(os.path.join(OUT_DIR,fn),"rb").read()
    for typ,s,e,ds,bo,fo in walk(enc):
        if typ!="comp": continue
        fpos=s+fo; flags=r_u16le(enc,fpos)
        slots=[r_u16le(enc,fpos+2+i*2) for i in range(4)]
        if slots[1]!=slots[2]:
            modes=[flags&7,(flags>>3)&7,(flags>>6)&7,(flags>>9)&7]
            # lit mode vs len mode
            diff_blocks+=1
print(f"blocks_where_s1_ne_s2={diff_blocks}")
