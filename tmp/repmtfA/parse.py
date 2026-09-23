#!/usr/bin/env python3
# parse LZMESH single-block output, extract tokens + tie token. terse.
import os, sys, struct
D=os.path.dirname(os.path.abspath(__file__))
TIE={'t01_r0r1_a':48,'t02_r0r1_b':64,'t03_r1r2_a':53,'t04_r1r2_b':69}
def u16(b,o): return b[o]|(b[o+1]<<8)
def u32(b,o): return b[o]|(b[o+1]<<8)|(b[o+2]<<16)|(b[o+3]<<24)
def parse(path):
    b=open(path,'rb').read()
    out={}
    out['file']=os.path.basename(path); out['len']=len(b); out['hex']=b.hex()[:200]
    pos=0; blocks=[]
    while True:
        if pos>=len(b): out['err']='no-end'; break
        tag=b[pos]
        if tag==0xFF:
            out['endpos']=pos; break
        elif tag==0x00:
            if pos+5>len(b): out['err']='trunc-raw'; break
            ds=u32(b,pos+1); blocks.append(('raw',pos,ds)); pos+=5+ds
        elif tag==0x01:
            if pos+9>len(b): out['err']='trunc-chead'; break
            ds=u32(b,pos+1); bo=u16(b,pos+5); fo=u16(b,pos+7)
            blocks.append(('comp',pos,ds,bo,fo)); pos+=fo+10
        else:
            out['err']=f'badtag {tag:02x} @{pos}'; break
    out['blocks']=[(x[0],x[2] if len(x)>2 else None) for x in blocks]
    # expect 1 comp
    comps=[x for x in blocks if x[0]=='comp']
    if len(comps)!=1:
        out['note']=f'ncomp={len(comps)}'
        return out
    _,bpos,ds,bo,fo=comps[0]
    out['ds']=ds; out['bo']=bo; out['fo']=fo
    fpos=bpos+fo
    flags=u16(b,fpos); tc=u16(b,fpos+2); lc=u16(b,fpos+4); litc=u16(b,fpos+6); dc=u16(b,fpos+8)
    modes=[(flags>>(3*i))&7 for i in range(4)]
    out['flags']=f'0x{flags:04x}'; out['counts']={'tok':tc,'len':lc,'lit':litc,'dist':dc}; out['modes']=modes
    # byte region cursor
    cur=bpos+9; bend=bpos+bo
    reg={}
    names=['lit','tok','lenb','dist']
    counts=[litc,tc,lc,dc]
    for i in range(4):
        m=modes[i]; c=counts[i]
        if m==0: # RAW
            reg[names[i]]=bytes(b[cur:cur+c]) if c else b''
            cur+=c
        elif m==1: # REPEAT
            if c==0: reg[names[i]]=b''
            else:
                v=b[cur:cur+1]; reg[names[i]]=bytes([v[0]])*c if len(v) else b''
                cur+=1
        else: # HUFFMAN
            reg[names[i]]=None
    out['bytecur_end']=cur; out['bend']=bend; out['cur_ok']=cur<=bend
    if reg['tok'] is None:
        out['tok_mode']='HUFFMAN-unresolved'; return out
    toks=list(reg['tok'])
    out['tokens']=[f'{t:02x}' for t in toks]
    # decode lit/match lens via length_bytes if available
    if reg['lenb'] is None:
        out['lendecode']='HUFFMAN-unresolved'; return out
    lb=list(reg['lenb']); li=0
    def dec_len(short,esc):
        nonlocal li
        if short!=esc: return short,False
        if li>=len(lb): return None,True
        ex=lb[li]; li+=1
        if ex==255:
            if li+4>len(lb): return None,True
            v=lb[li]|(lb[li+1]<<8)|(lb[li+2]<<16)|(lb[li+3]<<24); li+=4
            return esc+v,False
        return esc+ex,False
    # replay offsets to find tie token
    # first-byte rule: output=1 before tokens
    o=1; rows=[]
    for idx,t in enumerate(toks):
        lit_s=(t>>6)&3; nd=(t>>5)&1
        if nd==0:
            rep=(t>>3)&3; ls=t&7; llim=7
        else:
            rep=None; ls=t&31; llim=31
        lr,oe1=dec_len(lit_s,3)
        mc,oe2=dec_len(ls,llim)
        if oe1 or oe2:
            rows.append((idx,f'{t:02x}','OOB')); break
        ml=mc+2
        mstart=o+lr
        rows.append((idx,f'{t:02x}',f'nd={nd}'+(f' rep={rep}' if rep is not None else '')+f' lit={lr} mlen={ml} mstart={mstart}'))
        o+=lr+ml
    out['rows']=rows; out['final_o']=o; out['len_used']=li; out['len_total']=len(lb)
    # tie lookup
    base=os.path.basename(path)
    key=None
    for k in TIE:
        if base.startswith(k): key=k; break
    if key:
        tp=TIE[key]; out['tiepos']=tp
        hit=[r for r in rows if isinstance(r[2],str) and f'mstart={tp}' in r[2]]
        out['tie_hit']=hit
    return out
if __name__=='__main__':
    for p in sys.argv[1:]:
        o=parse(p)
        print(f"== {o.get('file')} len={o.get('len')} blocks={o.get('blocks')} ds={o.get('ds')} bo={o.get('bo')} fo={o.get('fo')} flags={o.get('flags')} counts={o.get('counts')} modes={o.get('modes')}")
        if 'tokens' in o: print(' toks:'+' '.join(o['tokens']))
        if 'rows' in o:
            for r in o['rows']: print(f'  T{r[0]} {r[1]} {r[2]}')
            print(f" final_o={o['final_o']} len_used={o['len_used']}/{o['len_total']} cur_ok={o.get('cur_ok')} tiepos={o.get('tiepos')} tie_hit={o.get('tie_hit')}")
        for k in ('err','note','tok_mode','lendecode'):
            if k in o: print(f' {k}={o[k]}')
