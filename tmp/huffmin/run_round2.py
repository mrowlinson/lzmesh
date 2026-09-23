#!/usr/bin/env python3
"""run_round2.py — huffmin (c) dummy + small-count + meta-zero. Terse."""
import sys, os, subprocess
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/huffmin")
from build_block import *
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/huffmin"
MUT=f"{D}/mut"; LOG=f"{D}/logs"; PROBE=f"{D}/huffmin_probe"
os.makedirs(MUT,exist_ok=True); os.makedirs(LOG,exist_ok=True)
def L(*pairs):
    a=[0]*256
    for s,l in pairs: a[s]=l
    return a
def run(name, stream, dstcap=1048576):
    p=f"{MUT}/{name}.lz"; open(p,"wb").write(stream)
    r=subprocess.run([PROBE,p,str(dstcap)],capture_output=True,text=True)
    open(f"{LOG}/{name}.log","w").write("STDOUT:\n"+r.stdout+"\nSTDERR:\n"+r.stderr+"\n")
    ret=wc=None; walk=pref=src=None; srclen=0
    for line in r.stdout.splitlines():
        if line.startswith("file="):
            for tok in line.split():
                if tok.startswith("ret="): ret=int(tok[4:])
                if tok.startswith("walkclean="): wc=int(tok[10:])
                if tok.startswith("srclen="): srclen=int(tok[7:])
        elif line.startswith("walk="): walk=line[5:]
        elif line.startswith("prefix_hex"): pref=line
        elif line.startswith("src_hex="): src=line[8:]
    return {"name":name,"ret":ret,"wc":wc,"walk":walk,"pref":pref,"src":src,"srclen":srclen}
def check_output(name, lit, ds):
    # expected = lit + last*(ds-len(lit))
    exp = bytes(lit) + bytes([lit[-1]])*(ds-len(lit))
    # read probe full? prefix only 64; need full via decode file? use probe with --hex big
    p=f"{MUT}/{name}.lz"
    r=subprocess.run([PROBE,p,"1048576","--hex","200"],capture_output=True,text=True)
    full=None
    for line in r.stdout.splitlines():
        if line.startswith("full_hex="): full=bytes.fromhex(line[9:])
    if full is None:
        return "no-full"
    return "MATCH" if full==exp else f"MISMATCH exp{exp[:32].hex()}... got{full[:32].hex()}..."

# c dummy: table k2, payload k1
lit=bytes([0x41]*20); lens=L((0x41,1),(0x40,1))
s,i=build_block(100,lit,lens,0xC7,bytes([16,71]))
r=run("c_k1_dummy2",s); print(f"c_k1_dummy2 tablek2 payk1 kraft{kraft_sum_1024(lens)} ret={r['ret']} wc={r['wc']} walk={r['walk']}"); print(" ",r['pref'],"out:",check_output("c_k1_dummy2",lit,100))
# c dummy k4
lens=L((0x40,2),(0x41,2),(0x42,2),(0x43,2))
s,i=build_block(100,lit,lens,0xC7,bytes([16,71]))
r=run("c_k1_dummy4",s); print(f"c_k1_dummy4 tablek4 payk1 kraft{kraft_sum_1024(lens)} ret={r['ret']} wc={r['wc']} walk={r['walk']}"); print(" ",r['pref'],"out:",check_output("c_k1_dummy4",lit,100))
# small count 5 valid
lit5=bytes([0x41,0x42,0x41,0x42,0x41])
lens=L((0x41,1),(0x42,1))
s,i=build_block(100,lit5,lens,0xC7,bytes([1,86]))
r=run("c_count5_valid",s); print(f"c_count5_valid lit5 kraft1024 ret={r['ret']} wc={r['wc']} walk={r['walk']}"); print(" ",r['pref'],"out:",check_output("c_count5_valid",lit5,100))
# count 1 valid table
lit1=bytes([0x41])
s,i=build_block(100,lit1,lens,0x07,bytes([90]))
r=run("c_count1_valid",s); print(f"c_count1_valid lit1 tok07 kraft1024 ret={r['ret']} wc={r['wc']} walk={r['walk']} fo={i['fo']} bo={i['bo']}"); print(" ",r['pref'],"out:",check_output("c_count1_valid",lit1,100))
# count 1 invalid table k1
s,i=build_block(100,lit1,L((0x41,1)),0x07,bytes([90]))
r=run("c_count1_k1",s); print(f"c_count1_k1 lit1 k1 kraft512 ret={r['ret']} wc={r['wc']} walk={r['walk']}")
# meta-zero forced: build manually
def build_meta_zero():
    lit=bytes([0x41,0x42]*10)
    lengths=L((0x41,1),(0x42,1))
    # manual lanes: meta 11x0 (3b each) + bitmap, then used/meta codes? meta all-zero has no codes -> cannot encode used.
    # Write header bits (33 zero + bitmap), then dummy bits for used+payload to keep framing.
    lw=LaneWriter()
    for _ in range(11): lw.write(0,0,3)
    gbits=1<<8
    lw.write(0,gbits,32)
    # dummy: used 8 syms + 20 payload syms, 1 bit each round-robin
    for j in range(8): lw.write(j%8,0,1)
    for j in range(20): lw.write(j%8,0,1)
    lanes=lw.flush()
    region,ib,isz,pay=build_bitstream_region(lanes)
    import struct
    byte_region=bytes([0xC7])+bytes([16,71])
    bo=9+len(byte_region); fo=bo+len(region)
    flags=2|1<<3
    hdr=struct.pack("<B I H H",0x01,100,bo,fo)
    footer=struct.pack("<H H H H H",flags,1,2,20,0)
    block=hdr+byte_region+region+footer
    return block+b"\xFF",(bo,fo,ib,isz,pay,[len(b) for b in lanes])
s,meta=build_meta_zero()
r=run("d_meta_allzero",s); print(f"d_meta_allzero meta0 ret={r['ret']} wc={r['wc']} walk={r['walk']} meta={meta}")
# bitmap0 with non-zero lens (forced)
s,i=build_block(100,bytes([0x41,0x42]*10),L((0x41,1),(0x42,1)),0xC7,bytes([16,71]),force_gbits=0)
r=run("d_bitmap0_nonzero",s); print(f"d_bitmap0_nonzero forced0 lensK2 ret={r['ret']} wc={r['wc']} walk={r['walk']}")
# REPEAT baseline (no HUFFMAN) for contrast: lit REPEAT count20? need lit_mode=1
s,i=build_block(100,bytes([0x41]*20),None,0xC7,bytes([16,71]),lit_mode=1)
# build_block lit_mode=1 expects lit_payload[0] repeated? our builder: lit_br single byte, lit_count=len(payload)=20. Good.
r=run("c_repeat_baseline",s); print(f"c_repeat_baseline REPEAT lit20 ret={r['ret']} wc={r['wc']} walk={r['walk']}"); print(" ",r['pref'])
