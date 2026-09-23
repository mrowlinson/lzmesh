#!/usr/bin/env python3
"""forge empty-bitstream compressed blocks, feed to Apple decoder.
Block layout per S2.3/S2.5/S3.2 (RAW modes only), token grammar S3.9.
"""
import subprocess, os, struct
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/recentx"
F=D+"/forge_decode"
def build_block(decoded_size, lits:bytes, toks:bytes, lens:bytes, dists:bytes,
                m0=0,m1=0,m2=0,m3=0):
    # byte region in substream order; RAW consumes count bytes; require counts match lens
    # for forge simplicity always use RAW (mode 0). counts = len of arrays.
    tc=len(toks); lc=len(lens); litc=len(lits); dc=len(dists)
    # REPEAT handling: if mode==1, byte region holds 1 byte but count may be >1.
    # caller passes full arrays; we emit accordingly.
    region=b''
    if m0==0: region+=lits
    elif m0==1: region+=(lits[:1] if litc>0 else b'')
    if m1==0: region+=toks
    elif m1==1: region+=(toks[:1] if tc>0 else b'')
    if m2==0: region+=lens
    elif m2==1: region+=(lens[:1] if lc>0 else b'')
    if m3==0: region+=dists
    elif m3==1: region+=(dists[:1] if dc>0 else b'')
    bso=9+len(region); fo=bso  # empty bitstream
    hdr=struct.pack('<B I H H',0x01,decoded_size,bso,fo)
    flags=(m0&7)|((m1&7)<<3)|((m2&7)<<6)|((m3&7)<<9)
    footer=struct.pack('<H H H H H',flags,tc,lc,litc,dc)
    return hdr+region+footer

def dec(enc:bytes, cap:int):
    p=D+"/forge.bin"; open(p,'wb').write(enc)
    r=subprocess.run([F,p,str(cap)],capture_output=True,text=True)
    return r.stdout

def show(name, out):
    print(f"=== {name} ===")
    print(out.strip())
    print()

# Init test: first token rep r, lit0, len ESC+extra -> run of 'A's.
# decoded = 1 + (7+extra+2). extra=1 -> match_len=10, decoded=11.
for rep in [0,1,2,3]:
    tok = (0<<6)|(0<<5)|(rep<<3)|7
    blk = build_block(11, b'A', bytes([tok]), b'\x01', b'')
    enc = blk + b'\xff'
    out = dec(enc, 32)
    show(f"init rep{rep} tok=0x{tok:02x} (expect 'A'*11 if init[{rep}]=1)", out)

# sanity: same but new_dist with d=1 explicitly (should also give run)
tok_new = (0<<6)|(1<<5)|0  # lit0 new1 len0 -> len2, need decoded=1+2=3? use len ESC for longer
# use len ESC: len_short5=31, extra byte 1 -> match_code 32, len 34? too long. keep simple len0:
blk = build_block(3, b'A', bytes([(0<<6)|(1<<5)|0]), b'', b'\x00')  # dist 0x00 => d=1
enc = blk + b'\xff'
show("sanity new d=1 len2 (expect AAA)", dec(enc,16))
