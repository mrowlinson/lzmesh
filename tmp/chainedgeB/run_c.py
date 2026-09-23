#!/usr/bin/env python3
"""Runner C: budget boundaries 16K/32K/62K cross-boundary, 8 cells."""
import sys, os, subprocess, hashlib, struct, json
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/chainedgeB')
from craft_raw import make_token, build_block, dist_symbol, naive_replay

WORK = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/chainedgeB'
DECODE = os.path.join(WORK, 'decode')

def sha_of(p):
    h = hashlib.sha256()
    with open(p,'rb') as f:
        while True:
            b=f.read(65536)
            if not b: break
            h.update(b)
    return h.hexdigest()

def run_apple(stream, cap, tag):
    in_p=os.path.join(WORK,f'c_{tag}.bin')
    out_p=os.path.join(WORK,f'c_{tag}.out')
    open(in_p,'wb').write(stream)
    try: os.remove(out_p)
    except FileNotFoundError: pass
    r=subprocess.run([DECODE,in_p,out_p,str(cap)],capture_output=True,text=True)
    if r.returncode!=0: raise RuntimeError(r.stderr)
    ret=None
    for tok in r.stdout.strip().split():
        if tok.startswith('ret='): ret=int(tok.split('=')[1])
    assert ret is not None
    if ret==0:
        out_len=0
        sha=sha_of(out_p) if os.path.exists(out_p) else 'nofile'
    else:
        out_len=os.path.getsize(out_p)
        sha=sha_of(out_p)
    return ret,out_len,sha,r.stdout.strip()

def raw_block(data_bytes):
    return struct.pack('<B',0x00)+struct.pack('<I',len(data_bytes))+data_bytes

def comp_block_single_large(decoded_size, dist_rep=True):
    """First-block compressed, 1 token, REPEAT lit 41, match to fill decoded_size.
    decoded_size>=12 to pass C6. Returns (block, spec).
    Token: lit0, match=decoded_size-1, rep0 d1.
    """
    assert decoded_size>=12
    match_len=decoded_size-1
    tb, ex=make_token(0,match_len,False,0)
    tokens=[tb]
    len_bytes=ex
    lit_count=1
    lit_payload=bytes([0x41])
    dist_syms=b''
    block,meta=build_block(lit_count,1,lit_payload,tokens,len_bytes,dist_syms,decoded_size)
    spec={'lit_list':[0x41]*lit_count,'tokens':[{'lit_run':0,'match_len':match_len,'new_dist':False,'rep_index':0}],'len_bytes':len_bytes,'dist_list':[],'decoded_size':decoded_size}
    return block,spec,meta

def comp_block_cross_second(decoded_size=100, d_first=8, match_first=8):
    """Non-first block, 2 tokens, lit0, cross-boundary first match.
    token0: lit0 match_first new d_first. token1: lit0 match_rest rep0 (d=d_first).
    decoded_size = match_first + match_rest.
    Returns (block,spec).
    """
    assert decoded_size>match_first
    match_rest=decoded_size-match_first
    # token0 new
    t0, e0=make_token(0,match_first,True,0)
    # token1 rep0
    t1, e1=make_token(0,match_rest,False,0)
    tokens=[t0,t1]
    len_bytes=e0+e1
    lit_count=0
    lit_payload=b''
    dist_syms=dist_symbol(d_first)
    dist_list=[d_first]
    block,meta=build_block(lit_count,0,lit_payload,tokens,len_bytes,dist_syms,decoded_size,tok_mode=0,len_mode=0,dist_mode=0)
    spec={'lit_list':[],'tokens':[{'lit_run':0,'match_len':match_first,'new_dist':True},{'lit_run':0,'match_len':match_rest,'new_dist':False,'rep_index':0}],'len_bytes':len_bytes,'dist_list':dist_list,'decoded_size':decoded_size}
    return block,spec,meta

CELLS=[
    ('C1',16384,100,8,True,'b1 16K exact + cross d8'),
    ('C2',16383,100,8,True,'b1 16K-1 + cross'),
    ('C3',16385,100,8,True,'b1 16K+1 + cross'),
    ('C4',32768,100,8,True,'b1 32K exact + cross'),
    ('C5',62448,100,8,True,'b1 62Kcap 62448 + cross'),
    ('C6',62447,100,8,True,'b1 62447 + cross'),
    ('C7',62449,100,8,True,'b1 62449 over-cap + cross (budget not enforced)'),
    # C8 special: raw5 + cross invalid
]

