# parser.py — own LZMESH block parser for rep3 census. terse.
# implements S2 container + S2.5 footer + S3.1-3.3 layout + S3.7-3.8 Huffman + S3.9 token class.
# no third-party reads. spec PartA only (allowed).
import struct, sys, os
from fractions import Fraction

REP3_SET=set()
for lit in range(4):
  for ln in range(8):
    REP3_SET.add((lit<<6)|0x18|ln)
# 0x18-0x1F,0x58-0x5F,0x98-0x9F,0xD8-0xDF

def rev_bits(c,L):
  r=0
  for i in range(L):
    r=(r<<1)|((c>>i)&1)
  # above builds reversed? need LSB-first: bit i of c -> bit L-1-i of r? check:
  # standard reverse: r = sum(((c>>i)&1)<<(L-1-i))
  # our loop: r<<1|bit -> after L iters, first bit (i=0) ends at MSB. correct.
  return r

def kraft_ok(lens):
  s=sum((Fraction(1,1<<L) for L in lens if L),Fraction(0,1))
  return s==1

def build_table(lengths):
  # lengths: list len N, values 0..10. returns (table list, max_len) or raises
  nz=[L for L in lengths if L]
  if not nz: raise ValueError("empty table")
  ml=max(nz)
  if ml>10: raise ValueError(f"maxlen {ml}>10")
  if not kraft_ok(lengths): raise ValueError("kraft fail")
  cnt=[0]*(ml+1)
  for L in nz: cnt[L]+=1
  first=[0]*(ml+1); nxt=[0]*(ml+1)
  code=0
  for ln in range(1,ml+1):
    code=(code+cnt[ln-1])<<1
    first[ln]=code; nxt[ln]=code
  size=1<<ml
  tbl=[None]*size
  for sym,L in enumerate(lengths):
    if L==0: continue
    c=nxt[L]; nxt[L]+=1
    idx=rev_bits(c,L)
    ent=(sym<<8)|L
    s=1<<L
    j=idx
    while j<size:
      tbl[j]=ent
      j+=s
  # all filled if kraft complete
  return tbl,ml

class Lanes:
  def __init__(self, region, payload_size, lane_lens, lane_starts):
    self.region=region  # bytes payload+index? use payload only for reads
    self.payload=region[:payload_size]
    self.lens=lane_lens  # 8 lens in bytes
    self.starts=lane_starts
    # per-lane bitpos within lane bytes
    self.pos=[0]*8
    # slice lane bytes
    self.lbytes=[]
    for i in range(8):
      s=self.starts[i]; l=self.lens[i]
      self.lbytes.append(self.payload[s:s+l] if s+l<=len(self.payload) else self.payload[s:])
  def avail(self, lane):
    return len(self.lbytes[lane])*8 - self.pos[lane]
  def peek(self, lane, n):
    # LSB-first peek n bits, no advance. fail if beyond.
    if n==0: return 0
    if self.pos[lane]+n > len(self.lbytes[lane])*8:
      raise ValueError(f"lane{lane} overread peek n={n} pos={self.pos[lane]} lenB={len(self.lbytes[lane])}")
    b=self.lbytes[lane]; p=self.pos[lane]; out=0
    for i in range(n):
      bitpos=p+i; byte=bitpos//8; bit=bitpos%8
      out|=((b[byte]>>bit)&1)<<i
    return out
  def consume(self,lane,n):
    self.pos[lane]+=n
  def read(self,lane,n):
    v=self.peek(lane,n); self.consume(lane,n); return v

