#!/usr/bin/env python3
"""run_mutations.py — huffmin grid (a)-(d). Terse. Depth max."""
import sys, os, subprocess, struct
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/huffmin")
from build_block import build_block, kraft_sum_1024, LaneWriter, build_bitstream_region, encode_huffman_substream_with_bitmap, canonical_codes

D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/huffmin"
MUT = f"{D}/mut"
LOG = f"{D}/logs"
os.makedirs(MUT, exist_ok=True)
os.makedirs(LOG, exist_ok=True)
PROBE = f"{D}/huffmin_probe"

def L(*pairs):
    a=[0]*256
    for s,l in pairs: a[s]=l
    return a

def run(name, stream, dstcap=1048576):
    p=f"{MUT}/{name}.lz"
    open(p,"wb").write(stream)
    r=subprocess.run([PROBE,p,str(dstcap)],capture_output=True,text=True)
    open(f"{LOG}/{name}.log","w").write("STDOUT:\n"+r.stdout+"\nSTDERR:\n"+r.stderr+"\n")
    # parse ret, walkclean, fnv, prefix
    ret=None; wc=None; fnv=None; pref=None; walk=None; src=None
    for line in r.stdout.splitlines():
        if line.startswith("file="):
            # file=.. srclen=.. dstcap=.. ret=.. walkclean=..
            for tok in line.split():
                if tok.startswith("ret="): ret=int(tok[4:])
                if tok.startswith("walkclean="): wc=int(tok[10:])
                if tok.startswith("srclen="): srclen=int(tok[7:])
        elif line.startswith("walk="): walk=line[5:]
        elif line.startswith("fnv1a64="): fnv=line[9:]
        elif line.startswith("prefix_hex"): pref=line
        elif line.startswith("full_hex="): full=line[9:]
        elif line.startswith("src_hex="): src=line[8:]
    return {"name":name,"ret":ret,"wc":wc,"fnv":fnv,"pref":pref,"walk":walk,"src":src,"srclen":srclen}

def std_block(lit, lengths, ds=100, tok=0xC7, lens=bytes([16,71]), **kw):
    s,i=build_block(ds,lit,lengths,tok,lens,**kw)
    return s,i

results=[]
def add(name, lit, lengths, expect, note="", **kw):
    s,i=std_block(lit,lengths,**kw)
    r=run(name,s)
    r["expect"]=expect; r["note"]=note; r["info"]=i
    r["kraft"]=kraft_sum_1024(lengths)
    r["k"]=sum(1 for x in lengths if x)
    r["minlen"]=min([x for x in lengths if x],default=0)
    r["maxlen"]=max(lengths)
    results.append(r)
    print(f"{name} k={r['k']} min={r['minlen']} max={r['maxlen']} kraft={r['kraft']} ret={r['ret']} wc={r['wc']} expect={expect} :: {note}")
    print(f"  walk={r['walk']}")
    print(f"  {r['pref']}")
    return r

print("=== (a) k small x min ===")
# k=1
add("a_k1_min1", bytes([0x41]*20), L((0x41,1)), "REJECT", "k1 len1 kraft512")
add("a_k1_min2", bytes([0x41]*20), L((0x41,2)), "REJECT", "k1 len2 kraft256")
add("a_k1_min3", bytes([0x41]*20), L((0x41,3)), "REJECT", "k1 len3 kraft128")
# k=2
add("a_k2_min1_valid", bytes([0x41,0x42]*10), L((0x41,1),(0x42,1)), "ACCEPT", "k2 [1,1] kraft1024")
add("a_k2_min1_invalid", bytes([0x41,0x42]*10), L((0x41,1),(0x42,2)), "REJECT", "k2 [1,2] kraft768 min1 but incomplete")
add("a_k2_min2", bytes([0x41,0x42]*10), L((0x41,2),(0x42,2)), "REJECT", "k2 [2,2] kraft512")
add("a_k2_min3", bytes([0x41,0x42]*10), L((0x41,3),(0x42,3)), "REJECT", "k2 [3,3] kraft256")
# k=3
add("a_k3_min1_valid", bytes(([0x41,0x42,0x43]*7)[:20]), L((0x41,1),(0x42,2),(0x43,2)), "ACCEPT", "k3 [1,2,2] kraft1024")
add("a_k3_min1_invalid", bytes(([0x41,0x42,0x43]*7)[:20]), L((0x41,1),(0x42,3),(0x43,3)), "REJECT", "k3 [1,3,3] kraft768")
add("a_k3_min2", bytes(([0x41,0x42,0x43]*7)[:20]), L((0x41,2),(0x42,2),(0x43,2)), "REJECT", "k3 [2,2,2] kraft768")
add("a_k3_min3", bytes(([0x41,0x42,0x43]*7)[:20]), L((0x41,3),(0x42,3),(0x43,3)), "REJECT", "k3 [3,3,3] kraft384")