def main():
    log_path=os.path.join(WORK,'log_C.txt')
    results=[]
    with open(log_path,'w') as log:
        log.write("# chainedgeB C: budget boundaries cross-boundary — 8 cells\n")
        for cid,b1_dec,b2_dec,d_first,exp_acc,note in CELLS:
            b1,s1,m1=comp_block_single_large(b1_dec)
            b2,s2,m2=comp_block_cross_second(b2_dec,d_first,8)
            stream=b1+b2+bytes([0xFF])
            total=b1_dec+b2_dec
            # naive
            try:
                naive_out,nlog=naive_replay([s1,s2])
                naive_ok=True
                naive_sha=hashlib.sha256(naive_out).hexdigest()
                naive_err=''
            except Exception as e:
                naive_ok=False
                naive_sha='n/a'
                naive_err=str(e)
            ret,out_len,apple_sha,raw=run_apple(stream,total,cid)
            if exp_acc:
                if ret==total and naive_ok and apple_sha==naive_sha:
                    verdict='PASS-ACCEPT'
                elif ret==0:
                    verdict=f'FAIL-REJECT naive_ok={naive_ok} err={naive_err}'
                elif apple_sha!=naive_sha:
                    verdict=f'FAIL-MISMATCH naive={naive_sha[:8]} apple={apple_sha[:8]}'
                else:
                    verdict=f'FAIL-RET ret={ret} exp={total}'
            else:
                verdict='UNUSED'
            line=f"{cid} expect=ACCEPT verdict={verdict} ret={ret} bytes={out_len} sha={apple_sha[:16]} naive_sha={naive_sha[:16] if naive_ok else 'n/a'} total={total} note={note}"
            print(line,flush=True)
            log.write(line+"\n")
            log.write(f"  m1={m1} m2={m2} raw={raw} naive_err={naive_err}\n")
            log.write(f"  stream_len={len(stream)} stream_sha={hashlib.sha256(stream).hexdigest()[:16]}\n")
            results.append({'id':cid,'verdict':verdict,'ret':ret,'bytes':out_len,'sha':apple_sha,'naive_sha':naive_sha,'total':total,'note':note})
        # C8: raw5 + comp cross invalid d8>5
        cid='C8'
        note='raw5 + comp cross d8>5 total REJECT (C13 total)'
        exp_acc=False
        rb=raw_block(bytes([0x41])*5)
        b2,s2,m2=comp_block_cross_second(100,8,8)
        stream=rb+b2+bytes([0xFF])
        total=5+100
        # naive: need specs for raw? naive_replay only handles compressed? Extend: raw block spec = lit? For naive, raw block just emits 5 As, no tokens.
        # Simulate naive manually: out = 5 As + replay s2 with starting out len5 and recent [1,1,1,1]? Recent persists across raw (S3.12.c raw leaves recent as before). So recent still [1,1,1,1].
        # Our naive_replay assumes all blocks compressed with first-byte rule only if out==0. For raw+comp, first block raw already gave out5, so second block (compressed) should NOT do first-byte (out!=0). Our naive_replay with [s_raw?, s2] — need to represent raw.
        # Simplest: naive check C13 manually: total before b2 =5, d8>5 => C13 fail => naive predicts REJECT.
        naive_ok=False
        naive_sha='n/a'
        naive_err='C13 d8>5 total (raw5+comp)'
        # For Apple, run
        ret,out_len,apple_sha,raw=run_apple(stream,total,cid)
        if ret==0:
            verdict='PASS-REJECT'
        else:
            verdict=f'FAIL-ACCEPT ret={ret} sha={apple_sha[:8]}'
        line=f"{cid} expect=REJECT verdict={verdict} ret={ret} bytes={out_len} sha={apple_sha[:16]} total={total} note={note}"
        print(line,flush=True)
        log.write(line+"\n")
        log.write(f"  m2={m2} raw={raw} naive_err={naive_err}\n")
        log.write(f"  stream_len={len(stream)} stream_sha={hashlib.sha256(stream).hexdigest()[:16]}\n")
        results.append({'id':cid,'verdict':verdict,'ret':ret,'bytes':out_len,'sha':apple_sha,'total':total,'note':note})
    open(os.path.join(WORK,'results_C.json'),'w').write(json.dumps(results,indent=2))
    print(f"wrote {log_path} + results_C.json")

if __name__=='__main__':
    main()
