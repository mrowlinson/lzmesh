#!/usr/bin/env python3
"""stream-invariant census: generate >=1000 streams via own C harness, walk + census."""
import os, sys, subprocess, random, struct, collections, hashlib, json
ROOT = os.path.dirname(os.path.abspath(__file__))
IN_DIR = os.path.join(ROOT, "inputs")
OUT_DIR = os.path.join(ROOT, "outputs")
ENC = os.path.join(ROOT, "enc")
os.makedirs(IN_DIR, exist_ok=True)
os.makedirs(OUT_DIR, exist_ok=True)

def w_u32le(v): return struct.pack('<I', v & 0xFFFFFFFF)
def r_u32le(b, o): return struct.unpack_from('<I', b, o)[0]
def r_u16le(b, o): return struct.unpack_from('<H', b, o)[0]

def prng_bytes(n, seed, alphabet=256):
    r = random.Random(seed)
    if alphabet == 256:
        return bytes(r.randrange(256) for _ in range(n))
    else:
        # alphabet: values 0..alphabet-1 mapped to byte values (base 0x41 spread or 0..)
        # use values 0x00.. to keep entropy similar; map to 0..alphabet-1 directly
        return bytes(r.randrange(alphabet) for _ in range(n))

def period_bytes(n, period, seed=0):
    r = random.Random(seed)
    pat = bytes(r.randrange(256) for _ in range(period))
    return (pat * ((n + period - 1)//period))[:n]

cases = []  # (name, bytes)
def add(name, b): cases.append((name, b))

# 0: empty
add("empty", b"")
# 1-byte all values (256)
for v in range(256):
    add(f"u8-{v:03d}", bytes([v]))
# sizes 2..32 patterns
for n in range(2, 33):
    add(f"zeros-{n}", b"\x00"*n)
    add(f"runA-{n}", b"A"*n)
    add(f"incr-{n}", bytes(i & 0xFF for i in range(n)))
    add(f"rand2-{n}", prng_bytes(n, seed=1000+n, alphabet=2))
    add(f"rand256-{n}", prng_bytes(n, seed=2000+n, alphabet=256))
    add(f"periodAB-{n}", (b"AB"*((n+1)//2))[:n])
# runs A 33..64 (extends run coverage)
for n in range(33, 65):
    add(f"runA-{n}", b"A"*n)
# size sweep 0..255 deterministic random (adds distinct-size raw coverage; skip dup empty)
for n in range(1, 256):
    add(f"sweep-{n:03d}", prng_bytes(n, seed=9000+n, alphabet=256))
# alphabet sweep
for alpha in [2,4,8,16,32,64,128,256]:
    for n in [100,1000,10000]:
        for rep in range(3):
            add(f"alpha{alpha}-{n}-{rep}", prng_bytes(n, seed=30000+alpha*100+rep*10000+n, alphabet=alpha))
# period sweep
for per in [3,4,8,16,64]:
    for n in [100,1000,10000,50000]:
        for rep in range(2):
            add(f"per{per}-{n}-{rep}", period_bytes(n, per, seed=40000+per*10+rep))
# random incompressible various sizes
for n in [64,256,1024,4096,16384,65536,262144,1048576]:
    for rep in range(5):
        add(f"rnd-{n}-{rep}", prng_bytes(n, seed=50000+n+rep*77, alphabet=256))
# text-like
sent = b"The quick brown fox jumps over the lazy dog. "
for n in [64,256,1024,4096,16384,65536,262144,1048576]:
    b = (sent*((n//len(sent))+1))[:n]
    add(f"text-{n}-0", b)
    # text with noise
    r = random.Random(60000+n)
    bb = bytearray(b)
    for i in range(0, n, 97):
        bb[i] = r.randrange(256)
    add(f"textnoise-{n}-0", bytes(bb))
# large multi-block shapes
for n in [100000,200000,500000,1000000,2000000]:
    add(f"big-runA-{n}", b"A"*n)
    add(f"big-zeros-{n}", b"\x00"*n)
    add(f"big-rnd-{n}", prng_bytes(n, seed=70000+n, alphabet=256))
    add(f"big-alpha4-{n}", prng_bytes(n, seed=71000+n, alphabet=4))
    add(f"big-period16-{n}", period_bytes(n, 16, seed=72000+n))
    # half compressible half random
    h = n//2
    add(f"big-half-{n}", b"B"*h + prng_bytes(n-h, seed=73000+n, alphabet=256))
    # alternating 8k chunks compressible/random
    chunks=[]; pos=0; flip=0
    r = random.Random(74000+n)
    while pos<n:
        cl = min(8192, n-pos)
        if flip%2==0: chunks.append(b"C"*cl)
        else: chunks.append(bytes(r.randrange(256) for _ in range(cl)))
        pos+=cl; flip+=1
    add(f"big-alt8k-{n}", b"".join(chunks))
# edge sizes around u16/un64k
for n in [65534,65535,65536,65537,65544,65545,65546,131071,131072,131073]:
    add(f"edge-rnd-{n}", prng_bytes(n, seed=80000+n, alphabet=256))
    add(f"edge-runA-{n}", b"A"*n)
# sparse: zeros with periodic FF
for n in [1000,10000,100000]:
    bb = bytearray(b"\x00"*n)
    for i in range(0,n,53): bb[i]=0xFF
    add(f"sparse-{n}", bytes(bb))
# mixed small: compressible prefix + random suffix, various splits
for split in [10,50,90]:
    n=200
    add(f"mix-{split}", b"D"*split + prng_bytes(n-split, seed=81000+split, alphabet=256))
# EXTRA to clear 1000: second sweep 256..511 random + extra alphabets + extra large
for n in range(256, 384):
    add(f"sweep2-{n:03d}", prng_bytes(n, seed=92000+n, alphabet=256))
for alpha in [2,16,256]:
    for n in [500,2000,20000]:
        for rep in range(4):
            add(f"x-alpha{alpha}-{n}-{rep}", prng_bytes(n, seed=95000+alpha*7+rep*131+n, alphabet=alpha))
for n in [75000,150000,300000]:
    add(f"x-big-rnd-{n}", prng_bytes(n, seed=96000+n, alphabet=256))
    add(f"x-big-text-{n}", (sent*((n//len(sent))+1))[:n])
    add(f"x-big-period8-{n}", period_bytes(n, 8, seed=97000+n))

print(f"cases={len(cases)}", flush=True)

# encode all via own C harness
results=[]  # dict per case
fails=[]
for idx,(name,b) in enumerate(cases):
    ip = os.path.join(IN_DIR, f"{idx:05d}-{name}.bin")
    op = os.path.join(OUT_DIR, f"{idx:05d}-{name}.bin")
    with open(ip,"wb") as f: f.write(b)
    p = subprocess.run([ENC, ip, op], capture_output=True, text=True)
    if p.returncode!=0:
        fails.append((name, p.stdout, p.stderr))
        print(f"FAIL {name} {p.stdout} {p.stderr}", flush=True)
        continue
    # stdout: in_len enc_len dec_len match enc_scratch dec_scratch
    parts = p.stdout.strip().split()
    in_len, enc_len, dec_len, match = int(parts[0]), int(parts[1]), int(parts[2]), int(parts[3])
    with open(op,"rb") as f: enc_bytes = f.read()
    assert len(enc_bytes)==enc_len, f"len mismatch {name}"
    results.append({"name":name,"idx":idx,"in_len":in_len,"enc_len":enc_len,"dec_len":dec_len,
                    "match":match,"in":b,"enc":enc_bytes})
    if (idx+1)%300==0: print(f"  encoded {idx+1}/{len(cases)}", flush=True)
print(f"encoded_ok={len(results)} fails={len(fails)}", flush=True)
if fails:
    with open(os.path.join(ROOT,"encode_fails.txt"),"w") as f:
        for n,o,e in fails: f.write(f"{n} out={o} err={e}\n")

# ---- framing walk (own implementation, hypothesis S2.1/S2.8) ----
def walk(s):
    """Length-blind walker: uses only per-block fields + FF. n used solely for bounds checks.
    Returns dict(ok, blocks, sum_decoded, term_pos, err)."""
    n=len(s)
    pos=0
    blocks=[]
    sum_dec=0
    while True:
        if pos>=n: return {"ok":False,"blocks":blocks,"sum":sum_dec,"term":-1,"err":f"overrun pos={pos} n={n}"}
        tag=s[pos]
        if tag==0xFF:
            if pos!=n-1:
                return {"ok":False,"blocks":blocks,"sum":sum_dec,"term":pos,"err":f"FF not final pos={pos} n={n}"}
            return {"ok":True,"blocks":blocks,"sum":sum_dec,"term":pos,"err":""}
        elif tag==0x00:
            if pos+5>n: return {"ok":False,"blocks":blocks,"sum":sum_dec,"term":-1,"err":"raw hdr trunc"}
            ds=r_u32le(s,pos+1)
            if ds==0: return {"ok":False,"blocks":blocks,"sum":sum_dec,"term":-1,"err":"raw ds==0"}
            end=pos+5+ds
            if end>n: return {"ok":False,"blocks":blocks,"sum":sum_dec,"term":-1,"err":f"raw overrun ds={ds}"}
            blocks.append({"type":"raw","start":pos,"end":end,"ds":ds})
            sum_dec+=ds
            pos=end
        elif tag==0x01:
            if pos+9>n: return {"ok":False,"blocks":blocks,"sum":sum_dec,"term":-1,"err":"comp hdr trunc"}
            ds=r_u32le(s,pos+1); bo=r_u16le(s,pos+5); fo=r_u16le(s,pos+7)
            end=pos+fo+10
            if end>n: return {"ok":False,"blocks":blocks,"sum":sum_dec,"term":-1,"err":f"comp overrun fo={fo}"}
            blocks.append({"type":"comp","start":pos,"end":end,"ds":ds,"bo":bo,"fo":fo})
            sum_dec+=ds
            pos=end
        else:
            return {"ok":False,"blocks":blocks,"sum":sum_dec,"term":-1,"err":f"badtag {tag:#x} at {pos}"}

def walk_padded(s, pad_len=64, pad_byte=0xAA):
    """Demonstrate length-blindness: pad beyond true end, walker must stop at same FF."""
    padded = s + bytes([pad_byte]*pad_len)
    r = walk(padded)
    # walk on padded should FAIL with "FF not final" but term pos must equal len(s)-1
    return r

walk_ok=0; walk_fail=[]
sum_match=0; sum_mismatch=[]
raw_payload_ok=0; raw_payload_checked=0; raw_payload_bad=[]
for r in results:
    w = walk(r["enc"])
    r["walk"]=w
    if w["ok"]:
        walk_ok+=1
        if w["sum"]==r["in_len"]: sum_match+=1
        else: sum_mismatch.append(r["name"])
        # raw payload byte-identity: locate input slices
        # walk input offset in decode order
        in_off=0
        ok_all=True
        for b in w["blocks"]:
            if b["type"]=="raw":
                raw_payload_checked+=1
                payload = r["enc"][b["start"]+5:b["end"]]
                expect = r["in"][in_off:in_off+b["ds"]]
                if payload==expect: raw_payload_ok+=1
                else:
                    ok_all=False
                    raw_payload_bad.append(r["name"])
            in_off+=b["ds"]
    else:
        walk_fail.append((r["name"], w["err"]))

print(f"walk_ok={walk_ok}/{len(results)} sum_match={sum_match}/{walk_ok} raw_payload_ok={raw_payload_ok}/{raw_payload_checked}", flush=True)
if walk_fail[:10]: print("walk fails sample:", walk_fail[:10], flush=True)

# length-blind padded check on subset (all small + sample large to save time)
pad_ok=0; pad_checked=0
for r in results:
    if r["enc_len"]>300000 and (pad_checked%7!=0):
        # still check some large; skip most for speed (walk is O(blocks) anyway cheap, so actually check all)
        pass
    pr = walk_padded(r["enc"])
    pad_checked+=1
    # expect ok==False (trailing pad), term == len(enc)-1
    if (not pr["ok"]) and pr["term"]==len(r["enc"])-1 and "not final" in pr["err"]:
        pad_ok+=1
print(f"pad_blind_ok={pad_ok}/{pad_checked}", flush=True)

# ---- 1. no-magic census ----
first_byte_c = collections.Counter(r["enc"][0] for r in results)
first2_c = collections.Counter(r["enc"][:2] for r in results)
first4 = [r["enc"][:4] for r in results]
first4_c = collections.Counter(first4)
distinct1=len(first_byte_c); distinct2=len(first2_c); distinct4=len(first4_c)
print(f"distinct_first1={distinct1} distinct_first2={distinct2} distinct_first4={distinct4} streams={len(results)}", flush=True)
print("first_byte_hist:", {f"{k:#04x}":v for k,v in sorted(first_byte_c.items())}, flush=True)
# top first4
print("top_first4:", [(k.hex(),v) for k,v in first4_c.most_common(10)], flush=True)
# same-length different-content check: find input lengths with both 00 and 01 first bytes
by_inlen = collections.defaultdict(set)
for r in results: by_inlen[r["in_len"]].add(r["enc"][0])
both = {l:s for l,s in by_inlen.items() if 0x00 in s and 0x01 in s}
print(f"inlens_with_both_00_01={len(both)} e.g. {sorted(list(both))[:15]}", flush=True)
# same first4 across different in_lens? (would refute length-field reading)
by_f4 = collections.defaultdict(set)
for r in results: by_f4[r["enc"][:4]].add(r["in_len"])
multi_len_f4 = sum(1 for s in by_f4.values() if len(s)>1)
print(f"first4_shared_across_inlens={multi_len_f4}", flush=True)

# ---- 2. overhead ----
empty_rows=[r for r in results if r["in_len"]==0]
single_raw=[r for r in results if r["walk"]["ok"] and len(r["walk"]["blocks"])==1 and r["walk"]["blocks"][0]["type"]=="raw"]
single_raw_plus6 = sum(1 for r in single_raw if r["enc_len"]==r["in_len"]+6)
single_comp=[r for r in results if r["walk"]["ok"] and len(r["walk"]["blocks"])==1 and r["walk"]["blocks"][0]["type"]=="comp"]
raw_only_multi=[r for r in results if r["walk"]["ok"] and len(r["walk"]["blocks"])>1 and all(b["type"]=="raw" for b in r["walk"]["blocks"])]
mixed=[r for r in results if r["walk"]["ok"] and len(r["walk"]["blocks"])>1 and any(b["type"]=="raw" for b in r["walk"]["blocks"]) and any(b["type"]=="comp" for b in r["walk"]["blocks"])]
comp_only_multi=[r for r in results if r["walk"]["ok"] and len(r["walk"]["blocks"])>1 and all(b["type"]=="comp" for b in r["walk"]["blocks"])]
print(f"empty_n={len(empty_rows)} empty_enc={[r['enc_len'] for r in empty_rows]} empty_hex={[r['enc'].hex() for r in empty_rows]}", flush=True)
print(f"single_raw_n={len(single_raw)} plus6={single_raw_plus6}", flush=True)
if len(single_raw)!=single_raw_plus6:
    bad=[(r["name"],r["in_len"],r["enc_len"]) for r in single_raw if r["enc_len"]!=r["in_len"]+6][:10]
    print("single_raw_not6:", bad, flush=True)
print(f"single_comp_n={len(single_comp)} raw_only_multi_n={len(raw_only_multi)} mixed_n={len(mixed)} comp_only_multi_n={len(comp_only_multi)}", flush=True)
# overhead vs block count for raw-only (expect 5N+1 if any)
for r in raw_only_multi[:5]:
    n=len(r["walk"]["blocks"]); ov=r["enc_len"]-r["in_len"]
    print(f"rawmulti {r['name']} N={n} ov={ov} 5N+1={5*n+1}", flush=True)
# block count histogram
bc_c = collections.Counter(len(r["walk"]["blocks"]) for r in results if r["walk"]["ok"])
print("blockcount_hist:", dict(sorted(bc_c.items())), flush=True)
# overhead stats for single_comp (should be negative = compression)
if single_comp:
    ovs=[r["enc_len"]-r["in_len"] for r in single_comp]
    print(f"single_comp_ov min={min(ovs)} max={max(ovs)} mean={sum(ovs)/len(ovs):.1f}", flush=True)
# multi-block overhead distribution
multi=[r for r in results if r["walk"]["ok"] and len(r["walk"]["blocks"])>1]
if multi:
    for r in sorted(multi, key=lambda x: len(x["walk"]["blocks"]))[:8]:
        print(f"multi {r['name']} in={r['in_len']} enc={r['enc_len']} N={len(r['walk']['blocks'])} ov={r['enc_len']-r['in_len']}", flush=True)

# ---- 3. footer census (hypothesis S2.5 layout) ----
n_comp_blocks=0
flags_c=collections.Counter()
hinib_c=collections.Counter()
mode_c=[collections.Counter() for _ in range(4)]  # lit,tok,len,dist
bad_modes=0
bad_hinib=0
c8_viol=0; c9_viol=0; c10_viol=0; c11_viol=0; c12_viol=0
c6_viol=0; c7_viol=0; c4_viol=0; c5_viol=0
footer_errs=[]
count_order_note="hypothesized order: tok,len,lit,dist per S2.5 (UNPROVEN, testing)"
for r in results:
    if not r["walk"]["ok"]: continue
    enc=r["enc"]; n=len(enc)
    for b in r["walk"]["blocks"]:
        if b["type"]!="comp": continue
        n_comp_blocks+=1
        s=b["start"]; ds=b["ds"]; bo=b["bo"]; fo=b["fo"]
        # C4/C5/C6/C7 (S2.4 hypotheses)
        if not (bo>=9): c4_viol+=1
        if not (bo<=fo): c5_viol+=1
        if not (fo < ds): c6_viol+=1
        remaining=n-s
        if not (fo+10 < remaining): c7_viol+=1
        fpos=s+fo
        if fpos+10 > b["end"]:
            footer_errs.append((r["name"],"footer outside block")); continue
        flags=r_u16le(enc,fpos); tok=r_u16le(enc,fpos+2); lenc=r_u16le(enc,fpos+4); litc=r_u16le(enc,fpos+6); distc=r_u16le(enc,fpos+8)
        flags_c[flags]+=1
        hinib=(flags>>12)&0xF
        hinib_c[hinib]+=1
        if hinib!=0: bad_hinib+=1
        modes=[flags&7,(flags>>3)&7,(flags>>6)&7,(flags>>9)&7]
        for i,m in enumerate(modes):
            mode_c[i][m]+=1
            if m>2: bad_modes+=1
        # C8..C12 on hypothesized order
        if not (tok!=0): c8_viol+=1
        if not (tok<=ds): c9_viol+=1
        if not (lenc<=ds): c10_viol+=1
        if not (litc<=ds): c11_viol+=1
        if not (distc<=tok): c12_viol+=1
print(f"comp_blocks={n_comp_blocks}", flush=True)
print(f"flags_distinct={len(flags_c)} top_flags={[(f'{k:#06x}',v) for k,v in flags_c.most_common(12)]}", flush=True)
print(f"hinib_hist={dict(sorted(hinib_c.items()))} nonzero_hinib_blocks={bad_hinib}", flush=True)
for i,nm in enumerate(["lit","tok","len","dist"]):
    print(f"mode_{nm}_hist={dict(sorted(mode_c[i].items()))}", flush=True)
print(f"bad_mode_fields_gt2={bad_modes} C4={c4_viol} C5={c5_viol} C6={c6_viol} C7={c7_viol} C8={c8_viol} C9={c9_viol} C10={c10_viol} C11={c11_viol} C12={c12_viol} footer_errs={len(footer_errs)}", flush=True)

# ---- deep diagnostics ----
# single_comp with non-negative overhead (expansion despite compressed form?)
nonneg=[r for r in single_comp if r["enc_len"]-r["in_len"]>=0]
print(f"single_comp_nonneg_n={len(nonneg)}", flush=True)
for r in nonneg[:10]:
    b=r["walk"]["blocks"][0]
    print(f"  nonneg {r['name']} in={r['in_len']} enc={r['enc_len']} ov={r['enc_len']-r['in_len']} ds={b['ds']} bo={b['bo']} fo={b['fo']} hex={r['enc'][:24].hex()}", flush=True)
# which first4 shared across inlens?
shared=[(f4.hex(),sorted(s)) for f4,s in by_f4.items() if len(s)>1]
print(f"shared_f4_detail={shared[:10]}", flush=True)
# mixed streams detail
print(f"mixed_detail_n={len(mixed)}", flush=True)
for r in sorted(mixed, key=lambda x: x["in_len"])[:15]:
    typs=",".join(b["type"][0] for b in r["walk"]["blocks"])
    print(f"  mixed {r['name']} in={r['in_len']} enc={r['enc_len']} N={len(r['walk']['blocks'])} types={typs} ov={r['enc_len']-r['in_len']}", flush=True)
# full flags sorted + mode quadruples
print(f"all_flags_sorted={[(f'{k:#06x}',v) for k,v in sorted(flags_c.items())]}", flush=True)
quad_c=collections.Counter()
for f,c in flags_c.items():
    q=(f&7,(f>>3)&7,(f>>6)&7,(f>>9)&7,(f>>12)&0xF)
    quad_c[q]+=c
print(f"quad_distinct={len(quad_c)} quads={[(q,v) for q,v in quad_c.most_common(30)]}", flush=True)
# empty-bitstream count (bo==fo), bo/fo ranges
bos=[]; fos=[]; empty_bs=0
for r in results:
    if not r["walk"]["ok"]: continue
    for b in r["walk"]["blocks"]:
        if b["type"]=="comp":
            bos.append(b["bo"]); fos.append(b["fo"])
            if b["bo"]==b["fo"]: empty_bs+=1
if bos:
    print(f"bo_min={min(bos)} bo_max={max(bos)} fo_min={min(fos)} fo_max={max(fos)} empty_bs={empty_bs}/{len(bos)}", flush=True)
# first-byte by size bucket
buckets=collections.defaultdict(collections.Counter)
for r in results:
    n=r["in_len"]
    if n==0: k="0"
    elif n<=21: k="1-21"
    elif n<=64: k="22-64"
    elif n<=1024: k="65-1024"
    elif n<=65536: k="1025-64k"
    else: k=">64k"
    buckets[k][r["enc"][0]]+=1
for k in ["0","1-21","22-64","65-1024","1025-64k",">64k"]:
    print(f"bucket_{k}={dict(buckets[k])}", flush=True)
# largest/smallest blocks
allds=[]
for r in results:
    if r["walk"]["ok"]:
        for b in r["walk"]["blocks"]: allds.append((b["ds"],r["name"],b["type"]))
if allds:
    allds.sort()
    print(f"ds_min5={allds[:5]} ds_max5={allds[-5:]}", flush=True)

# save evidence json
ev={
 "streams":len(results),"walk_ok":walk_ok,"sum_match":sum_match,
 "raw_payload_ok":raw_payload_ok,"raw_payload_checked":raw_payload_checked,
 "pad_blind_ok":pad_ok,"pad_checked":pad_checked,
 "distinct1":distinct1,"distinct2":distinct2,"distinct4":distinct4,
 "first_byte_hist":{str(k):v for k,v in first_byte_c.items()},
 "inlens_both":len(both),
 "single_raw_n":len(single_raw),"single_raw_plus6":single_raw_plus6,
 "single_comp_n":len(single_comp),"raw_only_multi_n":len(raw_only_multi),
 "mixed_n":len(mixed),"comp_only_multi_n":len(comp_only_multi),
 "blockcount_hist":{str(k):v for k,v in bc_c.items()},
 "comp_blocks":n_comp_blocks,"flags_distinct":len(flags_c),
 "hinib_hist":{str(k):v for k,v in hinib_c.items()},
 "mode_hists":[{str(k):v for k,v in mc.items()} for mc in mode_c],
 "c_viol":{"C4":c4_viol,"C5":c5_viol,"C6":c6_viol,"C7":c7_viol,"C8":c8_viol,"C9":c9_viol,"C10":c10_viol,"C11":c11_viol,"C12":c12_viol},
}
with open(os.path.join(ROOT,"evidence.json"),"w") as f: json.dump(ev,f,indent=1)
print("wrote evidence.json", flush=True)
