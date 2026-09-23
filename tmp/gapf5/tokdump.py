#!/usr/bin/env python3
"""gapf5 tokdump — own S2/S3 RAW/REPEAT replay per Part A 1-1001 ONLY.
Fail-closed on HUFFMAN (UNDUMPABLE). No other sources.
Usage: tokdump.py <enc.bin> <expected_in.bin>
Prints tokens + replay check + tie-pos table.
"""
import sys, struct

def u16(b,o): return b[o]|(b[o+1]<<8)
def u32(b,o): return b[o]|(b[o+1]<<8)|(b[o+2]<<16)|(b[o+3]<<24)

def walk(enc):
    pos=0; blocks=[]
    n=len(enc)
    while pos<n:
        tag=enc[pos]
        if tag==0xFF:
            blocks.append(('END',pos,1)); pos+=1; break
        elif tag==0x00:
            ds=u32(enc,pos+1); blocks.append(('RAW',pos,5+ds,ds)); pos+=5+ds
        elif tag==0x01:
            ds=u32(enc,pos+1); bo=u16(enc,pos+5); fo=u16(enc,pos+7)
            blocks.append(('COMP',pos,fo+10,ds,bo,fo)); pos+=fo+10
        else:
            blocks.append(('BAD',pos,1)); break
    return blocks

def dump_comp(enc, bpos, ds, bo, fo):
    base=bpos
    fp=base+fo
    flags=u16(enc,fp); tc=u16(enc,fp+2); lc=u16(enc,fp+4); litc=u16(enc,fp+6); dc=u16(enc,fp+8)
    modes=[flags&7,(flags>>3)&7,(flags>>6)&7,(flags>>9)&7]
    # byte region cursor
    cur=base+9; br_end=base+bo
    subs={}
    counts=[litc,tc,lc,dc]
    names=['lit','tok','len','dist']
    for i in range(4):
        m=modes[i]; c=counts[i]
        if m==0: # RAW
            if cur+c>br_end: return {'err':f'sub{i} RAW overrun'}
            subs[names[i]]=bytes(enc[cur:cur+c]); cur+=c
        elif m==1: # REPEAT
            if c==0:
                subs[names[i]]=b''
            else:
                if cur+1>br_end: return {'err':f'sub{i} REPEAT overrun'}
                subs[names[i]]=bytes([enc[cur]])*c; cur+=1
        elif m==2:
            return {'err':'HUFFMAN','flags':flags,'counts':counts,'modes':modes}
        else:
            return {'err':f'reserved-mode-{m}'}
    return {'flags':flags,'counts':counts,'modes':modes,'subs':subs,'consumed':cur-(base+9)}

def replay_token(tok, new_dist_q, rep, len_cur, len_bytes, dist_q, dist_vals):
    lit_short=(tok>>6)&3; new_dist=(tok>>5)&1
    if new_dist:
        len_short=tok&0x1F; len_lim=31; sel=4
    else:
        rep_idx=(tok>>3)&3; len_short=tok&7; len_lim=7; sel=rep_idx
    # decode_len lit
    def dec_len(short, esc):
        if short!=esc: return short,0
        if len_cur[0]>=len(len_bytes): raise IndexError('len-exhaust')
        ex=len_bytes[len_cur[0]]; len_cur[0]+=1
        if ex==255:
            if len_cur[0]+4>len(len_bytes): raise IndexError('len-u32')
            ex=struct.unpack_from('<I',len_bytes,len_cur[0])[0]; len_cur[0]+=4
        return esc+ex,1
    lit_run,_=dec_len(lit_short,3)
    mc,_=dec_len(len_short,len_lim)
    mlen=mc+2
    if new_dist:
        if dist_q[0]>=len(dist_vals): raise IndexError('dist-exhaust')
        d=dist_vals[dist_q[0]]; dist_q[0]+=1
    else:
        d=rep[sel]
    # MTF update
    if sel==4:
        dd=d
    else:
        dd=rep[sel]
    for j in range(min(sel,3),0,-1): rep[j]=rep[j-1]
    rep[0]=dd
    return lit_run,mlen,d,sel

def main():
    enc=open(sys.argv[1],'rb').read()
    exp=open(sys.argv[2],'rb').read() if len(sys.argv)>2 else None
    blocks=walk(enc)
    print('blocks:',blocks)
    out=bytearray()
    rep=[1,1,1,1]
    gpos=0
    tok_global=0
    ok=True
    for b in blocks:
        if b[0]=='END': break
        if b[0]=='RAW':
            _,bpos,blen,ds=b
            out+=enc[bpos+5:bpos+5+ds]
        elif b[0]=='COMP':
            _,bpos,blen,ds,bo,fo=b
            r=dump_comp(enc,bpos,ds,bo,fo)
            if 'err' in r:
                print('UNDUMPABLE',r); ok=False; break
            lit=r['subs']['lit']; toks=r['subs']['tok']; lens=r['subs']['len']
            # distances: RAW/REPEAT bytes are SYMBOLS; suffix bits in lanes (need bitstream).
            # For sb0-only distances (sym 0x00..0x07 => suffix_bits=0), no suffix needed.
            # Fail-closed unless all dist syms have suffix_bits==0.
            dsyms=r['subs']['dist']
            dist_vals=[]
            need_suffix=False
            for s in dsyms:
                sb=(s>>3)&0x1F; low3=s&7
                if sb!=0: need_suffix=True; break
                dist_vals.append((8<<sb)+low3+8*0-7)
            if need_suffix:
                print('UNDUMPABLE need-suffix distsyms=',dsyms.hex()); ok=False; break
            # replay
            lit_cur=[0]; first=True
            blk_start=len(out)
            # S4.1 first-byte rule
            if len(out)==0:
                if len(lit)==0: print('REJECT S4.1b'); ok=False; break
                out.append(lit[0]); lit_cur[0]=1
            len_cur=[0]; dist_q=[0]
            for ti,t in enumerate(toks):
                # clamp to block ds (S4.4.b capacity clamp; terminator overruns by design S5.3.a)
                try:
                    lit_run,mlen,d,sel=replay_token(t,None,rep,len_cur,lens,dist_q,dist_vals)
                except IndexError as e:
                    print('REJECT',e); ok=False; break
                # emit literals (clamped)
                for _ in range(lit_run):
                    if len(out)>=blk_start+ds: break
                    if lit_cur[0]>=len(lit): print('REJECT C15'); ok=False; break
                    out.append(lit[lit_cur[0]]); lit_cur[0]+=1
                if not ok: break
                # match copy forward byte-by-byte (clamped)
                if d==0 or d>len(out): print('REJECT C13',d,len(out)); ok=False; break
                for _ in range(mlen):
                    if len(out)>=blk_start+ds: break
                    out.append(out[len(out)-d])
                print(f'tok{tok_global}: pos_out={len(out)-mlen} lit_run={lit_run} mlen={mlen} d={d} sel={sel} rep={rep}')
                tok_global+=1
            # end checks C17-C20 (weak)
            print(f'block@{bpos} ds={ds} lit_used={lit_cur[0]}/{len(lit)} dist_used={dist_q[0]}/{len(dist_vals)} len_used={len_cur[0]}/{len(lens)}')
    print('replay_len=',len(out),'expected=',len(exp) if exp is not None else '?')
    if exp is not None:
        print('replay_match=',bytes(out)==exp)
    print('MOK' if ok and exp is not None and bytes(out)==exp else 'NO-MOK')

if __name__=='__main__':
    main()