def decode_huffman_stream(lanes, count, sub_name=""):
  # reads header from lane0 + used + main. returns list of symbols len count.
  # header: 11x3b meta lens from lane0, 32b group bitmap from lane0
  meta_lens=[]
  for _ in range(11):
    meta_lens.append(lanes.read(0,3))
  gb=lanes.read(0,32)
  if gb==0: raise ValueError("group_bitmap zero")
  # build meta table
  mtbl,mml=build_table(meta_lens)
  # used
  pc=bin(gb).count("1")
  used=8*pc
  # decode used lengths round-robin
  packed=[]
  for i in range(used):
    lane=i%8
    # peek mml, lookup
    if lanes.avail(lane)<mml:
      # need at least mml? actually need max? peek mml
      raise ValueError(f"avail lane{lane} {lanes.avail(lane)}<mml{mml}")
    idx=lanes.peek(lane,mml)
    ent=mtbl[idx]
    if ent is None: raise ValueError("meta hole")
    L=ent&0xFF; sym=ent>>8
    lanes.consume(lane,L)
    packed.append(sym)
  # scatter
  lengths=[0]*256
  pi=0
  for g in range(32):
    if (gb>>g)&1:
      for k in range(8):
        lengths[8*g+k]=packed[pi]; pi+=1
  # build main
  tbl,ml=build_table(lengths)
  out=[]
  for i in range(count):
    lane=i%8
    idx=lanes.peek(lane,ml)
    ent=tbl[idx]
    if ent is None: raise ValueError(f"main hole {sub_name} i={i}")
    L=ent&0xFF; sym=ent>>8
    lanes.consume(lane,L)
    out.append(sym)
  return out, {"meta_lens":meta_lens,"gb":gb,"ml":ml,"mml":mml}

