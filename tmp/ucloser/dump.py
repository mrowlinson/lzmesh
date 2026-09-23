#!/usr/bin/env python3
# own block interior dump per 02 S2/S3 (allowed lines 1-1001)
import struct,sys
def dump(enc):
  pos=0; nb=0
  while True:
    if pos>=len(enc): print("TRUNC"); return
    t=enc[pos]
    if t==0xFF:
      print(f"END pos={pos} trail={len(enc)-pos-1}"); return
    elif t==0x00:
      ds=struct.unpack_from('<I',enc,pos+1)[0]
      print(f"b{nb} RAW pos={pos} ds={ds} tot={5+ds}")
      pos+=5+ds; nb+=1
    elif t==0x01:
      ds=struct.unpack_from('<I',enc,pos+1)[0]
      bo=struct.unpack_from('<H',enc,pos+5)[0]
      fo=struct.unpack_from('<H',enc,pos+7)[0]
      print(f"b{nb} CMP pos={pos} ds={ds} bo={bo} fo={fo} tot={fo+10} bytereg={bo-9} bitreg={fo-bo}")
      fbase=pos+fo
      flags,tok_c,len_c,lit_c,dis_c=struct.unpack_from('<HHHHH',enc,fbase)
      ml,mT,mL,mD=flags&7,(flags>>3)&7,(flags>>6)&7,(flags>>9)&7
      res=(flags>>12)&0xF
      print(f"  footer flags=0x{flags:04x} modes L{ml}T{mT}L{mL}D{mD} res={res} tok={tok_c} len={len_c} lit={lit_c} dis={dis_c}")
      # byte region cursor
      cur=pos+9; bend=pos+bo
      def take(n,name):
        nonlocal cur
        b=enc[cur:cur+n] if n else b""
        cur+=n
        return b
      lits=toks=lensym=dissym=b""
      # order 0 lits,1 toks,2 lens,3 diss
      for mode,cnt,name in [(ml,lit_c,"lit"),(mT,tok_c,"tok"),(mL,len_c,"len"),(mD,dis_c,"dis")]:
        if mode==0: # RAW
          b=take(cnt,name)
        elif mode==1: # REPEAT
          b=take(1 if cnt>0 else 0,name)
        else: # HUFFMAN
          b=b""
        print(f"  {name} mode={mode} cnt={cnt} bytes={b.hex(' ') if b else '(huff)'}{' REPx'+str(cnt) if mode==1 and cnt else ''}")
        if name=="lit": lits=b
        elif name=="tok": toks=b
        elif name=="len": lensym=b
        else: dissym=b
      print(f"  bytecur={cur-(pos+9)}/{(bend-(pos+9))} {'OK' if cur<=bend else 'OVERRUN'}")
      # expand REPEAT for decode (if REP, repeat byte cnt times)
      if mT==1 and tok_c>0: toks=toks[:1]*tok_c
      if mL==1 and len_c>0: lensym=lensym[:1]*len_c
      if mD==1 and dis_c>0: dissym=dissym[:1]*dis_c
      if ml==1 and lit_c>0: lits=lits[:1]*lit_c
      # token decode (needs len cursor)
      if mT in (0,1) and mL in (0,1):
        lcur=0
        def dlen(short,esc):
          nonlocal lcur
          if short!=esc: return short
          if lcur>=len(lensym): return None
          e=lensym[lcur]; lcur+=1
          if e==255:
            if lcur+4>len(lensym): return None
            e=struct.unpack_from('<I',lensym,lcur)[0]; lcur+=4
          return esc+e
        for i,tb in enumerate(toks):
          ls=tb>>6; nd=(tb>>5)&1
          if nd: ls5=tb&0x1F; lim=31; rep=None
          else: rep=(tb>>3)&3; ls5=tb&7; lim=7
          # need fresh lcur per token? No, single cursor advancing left-right across all escapes (S3.10).
          # But lit then len per token in order? Grammar: token has lit run then match. Order: lit escape first, then len escape? Assume lit then len.
          lr=dlen(ls,3)
          if lr is None: print(f"  tok{i} {tb:02x} litESC-OOR"); break
          mc=dlen(ls5,lim)
          if mc is None: print(f"  tok{i} {tb:02x} lenESC-OOR"); break
          ml2=mc+2
          if nd: print(f"  tok{i} {tb:02x} lit={lr} NEW len={ml2} (mc={mc})")
          else: print(f"  tok{i} {tb:02x} lit={lr} rep{rep} len={ml2} (mc={mc})")
        print(f"  lencur={lcur}/{len(lensym)}")
      # dist syms
      if mD in (0,1):
        for i,sb in enumerate(dissym):
          s=sb>>3; l3=sb&7
          if s==0: print(f"  dis{i} {sb:02x} sb=0 low3={l3} D={1+l3} EXACT")
          else:
            # candidates without suffix: D=(8<<s)+l3+8*suf-7, suf 0..(1<<s)-1 (spec s bits) or 0..(1<<(s+1))-1?
            # report range for s bits
            base=(8<<s)+l3-7
            print(f"  dis{i} {sb:02x} sb={s} low3={l3} base={base} D=base+8*suf suf0..{(1<<s)-1} => {base}..{base+8*((1<<s)-1)} step8")
      # bitstream lane index
      rs=fo-bo
      if rs>0:
        last=enc[pos+fo-1]
        ib=last>>3
        isize=max(4,(7*ib+12)//8)
        psize=rs-isize
        print(f"  lanes idxbits={ib} idxsize={isize} payload={psize} rs={rs}")
        if 1<=ib<=23 and rs>isize:
          # fields
          idxbase=pos+bo+psize
          lens=[]
          for i in range(7):
            bit=i*ib; byte=bit//8; sh=bit%8
            # load u32le at idxbase+byte (need 4 bytes avail within region? check)
            if idxbase+byte+4<=pos+fo+4: # allow reading into footer? spec says MUST have 4 bytes avail; be permissive
              v=struct.unpack_from('<I',enc,idxbase+byte)[0] if idxbase+byte+4<=len(enc) else 0
              f=(v>>sh)&((1<<ib)-1) if ib<32 else 0
            else: f=-1
            lens.append(f)
          s=sum(lens)
          l7=psize-s
          print(f"  lanelens={lens}+[{l7}] sum={s} psize={psize} {'OK' if s<=psize and l7>=0 else 'BAD'}")
          # hex payload per lane (first bytes)
          off=0
          for i,l in enumerate(lens+[l7]):
            lb=enc[pos+bo+off:pos+bo+off+min(l,8)] if l>=0 else b""
            print(f"    lane{i} len={l} head={lb.hex(' ') if lb else '-'}")
            off+=l if l>=0 else 0
        else: print(f"  lane idx OOR")
      else:
        print(f"  bitstream EMPTY")
      pos+=fo+10; nb+=1
    else:
      print(f"BADTAG {t:02x} pos={pos}"); return
if __name__=="__main__":
  dump(open(sys.argv[1],"rb").read())
