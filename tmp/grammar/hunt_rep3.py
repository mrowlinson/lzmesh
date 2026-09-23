#!/usr/bin/env python3
"""hunt_rep3.py — force rep3 via 4 distinct distances + reuse oldest."""
import os, struct, subprocess
G="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/grammar"
ENC=os.path.join(G,"mesh_enc")

def enc(payload, algo="e05"):
    open(os.path.join(G,"_r3_in.bin"),'wb').write(payload)
    out=os.path.join(G,"_r3_out.lz")
    p=subprocess.run([ENC,algo,os.path.join(G,"_r3_in.bin"),out],capture_output=True,text=True)
    return open(out,'rb').read(), p.stdout.strip()

def parse_blocks(data):
    pos=0; out=[]
    while pos<len(data):
        tag=data[pos]
        if tag==0xFF: break
        if tag==0x00:
            (ds,)=struct.unpack_from('<I',data,pos+1); out.append(None); pos+=5+ds
        elif tag==0x01:
            (ds,)=struct.unpack_from('<I',data,pos+1); (bo,)=struct.unpack_from('<H',data,pos+5); (fo,)=struct.unpack_from('<H',data,pos+7)
            (flags,tok_c,len_c,lit_c,dist_c)=struct.unpack_from('<HHHHH',data,fo+pos)
            modes=[(flags>>0)&7,(flags>>3)&7,(flags>>6)&7,(flags>>9)&7]
            bytereg=data[pos+9:pos+bo]
            cur=0; parts={}
            for i,(nm,c) in enumerate([("lit",lit_c),("tok",tok_c),("len",len_c),("dist",dist_c)]):
                m=modes[i]
                if m==0: parts[nm]=bytereg[cur:cur+c]; cur+=c
                elif m==1: parts[nm]=b"" if c==0 else bytereg[cur:cur+1]; cur+=0 if c==0 else 1
                else: parts[nm]=None
            toks = parts['tok']*tok_c if modes[1]==1 and parts['tok'] else parts['tok']
            lens = parts['len']*len_c if modes[2]==1 and parts['len'] else parts['len']
            dists = parts['dist']*dist_c if modes[3]==1 and parts['dist'] else parts['dist']
            out.append(dict(ds=ds,modes=modes,tok_c=tok_c,len_c=len_c,lit_c=lit_c,dist_c=dist_c,toks=toks,lens=lens,dists=dists,bitlen=fo-bo))
            pos+=fo+10
        else: break
    return out

# 4 distinct periods: p2 (d2), p3 (d3), p5 (d5), p7 (d7), then reuse p2 (should be rep3 after 3 mores? Let's track)
# After D2->[D2,1,1,1], D3->[D3,D2,1,1], D5->[D5,D3,D2,1], D7->[D7,D5,D3,D2]. Reuse D2 (oldest, idx3) => rep3.
p2=b"AB"*40
p3=b"XYZ"*30
p5=b"VWXYZ"*25
p7=b"ABCDEFG"*20
reuse=b"AB"*30
payload=p2+p3+p5+p7+reuse
for algo in ["e05","e09"]:
    data,info=enc(payload,algo)
    print(f"=== 4dist+reuse algo={algo} in={len(payload)} {info}")
    for bi,b in enumerate(parse_blocks(data)):
        if b is None: print("  RAW"); continue
        print(f"  block{bi} ds={b['ds']} modes={b['modes']} tok_c={b['tok_c']} len_c={b['len_c']} lit_c={b['lit_c']} dist_c={b['dist_c']} bitlen={b['bitlen']}")
        print(f"    toks={b['toks'].hex(' ') if b['toks'] else '<H>'}")
        print(f"    lens={b['lens'].hex(' ') if b['lens'] else '(none)'} dists={b['dists'].hex(' ') if b['dists'] else '(none)'}")
        if b['toks']:
            for i,t in enumerate(b['toks']):
                ls=(t>>6)&3; new=(t>>5)&1
                if new: print(f"      tok{i}=0x{t:02x} lit={ls} NEW len5={t&0x1f}")
                else: print(f"      tok{i}=0x{t:02x} lit={ls} REP{((t>>3)&3)} len3={t&7}")

# also try simpler: A-run (d1 rep, not new) won't work since d1 init rep. Use 4 new distances then reuse first new.
# Try with longer reuses to ensure match long enough (>=9) to be taken as rep.
print()
print("=== variant: longer reuse ===")
payload2=p2+p3+p5+p7+b"AB"*60
data,info=enc(payload2,"e05")
print(f"in={len(payload2)} {info}")
for bi,b in enumerate(parse_blocks(data)):
    if b is None: print("  RAW"); continue
    print(f"  block{bi} ds={b['ds']} modes={b['modes']} tok_c={b['tok_c']} dist_c={b['dist_c']}")
    print(f"    toks={b['toks'].hex(' ') if b['toks'] else '<H>'} dists={b['dists'].hex(' ') if b['dists'] else '(none)'}")
    if b['toks']:
        for i,t in enumerate(b['toks']):
            ls=(t>>6)&3; new=(t>>5)&1
            print(f"      tok{i}=0x{t:02x} lit={ls} {'NEW len5='+str(t&0x1f) if new else 'REP'+str((t>>3)&3)+' len3='+str(t&7)}")