def parse_block(data, off, total_len):
  # data: full stream bytes. off: block start. returns dict + next_off or END.
  if off>=len(data): raise ValueError("off past end")
  tag=data[off]
  if tag==0xFF:
    return {"type":"END","off":off}, off+1
  if tag==0x00:
    if off+5>len(data): raise ValueError("raw hdr trunc")
    ds=struct.unpack_from('<I',data,off+1)[0]
    nxt=off+5+ds
    return {"type":"RAW","off":off,"decoded_size":ds,"next":nxt}, nxt
  if tag!=0x01: raise ValueError(f"bad tag {tag:#x} at {off}")
  if off+9>len(data): raise ValueError("comp hdr trunc")
  ds=struct.unpack_from('<I',data,off+1)[0]
  bo=struct.unpack_from('<H',data,off+5)[0]
  fo=struct.unpack_from('<H',data,off+7)[0]
  # constraints C1..C7 light
  rem=len(data)-off
  errs=[]
  if ds==0: errs.append("C2")
  if bo<9: errs.append("C4")
  if bo>fo: errs.append("C5")
  if not (fo<ds): errs.append("C6")
  if not (fo+10<rem or (fo+10==rem-1)):  # allow terminator? C7 strict < rem, need >=1 byte after footer
    # rem includes this block + rest. fo+10 < rem means footer fits + >=1 byte follows.
    # if this is last block before END, rem = fo+10+1 => fo+10<rem true. ok.
    errs.append("C7")
  blk_end=off+fo+10
  if blk_end+1>len(data): errs.append("blk_end past")
  # footer
  f_off=off+fo
  flags,tc,lc,litc,dc=struct.unpack_from('<HHHHH',data,f_off)
  mlit=flags&7; mtok=(flags>>3)&7; mlen=(flags>>6)&7; mdis=(flags>>9)&7; res=(flags>>12)&15
  # counts C8..C12
  if tc==0: errs.append("C8")
  # byte region
  br_start=off+9; br_end=off+bo
  br=data[br_start:br_end] if br_end>=br_start else b""
  # bitstream region
  bs_start=off+bo; bs_end=off+fo
  bs=data[bs_start:bs_end] if bs_end>=bs_start else b""
  info={"type":"COMP","off":off,"decoded_size":ds,"bo":bo,"fo":fo,"next":blk_end,
    "flags":flags,"modes":[mlit,mtok,mlen,mdis],"res":res,
    "counts":[litc,tc,lc,dc],"tc":tc,"lc":lc,"litc":litc,"dc":dc,
    "br_len":len(br),"bs_len":len(bs),"errs":errs}
  # byte-region cursor for RAW/REPEAT
  cursor=0
  tokens=None; tokens_src=""
  # need counts in substream order 0,1,2,3: lit,tok,len,dis
  modes=[mlit,mtok,mlen,mdis]; counts=[litc,tc,lc,dc]
  br_tokens=None
  for si in range(4):
    m=modes[si]; c=counts[si]
    if c==0:
      continue
    if m==0: # RAW
      if cursor+c>len(br):
        info.setdefault("parse_errs",[]).append(f"br overrun si{si} RAW need{c} have{len(br)-cursor}")
        break
      if si==1: br_tokens=list(br[cursor:cursor+c]); tokens_src="RAW"
      cursor+=c
    elif m==1: # REPEAT
      if cursor+1>len(br):
        info.setdefault("parse_errs",[]).append(f"br overrun si{si} REPEAT")
        break
      if si==1: br_tokens=[br[cursor]]*c; tokens_src="REPEAT"
      cursor+=1
    elif m==2: # HUFFMAN
      pass
    else:
      info.setdefault("parse_errs",[]).append(f"bad mode si{si}={m}")
  if br_tokens is not None:
    tokens=br_tokens; tokens_src=tokens_src
  info["br_cursor_end"]=cursor
  # bitstream layout parse (if any HUFFMAN or bs non-empty)
  lanes=None; lane_info=None
  if len(bs)>0:
    try:
      ib=bs[-1]>>3
      info["index_bits"]=ib
      if not (1<=ib<=23):
        info.setdefault("parse_errs",[]).append(f"index_bits {ib} OOR")
      else:
        isize=max(4,(7*ib+12)//8)
        info["index_size"]=isize
        if len(bs)<=isize:
          info.setdefault("parse_errs",[]).append("bs<=isize")
        else:
          ps=len(bs)-isize
          info["payload_size"]=ps
          # unpack 7 fields LSB-first
          idx_bytes=bs[ps:]
          # bit array LSB-first
          fields=[]
          for i in range(7):
            bit=i*ib; byte=bit//8; sh=bit%8
            # load u32le at ps+(bit//8)? spec S3.3.f: load u32le at payload_size+(i*ib)/8, shr, mask.
            # our idx_bytes offset = bit//8
            # need 4 bytes avail in region? check.
            offb=bit//8
            # load from bs at ps+offb
            if ps+offb+4>len(bs):
              # fallback: bit-by-bit
              v=0
              for k in range(ib):
                bpos=bit+k; by=bpos//8; bi=bpos%8
                if by>=len(idx_bytes): raise ValueError("idx bit OOB")
                v|=((idx_bytes[by]>>bi)&1)<<k
              fields.append(v)
            else:
              w=struct.unpack_from('<I',bs,ps+offb)[0]
              v=(w>>sh)&((1<<ib)-1 if ib<32 else 0xFFFFFFFF)
              fields.append(v)
          info["lane_lens7"]=fields
          s=sum(fields)
          l7=ps-s
          info["lane7"]=l7
          lens=fields+[l7]
          info["lane_lens"]=lens
          if l7<0 or any(x<0 for x in lens):
            info.setdefault("parse_errs",[]).append(f"neg lane len {lens}")
          else:
            starts=[]; acc=0
            for L in lens:
              starts.append(acc); acc+=L
            info["lane_starts"]=starts
            # build Lanes object for HUFFMAN decode
            try:
              lanes=Lanes(bs,ps,lens,starts)
              lane_info="ok"
            except Exception as e:
              info.setdefault("parse_errs",[]).append(f"lanes init {e}")
    except Exception as e:
      info.setdefault("parse_errs",[]).append(f"bs parse {e}")
  else:
    info["index_bits"]=None
    # if any HUFFMAN with empty bs -> error
    if any(m==2 for m in modes):
      info.setdefault("parse_errs",[]).append("HUFFMAN with empty bs")
  # HUFFMAN decode for tokens (and literals if needed to advance)
  huff_tokens=None; huff_detail={}
  need_huff=[(modes[i]==2) for i in range(4)]
  if modes[1]==2:
    # need lanes
    if lanes is None:
      info.setdefault("parse_errs",[]).append("tokens HUFFMAN but no lanes")
    else:
      try:
        # decode in order 0,1 (lit then tok). if lit HUFFMAN, decode it first (advance).
        if need_huff[0]:
          lit_syms,det0=decode_huffman_stream(lanes,counts[0],"lit")
          huff_detail["lit"]=det0
        # tokens
        tok_syms,det1=decode_huffman_stream(lanes,counts[1],"tok")
        huff_detail["tok"]=det1
        huff_tokens=tok_syms
        tokens=tok_syms; tokens_src="HUFFMAN"
      except Exception as e:
        info.setdefault("parse_errs",[]).append(f"huff tok fail {e}")
        import traceback; huff_detail["exc"]=traceback.format_exc()[:2000]
  elif modes[1] in (0,1):
    # already have tokens from br
    pass
  else:
    info.setdefault("parse_errs",[]).append(f"tok bad mode {modes[1]}")
  info["tokens_src"]=tokens_src
  info["tokens"]=tokens
  info["huff_detail"]=huff_detail
  if tokens is not None:
    rc=sum(1 for t in tokens if t in REP3_SET)
    info["rep3_count"]=rc
    # positions of rep3
    info["rep3_pos"]=[i for i,t in enumerate(tokens) if t in REP3_SET][:32]
    # token value histogram for rep classes? count new_dist==0 rep0..3
    # rep class counts: new_dist==1 vs rep0..3
    c_new=sum(1 for t in tokens if (t>>5)&1)
    c_r=[0,0,0,0]
    for t in tokens:
      if ((t>>5)&1)==0:
        ri=(t>>3)&3; c_r[ri]+=1
    info["rep_hist"]={"new":c_new,"r0":c_r[0],"r1":c_r[1],"r2":c_r[2],"r3":c_r[3]}
  else:
    info["rep3_count"]=None
  return info, blk_end

def parse_stream(path):
  data=open(path,"rb").read()
  off=0; blocks=[]; total_ds=0
  while True:
    if off>=len(data):
      return {"ok":False,"err":"no END, ran off","blocks":blocks}
    if data[off]==0xFF:
      blocks.append({"type":"END","off":off})
      # check trailing
      trail=len(data)-(off+1)
      ok=(trail==0)
      return {"ok":ok,"trail":trail,"blocks":blocks,"total_ds":total_ds,"len":len(data)}
    info,nxt=parse_block(data,off,len(data))
    blocks.append(info)
    if info["type"]=="RAW": total_ds+=info["decoded_size"]
    elif info["type"]=="COMP": total_ds+=info["decoded_size"]
    off=nxt
    if off>len(data):
      return {"ok":False,"err":"walk past end","blocks":blocks}

if __name__=="__main__":
  import glob, json
  paths=sorted(glob.glob("cells/*.enc")) if len(sys.argv)==1 else sys.argv[1:]
  tot_rep3=0; tot_tok=0
  for p in paths:
    try:
      r=parse_stream(p)
    except Exception as e:
      print(f"{p} EXC {e}"); continue
    nblk=len([b for b in r["blocks"] if b.get("type")=="COMP"])
    nraw=len([b for b in r["blocks"] if b.get("type")=="RAW"])
    rep3=sum((b.get("rep3_count") or 0) for b in r["blocks"] if b.get("type")=="COMP")
    toks=sum(len(b.get("tokens") or []) for b in r["blocks"] if b.get("type")=="COMP" and b.get("tokens") is not None)
    tok_none=sum(1 for b in r["blocks"] if b.get("type")=="COMP" and b.get("tokens") is None)
    tot_rep3+=rep3; tot_tok+=toks
    print(f"{p} ok={r['ok']} comp={nblk} raw={nraw} toks={toks} rep3={rep3} tok_none={tok_none} total_ds={r.get('total_ds')} len={r.get('len')}")
    for b in r["blocks"]:
      if b.get("type")=="COMP":
        print(f"  off={b['off']} ds={b['decoded_size']} flags={b['flags']:04x} modes={b['modes']} counts={b['counts']} src={b.get('tokens_src')} rep3={b.get('rep3_count')} hist={b.get('rep_hist')} errs={b.get('errs')} perr={b.get('parse_errs')}")
        if b.get("rep3_count"):
          print(f"    rep3_pos={b.get('rep3_pos')} toks_hex={' '.join(f'{x:02x}' for x in (b['tokens'][:64] if b['tokens'] else []))}")
  print(f"TOTAL rep3={tot_rep3} toks={tot_tok}")
