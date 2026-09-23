#!/usr/bin/env python3
"""run_round3.py — over-small, max10/9, sparse groups, tokens-HUFFMAN."""
import sys, os, subprocess, struct
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/huffmin")
from build_block import *
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/huffmin"
MUT=f"{D}/mut"; LOG=f"{D}/logs"; PROBE=f"{D}/huffmin_probe"
def L(*pairs):
    a=[0]*256
    for s,l in pairs: a[s]=l
    return a
def run(name, stream):
    p=f"{MUT}/{name}.lz"; open(p,"wb").write(stream)
    r=subprocess.run([PROBE,p,"1048576"],capture_output=True,text=True)
    open(f"{LOG}/{name}.log","w").write("STDOUT:\n"+r.stdout+"\nSTDERR:\n"+r.stderr+"\n")
    ret=wc=None; walk=pref=None
    for line in r.stdout.splitlines():
        if line.startswith("file="):
            for tok in line.split():
                if tok.startswith("ret="): ret=int(tok[4:])
                if tok.startswith("walkclean="): wc=int(tok[10:])
        elif line.startswith("walk="): walk=line[5:]
        elif line.startswith("prefix_hex"): pref=line
    return ret,wc,walk,pref

# over k3 [1,1,1] 1536
lit=bytes(([0x41,0x42,0x43]*7)[:20])
lens=L((0x41,1),(0x42,1),(0x43,1))
s,i=build_block(100,lit,lens,0xC7,bytes([16,71]))
ret,wc,walk,pref=run("e_over_k3",s)
print(f"e_over_k3 [1,1,1] kraft{kraft_sum_1024(lens)} ret={ret} wc={wc} walk={walk}")

# max10: 11 syms [1..10,10]
syms=list(range(0x40,0x4B))
lens10=L(*[(s,l) for s,l in zip(syms,[1,2,3,4,5,6,7,8,9,10,10])])
print("max10 kraft",kraft_sum_1024(lens10))
lit22=bytes((syms*2)[:22])
s,i=build_block(100,lit22,lens10,0xC7,bytes([18,69]))
ret,wc,walk,pref=run("e_max10",s)
print(f"e_max10 k11 max10 kraft{kraft_sum_1024(lens10)} ret={ret} wc={wc} walk={walk} ib={i['ib']} lanes={i['lane_lens']}")
print(" ",pref)
# max9 control: 10 syms [1..9,9]
syms9=list(range(0x40,0x4A))
lens9=L(*[(s,l) for s,l in zip(syms9,[1,2,3,4,5,6,7,8,9,9])])
print("max9 kraft",kraft_sum_1024(lens9))
lit20b=bytes((syms9*2)[:20])
s,i=build_block(100,lit20b,lens9,0xC7,bytes([16,71]))
ret,wc,walk,pref=run("e_max9",s)
print(f"e_max9 k10 max9 kraft{kraft_sum_1024(lens9)} ret={ret} wc={wc} walk={walk} ib={i['ib']}")
print(" ",pref)

# sparse groups: 0x00 and 0xFF [1,1]
litSF=bytes([0x00,0xFF]*10)
lensSF=L((0x00,1),(0xFF,1))
s,i=build_block(100,litSF,lensSF,0xC7,bytes([16,71]))
ret,wc,walk,pref=run("e_sparse",s)
print(f"e_sparse 0x00/0xFF kraft{kraft_sum_1024(lensSF)} ret={ret} wc={wc} walk={walk} gbits={hex(i['hinfo']['gbits'])} used_len={len(i['hinfo']['used'])}")
print(" ",pref)

# tokens-HUFFMAN count1: literals RAW 20, tokens HUFFMAN 1 token
def build_tok_huff(tok_payload, tok_lengths, lit_raw, length_bytes, ds=100, force_gbits=None):
    # byte_region: lit RAW + tok HUFF 0 + len RAW
    byte_region=bytes(lit_raw)+bytes(length_bytes)
    lw=LaneWriter()
    if force_gbits is None:
        h=encode_huffman_substream(lw,tok_lengths,list(tok_payload))
    else:
        h=encode_huffman_substream_with_bitmap(lw,tok_lengths,list(tok_payload),force_gbits)
    lanes=lw.flush()
    region,ib,isz,pay=build_bitstream_region(lanes)
    bo=9+len(byte_region); fo=bo+len(region)
    flags=0|(2<<3)|0<<6|0<<9  # lit RAW, tok HUFF, len RAW, dist RAW
    hdr=struct.pack("<B I H H",0x01,ds,bo,fo)
    footer=struct.pack("<H H H H H",flags,len(tok_payload),len(length_bytes),len(lit_raw),0)
    block=hdr+byte_region+region+footer
    return block+b"\xFF",{"bo":bo,"fo":fo,"ib":ib,"isz":isz,"pay":pay,"lanes":[len(b) for b in lanes],"h":h}

lit_raw=bytes([0x41,0x42]*10)
# valid: tok table [1,1] for 0xC7 + dummy 0x00, payload [0xC7]
s,ti=build_tok_huff([0xC7],L((0xC7,1),(0x00,1)),lit_raw,bytes([16,71]))
ret,wc,walk,pref=run("e_tok_valid",s)
print(f"e_tok_valid tokHUFF k2 pay1 kraft1024 ret={ret} wc={wc} walk={walk}")
print(" ",pref)
# invalid k1: tok table [1] only 0xC7
s,ti=build_tok_huff([0xC7],L((0xC7,1)),lit_raw,bytes([16,71]))
ret,wc,walk,pref=run("e_tok_k1",s)
print(f"e_tok_k1 tokHUFF k1 kraft512 ret={ret} wc={wc} walk={walk}")
