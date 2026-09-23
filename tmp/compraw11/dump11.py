#!/usr/bin/env python3
# dump11.py — byte_region breakdown for compraw11 cells. Own parse, 02 PartA only.
import struct, os
BASE="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw11"
WORK=os.path.join(BASE,"work")
def parse_one(lz_path):
    d=open(lz_path,"rb").read()
    assert d[0]==0x01, f"not COMP {d[0]:02x}"
    dec=struct.unpack_from('<I',d,1)[0]
    bo=struct.unpack_from('<H',d,5)[0]
    fo=struct.unpack_from('<H',d,7)[0]
    flags,tc,lc,lic,dc=struct.unpack_from('<HHHHH',d,fo)
    br=d[9:bo]
    return {"dec":dec,"bo":bo,"fo":fo,"flags":flags,"tok":tc,"len":lc,"lit":lic,"dist":dc,"br":br,"raw":d}

def dump_cell(name):
    lz=os.path.join(WORK,name+".lz")
    bi=os.path.join(WORK,name+".bin")
    inp=open(bi,"rb").read()
    p=parse_one(lz)
    br=p["br"]
    lic,tc,lc=p["lit"],p["tok"],p["len"]
    lits=br[0:lic]
    toks=br[lic:lic+tc]
    lens=br[lic+tc:lic+tc+lc]
    print(f"=== {name} dec={p['dec']} tok={tc} len={lc} lit={lic} dist={p['dist']} flags={p['flags']:04x} br={len(br)}")
    print(f"  toks: {' '.join(f'{b:02x}' for b in toks)}")
    # decode token fields (new_dist=0 expected)
    for i,b in enumerate(toks):
        lit_short=(b>>6)&3; nd=(b>>5)&1
        if nd==0:
            rep=(b>>3)&3; ls=b&7
            print(f"    tok{i} {b:02x} lit_short={lit_short} nd=0 rep={rep} len_short={ls}")
        else:
            ls=b&31
            print(f"    tok{i} {b:02x} lit_short={lit_short} nd=1 len_short={ls}")
    print(f"  lens({len(lens)}): {' '.join(f'{b:02x}' for b in lens)}")
    print(f"  lits head16: {' '.join(f'{b:02x}' for b in lits[:16])}")
    print(f"  lits tail16: {' '.join(f'{b:02x}' for b in lits[-16:])}")
    # map lits to input: find island run in lits? island is 0x41*S, sea random.
    # count 0x41 in lits
    c41=sum(1 for b in lits if b==0x41)
    print(f"  lit 0x41 count={c41} (S=40 island, sea bg ~{lic//256})")
    # first bytes vs input head
    print(f"  inp head16: {' '.join(f'{b:02x}' for b in inp[:16])}")
    # check lits prefix == inp prefix?
    # lits should start with inp[0]? first-byte rule
    match_head=sum(1 for a,b in zip(lits, inp) if a==b)
    print(f"  lits==inp head run: first diff at? lits len {len(lits)} inp len {len(inp)}")
    # find first diff
    nd=min(len(lits),len(inp))
    fd=None
    for i in range(nd):
        if lits[i]!=inp[i]:
            fd=i; break
    print(f"    first_diff={fd} (None=all match up to {nd})")
    if fd is not None:
        print(f"    lits[{fd}:{fd+16}]= {' '.join(f'{b:02x}' for b in lits[fd:fd+16])}")
        print(f"    inp [{fd}:{fd+16}]= {' '.join(f'{b:02x}' for b in inp[fd:fd+16])}")
    return p,lits,toks,lens,inp

if __name__=="__main__":
    import sys
    names=sys.argv[1:] or ["a_P250","a_P750","a_P1500","a_P2500","a_P5000"]
    for n in names:
        try:
            dump_cell(n)
        except Exception as e:
            print(f"{n} FAIL {e}")