print("=== (b) min sweep k fixed ===")
# k=4
add("b_k4_min1", bytes(([0x41,0x42,0x43,0x44]*5)), L((0x41,1),(0x42,2),(0x43,3),(0x44,3)), "ACCEPT", "k4 [1,2,3,3] kraft1024 min1")
add("b_k4_min2", bytes(([0x41,0x42,0x43,0x44]*5)), L((0x41,2),(0x42,2),(0x43,2),(0x44,2)), "ACCEPT", "k4 [2,2,2,2] kraft1024 min2 ACCEPT proves min2 ok")
add("b_k4_min3_invalid", bytes(([0x41,0x42,0x43,0x44]*5)), L((0x41,3),(0x42,3),(0x43,3),(0x44,3)), "REJECT", "k4 [3,3,3,3] kraft512")
# k=8 min3 valid
lit8=bytes(([0x40,0x41,0x42,0x43,0x44,0x45,0x46,0x47]*3)[:20])
add("b_k8_min3", lit8, L(*[(s,3) for s in range(0x40,0x48)]), "ACCEPT", "k8 all len3 kraft1024 min3 ACCEPT proves min3 ok")
# k=8 min1 valid (mixed)
add("b_k8_min1", lit8, L((0x40,1),(0x41,3),(0x42,3),(0x43,3),(0x44,3),(0x45,3),(0x46,3),(0x47,3)), "REJECT?", "k8 [1,3x7] kraft512+896=1408 OVER -> REJECT (over-subscribed)")
# k=8 min2 valid? [2,3,3,3,3,3,3,3]? 256+128*7=1152 over. [2,2,3,3,3,3,3,3]? 512+768=1280 over. [2,2,2,3,3,3,3,3]? 768+640=1408 over. Need valid min2 k8: [2,2,2,2,3,3,3,3]? 1024+512=1536 over. Hmm k8 min2 valid requires? Kraft 1024 with 8 syms min2: e.g. [2,3,3,3,3,3,4,4]? 256+640+64=960? no. Let's brute: use 4x[3]+? Actually simplest valid min2 k8: [2,2,3,3,4,4,4,4]? 512+256+256=1024? 2x256=512, 2x128=256, 4x64=256 total 1024 ✓
add("b_k8_min2_valid", lit8, L((0x40,2),(0x41,2),(0x42,3),(0x43,3),(0x44,4),(0x45,4),(0x46,4),(0x47,4)), "ACCEPT", "k8 [2,2,3,3,4,4,4,4] kraft1024 min2")

print("=== (c) degenerate k=1 ===")
# C1 already a_k1_min1; repeat with different payload len? also len10 (<=10 encoder RAW threshold) to test decoder accepts HUFFMAN even small?
add("c_k1_payload10", bytes([0x41]*10), L((0x41,1)), "REJECT", "k1 len1 count10 (encoder would RAW, decoder Kraft reject?)",
    ds=100, tok=0xC7, lens=bytes([6,81]))  # L10: lit_run9 extra6, match90 code88 extra81
print("=== (d) empty-range ===")
add("d_allzero_g1", bytes([0x41]*20), L(), "REJECT", "all-zero lens, bitmap auto=0? (no groups) -> bitmap0 path")
# Note: L() gives all zero, auto bitmap=0. That's D2. For D1 (bitmap forced 1), need force_gbits.
s,i=std_block(bytes([0x41]*20), L(), ds=100, tok=0xC7, lens=bytes([16,71]), force_gbits=1)
r=run("d_allzero_bitmap1",s); r["expect"]="REJECT"; r["note"]="all-zero lens, forced bitmap=1 (group0 zeros)"; r["info"]=i; r["kraft"]=0; r["k"]=0; r["minlen"]=0; r["maxlen"]=0; results.append(r)
print(f"d_allzero_bitmap1 k=0 kraft=0 ret={r['ret']} wc={r['wc']} expect=REJECT")
print(f"  walk={r['walk']}")

# D3: valid table + extra empty group
s,i=std_block(bytes([0x41,0x42]*10), L((0x41,1),(0x42,1)), ds=100, tok=0xC7, lens=bytes([16,71]), force_gbits=(1<<8)|1)
r=run("d_extra_empty_group",s); r["expect"]="ACCEPT?"; r["note"]="valid k2 + extra zero group0 set"; r["info"]=i; r["kraft"]=1024; r["k"]=2; r["minlen"]=1; r["maxlen"]=1; results.append(r)
print(f"d_extra_empty_group k=2 kraft=1024 ret={r['ret']} wc={r['wc']} expect=ACCEPT?")
print(f"  walk={r['walk']}")
print(f"  {r['pref']}")

# payload uses symbol with len0
s,i=std_block(bytes([0x41,0x43]*10), L((0x41,1),(0x42,1)), ds=100, tok=0xC7, lens=bytes([16,71]))
r=run("d_len0_payload",s); r["expect"]="ACCEPT-sub?"; r["note"]="payload has 0x43 len0 (dummy bits), expect ACCEPT with substitution"; r["info"]=i; r["kraft"]=1024; r["k"]=2; r["minlen"]=1; r["maxlen"]=1; results.append(r)
print(f"d_len0_payload k=2 kraft=1024 ret={r['ret']} wc={r['wc']}")
print(f"  walk={r['walk']}")
print(f"  {r['pref']}")

# summary
print("\n=== SUMMARY ===")
for r in results:
    print(f"{r['name']}: k={r['k']} min={r['minlen']} max={r['maxlen']} kraft={r['kraft']} ret={r['ret']} wc={r['wc']} expect={r['expect']}")
