#!/usr/bin/env python3
"""craft_rep.py — hand-craft blocks with rep1/2/3 tokens, test Apple decoder.
Setup 4x new (D2,4,6,8) + test rep. All RAW, no suffix, bitstream empty.
"""
import subprocess, struct
H="./repslots_probe"
def build_block(lit_bytes, tok_bytes, dist_syms, ds):
    # all RAW, len 0
    assert len(lit_bytes)>=1
    tc=len(tok_bytes); lc=0; litc=len(lit_bytes); dc=len(dist_syms)
    flags=0x0000
    bytereg=lit_bytes+tok_bytes+b""+bytes(dist_syms)
    bo=9+len(bytereg); fo=bo  # empty bitstream
    hdr=struct.pack('<B I H H', 0x01, ds, bo, fo)
    footer=struct.pack('<H H H H H', flags, tc, lc, litc, dc)
    block=hdr+bytereg+footer
    assert len(block)==fo+10
    stream=block+b"\xFF"
    return stream, {"bo":bo,"fo":fo,"tc":tc,"lc":lc,"litc":litc,"dc":dc}

def replay_expected(lit_bytes, tok_list, dist_vals):
    """tok_list: list of (lit_run, new(bool), rep_or_None, match_len). dist_vals for new in order.
    returns expected output bytes."""
    out=bytearray()
    out.append(lit_bytes[0])
    lit_cur=1
    dist_cur=0
    recent=[1,1,1,1]
    for (lr,new,rep,mlen) in tok_list:
        # literals
        for k in range(lr):
            out.append(lit_bytes[lit_cur]); lit_cur+=1
        # match
        if new:
            D=dist_vals[dist_cur]; dist_cur+=1
            sel=4
        else:
            D=recent[rep]; sel=rep
        # copy
        for k in range(mlen):
            out.append(out[len(out)-D])
        # update recent
        d=D if new else recent[sel]
        for j in range(min(sel,3),0,-1): recent[j]=recent[j-1]
        recent[0]=d
    return bytes(out), recent

def test_rep(rep_slot):
    # setup toks: 4x (lit2, new, L4)
    # test tok: (lit0, rep, L4)
    toks=[(2,True,None,4),(2,True,None,4),(2,True,None,4),(2,True,None,4),(0,False,rep_slot,4)]
    dist_vals=[2,4,6,8]  # for 4 setup news
    # dist syms: D1..8 => sym = D-1 (sb0, low3=D-1)
    dist_syms=[d-1 for d in dist_vals]
    # lit bytes: need 1+8=9 bytes. Use distinct 0xA0..
    lit_bytes=bytes([0xA0+i for i in range(9)])
    # token bytes: setup 0xA2 each (lit2 new L4), test rep
    # setup: lit_short2 (10), new1, len2 (00010) => 0xA2
    setup_tok=0xA2
    if rep_slot==1: test_tok=0x0A
    elif rep_slot==2: test_tok=0x12
    elif rep_slot==3: test_tok=0x1A
    else: raise ValueError
    tok_bytes=bytes([setup_tok]*4+[test_tok])
    exp, end_recent = replay_expected(lit_bytes, toks, dist_vals)
    ds=len(exp)
    print(f"\n=== rep{rep_slot} test_tok=0x{test_tok:02x} ===")
    print(f"  lit={lit_bytes.hex(' ')} toks={tok_bytes.hex(' ')} dist_syms={bytes(dist_syms).hex(' ')} dist_vals={dist_vals}")
    print(f"  exp len={ds} hex={exp.hex(' ')}")
    print(f"  end_recent={end_recent}")
    stream,info=build_block(lit_bytes, tok_bytes, dist_syms, ds)
    print(f"  block bo={info['bo']} fo={info['fo']} len={len(stream)} stream={stream.hex(' ')}")
    # write + decode
    tag=f"CRAFT_R{rep_slot}"
    open(f"in_{tag}.bin",'wb').write(stream)
    # decode with capacity ds
    r=subprocess.run([H,"decode","0xE05",f"in_{tag}.bin",f"dec_{tag}.bin",str(ds)],capture_output=True,text=True)
    print(f"  decode stderr: {r.stderr.strip()}")
    print(f"  decode stdout: {r.stdout.strip().splitlines()[0] if r.stdout.strip() else ''}")
    try:
        dec=open(f"dec_{tag}.bin",'rb').read()
    except: dec=b""
    print(f"  dec len={len(dec)} match={dec==exp}")
    if dec!=exp:
        print(f"  dec hex={dec.hex(' ')[:200]}")
        print(f"  exp hex={exp.hex(' ')[:200]}")
        # also try with larger capacity (to see if truncated/overrun?)
        r2=subprocess.run([H,"decode","0xE05",f"in_{tag}.bin",f"dec_{tag}_big.bin",str(ds+16)],capture_output=True,text=True)
        print(f"  big-cap decode: {r2.stderr.strip()}")
    else:
        print(f"  ACCEPT rep{rep_slot} L4")
    return dec==exp

for r in [1,2,3]:
    test_rep(r)
