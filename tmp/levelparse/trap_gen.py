#!/usr/bin/env python3
"""Trap generator + level comparator. OWN code."""
import os, subprocess, sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/levelparse")
from parse_raw import walk_stream, parse_comp_block, replay_stream, fmt_events
import random

SCRATCH="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/levelparse"
ENC_PROBE=f"{SCRATCH}/enc_probe"

def encode(data: bytes, sel_hex: str):
    inp=f"{SCRATCH}/inputs/_tmp_trap.bin"
    out=f"{SCRATCH}/enc/_tmp_trap_{sel_hex}.bin"
    open(inp,"wb").write(data)
    r=subprocess.run([ENC_PROBE, sel_hex, inp, out], capture_output=True, text=True)
    if r.returncode!=0:
        raise RuntimeError(r.stderr)
    enc=open(out,"rb").read()
    return enc, r.stdout

def parse_all_raw(enc):
    """Returns replay info or None if HUFFMAN present."""
    try:
        info=replay_stream(enc, require_bs0=False)
    except Exception as e:
        return None, f"EXC {e}"
    # check all COMP blocks replay_ok and no HUFFMAN
    for b in info["blocks"]:
        if b["type"]=="COMP":
            if not b.get("replay_ok"):
                return None, f"block replay fail: {b.get('replay_msg')}"
    return info, "ok"

def summarize(info):
    """List of (lit_run,mlen,dist,new,rep,trunc) per token per block, excluding final trunc-match==2 terminator? Keep all."""
    out=[]
    for b in info["blocks"]:
        if b["type"]!="COMP": continue
        for ev in b.get("events",[]):
            out.append((ev["lit_run"],ev["mlen"],ev["dist"],ev["new_dist"],ev["rep_idx"],ev.get("trunc_match",0),ev["tok"]))
    return out

def compare(data, label=""):
    enc1,_=encode(data,"e01")
    enc5,_=encode(data,"e05")
    enc9,_=encode(data,"e09")
    i1,m1=parse_all_raw(enc1)
    i5,m5=parse_all_raw(enc5)
    i9,m9=parse_all_raw(enc9)
    print(f"=== {label} len={len(data)} enc1={len(enc1)} enc5={len(enc5)} enc9={len(enc9)} ===")
    if i1 is None: print(f"  L1 parse fail: {m1}"); return None
    if i5 is None: print(f"  L5 parse fail: {m5}"); return None
    if i9 is None: print(f"  L9 parse fail: {m9}"); return None
    s1=summarize(i1); s5=summarize(i5); s9=summarize(i9)
    print(f"  L1: {s1}")
    print(f"  L5: {s5}")
    print(f"  L9: {s9}")
    # also footer modes
    for nm,info in [("L1",i1),("L5",i5),("L9",i9)]:
        for b in info["blocks"]:
            if b["type"]=="COMP":
                print(f"    {nm} COMP dec={b['dec_size']} tc={b['tc']} lc={b['lc']} litc={b['litc']} dc={b['dc']} m={b['mL']}{b['mT']}{b['mN']}{b['mD']} bs={b['bs_len']} dists={b.get('distances')}")
    # verify
    for nm,info in [("L1",i1),("L5",i5),("L9",i9)]:
        if info["out"]!=data:
            print(f"  !! {nm} replay mismatch out={len(info['out'])}")
    return (s1,s5,s9,i1,i5,i9)

if __name__=="__main__":
    # manual trap 1: X + pattern
    random.seed(0)
    # prefix random 300
    prefix=bytes(random.randrange(256) for _ in range(300))
    # pattern 60 bytes random but fixed
    pattern=bytes(random.randrange(256) for _ in range(60))
    # ensure pattern distinct from prefix? ignore for now
    X=b"\xAA"
    # F far: X + first 9 of pattern (X + 8? need 9 total at p)
    F=X+pattern[:8]  # 9 bytes: X + 8 pattern bytes
    # N near: full pattern 60
    N=pattern
    # gaps random 20 each
    gap1=bytes(random.randrange(256) for _ in range(20))
    gap2=bytes(random.randrange(256) for _ in range(20))
    # T trap: X + pattern (60+1=61)
    T=X+pattern
    # suffix random 30 to ensure block end + terminator handling
    suffix=bytes(random.randrange(256) for _ in range(30))
    data=prefix+F+gap1+N+gap2+T+suffix
    print(f"prefix={len(prefix)} F={len(F)} gap1=20 N={len(N)} gap2=20 T={len(T)} suffix=30 total={len(data)}")
    print(f"F={F.hex(' ')}")
    print(f"pattern[:16]={pattern[:16].hex(' ')}")
    print(f"T[:16]={T[:16].hex(' ')}")
    compare(data,"trap1-basic")
