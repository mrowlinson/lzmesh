#!/usr/bin/env python3
"""ff3b2parse.py — minimal block/footer/byteregion parse (own work from 02 S2/S3 window). No Huffman decode; RAW/REPEAT only + lane-index peek."""
import struct, sys
def u16(b,o): return struct.unpack_from('<H',b,o)[0]
def u32(b,o): return struct.unpack_from('<I',b,o)[0]
def parse(path):
    b=open(path,'rb').read()
    pos=0; bi=0; out=[]
    while True:
        if pos>=len(b): out.append('TRUNC no END'); break
        tag=b[pos]
        if tag==0xFF:
            out.append(f'END @ {pos} total={len(b)} trailing={len(b)-pos-1}')
            break
        if tag==0x00:
            if pos+5>len(b): out.append('TRUNC raw hdr'); break
            ds=u32(b,pos+1)
            out.append(f'blk{bi} RAW @ {pos} ds={ds} len={5+ds}')
            pos+=5+ds; bi+=1; continue
        if tag==0x01:
            if pos+9>len(b): out.append('TRUNC comp hdr'); break
            ds=u32(b,pos+1); bo=u16(b,pos+5); fo=u16(b,pos+7)
            blen=fo+10
            out.append(f'blk{bi} COMP @ {pos} ds={ds} bo={bo} fo={fo} blen={blen}')
            fpos=pos+fo
            if fpos+10>len(b): out.append('TRUNC footer'); break
            flags=u16(b,fpos); tc=u16(b,fpos+2); lc=u16(b,fpos+4); litc=u16(b,fpos+6); dc=u16(b,fpos+8)
            ml=flags&7; mt=(flags>>3)&7; mlen=(flags>>6)&7; md=(flags>>9)&7; res=flags>>12
            out.append(f'  footer flags=0x{flags:04x} modes L/T/N/D={ml}/{mt}/{mlen}/{md} res={res} tc={tc} lc={lc} litc={litc} dc={dc}')
            # byte region
            br_start=pos+9; br_end=pos+bo
            br=b[br_start:br_end]
            out.append(f'  byteregion [{br_start}:{br_end}] len={len(br)} hex={br[:64].hex()}{"..." if len(br)>64 else ""}')
            cur=0
            def take(n, name):
                nonlocal cur
                seg=br[cur:cur+n]; cur+=n
                return seg
            # order lit,tok,len,dist
            lit_seg=b''
            tok_seg=b''
            len_seg=b''
            dist_seg=b''
            # literals
            if ml==0: lit_seg=take(litc,'lit')
            elif ml==1:
                if litc>0: lit_seg=take(1,'litR')
            # tokens
            if mt==0: tok_seg=take(tc,'tok')
            elif mt==1:
                if tc>0: tok_seg=take(1,'tokR')
            # lengths
            if mlen==0: len_seg=take(lc,'len')
            elif mlen==1:
                if lc>0: len_seg=take(1,'lenR')
            # distances symbols
            if md==0: dist_seg=take(dc,'dist')
            elif md==1:
                if dc>0: dist_seg=take(1,'distR')
            # For REPEAT modes show repeat byte + count
            def fmt(seg, mode, cnt):
                if mode==1: return f'REPEAT byte={seg.hex() if seg else "-"} x{cnt}'
                return f'RAW hex={seg.hex() if len(seg)<=128 else seg[:128].hex()+"..."}'
            if ml!=2: out.append(f'  lit[{litc}] {fmt(lit_seg,ml,litc)}')
            else: out.append(f'  lit[{litc}] HUFFMAN (no decode)')
            if mt!=2: out.append(f'  tok[{tc}] {fmt(tok_seg,mt,tc)}')
            else: out.append(f'  tok[{tc}] HUFFMAN (no decode)')
            if mlen!=2: out.append(f'  len[{lc}] {fmt(len_seg,mlen,lc)}')
            else: out.append(f'  len[{lc}] HUFFMAN (no decode)')
            if md!=2: out.append(f'  distsym[{dc}] {fmt(dist_seg,md,dc)}')
            else: out.append(f'  distsym[{dc}] HUFFMAN (no decode)')
            out.append(f'  bytecursor={cur}/{len(br)}')
            # bitstream region
            bs_start=pos+bo; bs_end=pos+fo
            bs=b[bs_start:bs_end]
            out.append(f'  bitstream [{bs_start}:{bs_end}] len={len(bs)}' + (f' last=0x{bs[-1]:02x} index_bits={bs[-1]>>3}' if bs else ' EMPTY'))
            if bs:
                ib=bs[-1]>>3
                if 1<=ib<=23:
                    isize=max(4,(7*ib+12)//8)
                    out.append(f'    index_bits={ib} index_size={isize} payload={len(bs)-isize}')
                else:
                    out.append(f'    index_bits={ib} INVALID')
            pos+=blen; bi+=1; continue
        out.append(f'BADTAG 0x{tag:02x} @ {pos}'); break
    return '\n'.join(out)
if __name__=='__main__':
    print(parse(sys.argv[1]))
