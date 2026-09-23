#!/usr/bin/env python3
"""ladder_runs.py — length-escape ladder via pure runs (rep0 case).
For N in list, encode 'A'*N, parse block, extract token + len bytes.
Hypothesis: token 0x07 (lit0,new0,rep0,esc7), match_code=N-1-2=N-3? Let's compute:
  total N = 1 (first lit) + match_len; match_len = match_code+2; so match_code = N-3.
  If match_code<7: token len_short=match_code direct, len_count 0? Else token esc7 + extra.
  Extra = match_code-7; if extra<255 single byte; if extra==255 -> 5 bytes ff+u32(255); if extra>255 -> 5 bytes ff+u32(extra).
"""
import os, struct, subprocess

G="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/grammar"
ENC=os.path.join(G,"mesh_enc")

def enc_run(n):
    inp=os.path.join(G,"_lad_in.bin"); out=os.path.join(G,"_lad_out.lz")
    open(inp,'wb').write(b"A"*n)
    p=subprocess.run([ENC,"e05",inp,out],capture_output=True,text=True)
    info=p.stdout.strip()
    data=open(out,'rb').read() if "enc=0" not in info else None
    return data,info

def parse_comp(data):
    # assume single comp block + END (verify)
    assert data[0]==0x01, f"tag {data[0]:02x}"
    (ds,)=struct.unpack_from('<I',data,1)
    (bo,)=struct.unpack_from('<H',data,5)
    (fo,)=struct.unpack_from('<H',data,7)
    block=data[:fo+10]
    footer=data[fo:fo+10]
    (flags,tok_c,len_c,lit_c,dist_c)=struct.unpack('<HHHHH',footer)
    modes=[(flags>>0)&7,(flags>>3)&7,(flags>>6)&7,(flags>>9)&7]
    bytereg=data[9:bo]
    # consume
    cur=0; parts={}
    counts=[lit_c,tok_c,len_c,dist_c]
    names=["lit","tok","len","dist"]
    for i in range(4):
        m=modes[i]; c=counts[i]
        if m==0: parts[names[i]]=bytereg[cur:cur+c]; cur+=c
        elif m==1:
            if c==0: parts[names[i]]=b""
            else: parts[names[i]]=bytereg[cur:cur+1]; cur+=1
        else: parts[names[i]]=b"<H>"
    bitreg=data[bo:fo]
    return dict(ds=ds,bo=bo,fo=fo,flags=flags,modes=modes,tok_c=tok_c,len_c=len_c,lit_c=lit_c,dist_c=dist_c,parts=parts,bitlen=len(bitreg),enclen=len(data))

# boundary match_code values: 0..8, 30,31,32, 254,255,256, 300-ish, 64K-ish
# N = match_code+3
targets = []
for mc in [0,1,2,3,4,5,6,7,8,9,10,30,31,32,33]:
    targets.append(mc+3)
for extra in [253,254,255,256,257,300]:
    mc = 7+extra
    targets.append(mc+3)
targets += [65536, 65537, 100000, 1000000]
# also small N that may be raw
targets = sorted(set(t for t in targets if t>=0))
print("N -> enc info + parse")
for n in targets:
    data,info = enc_run(n)
    if data is None:
        print(f"N={n} ENC-FAIL {info}"); continue
    if data[0]==0x00:
        print(f"N={n} RAW enc={len(data)} {info} bytes={data[:16].hex(' ')}...")
        continue
    if data[0]!=0x01:
        print(f"N={n} UNEXPECTED tag {data[0]:02x}"); continue
    try:
        p=parse_comp(data)
    except Exception as e:
        print(f"N={n} PARSE-FAIL {e} enc={len(data)} hex={data[:32].hex(' ')}"); continue
    tok=p['parts']['tok'].hex(' ') if p['parts']['tok'] else "(empty)"
    ln=p['parts']['len'].hex(' ') if isinstance(p['parts']['len'],bytes) and p['parts']['len']!=b"<H>" else p['parts']['len']
    # for REPEAT len, parts['len'] is 1 byte but len_c may be 1; for RAW, full bytes
    # need full len bytes: if REPEAT, expand
    if p['modes'][2]==1 and p['len_c']>0:
        # REPEAT: single byte value repeated len_c times; show value + count
        full = p['parts']['len']*p['len_c'] if isinstance(p['parts']['len'],bytes) else b"?"
        ln_full = full.hex(' ') if len(full)<=16 else full[:16].hex(' ')+f"...({len(full)}B)"
    else:
        full = p['parts']['len'] if isinstance(p['parts']['len'],bytes) else b"?"
        ln_full = ln if isinstance(ln,str) else ln
    mc = n-3
    extra = mc-7 if mc>=7 else None
    print(f"N={n} mc={mc} extra={extra} enc={p['enclen']} ds={p['ds']} flags=0x{p['flags']:04x} modes={p['modes']} tok_c={p['tok_c']} len_c={p['len_c']} lit_c={p['lit_c']} dist_c={p['dist_c']} bitlen={p['bitlen']} tok=[{tok}] len=[{ln_full}] rawlenpart={p['parts']['len'] if isinstance(p['parts']['len'],bytes) else p['parts']['len']}")
