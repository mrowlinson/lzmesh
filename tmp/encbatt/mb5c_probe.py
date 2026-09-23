#!/usr/bin/env python3
"""R5c: block independence + small-single COMP/RAW + S1 absorb + T5 runs."""
import subprocess, struct
PR="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo"
def enc(cli,sel,data):
    p=subprocess.run([PR+"/"+cli,"enc",format(sel,"x")],input=data,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=120)
    return p.returncode,p.stdout
def alpha(n,k=2,off=0):
    return bytes(((i+off)%k for i in range(n)))
def first_block_len(blob):
    t=blob[0]
    if t==1:
        ds,bo,fo=struct.unpack_from("<IHH",blob,1);return fo+10
    ds=struct.unpack_from("<I",blob,1)[0];return 5+ds
# 1. independence: n=17000 block0 vs single(16385), block1 vs single(tail)
for n in (17000,20000,50000):
    d=alpha(n)
    rc,o=enc("oracle_probe",0xe00,d)
    b0l=first_block_len(o)
    b0=o[:b0l]; rest=o[b0l:]
    rc,s0=enc("oracle_probe",0xe00,d[:16385])
    print(f"n={n} b0==single(head)? {b0==s0[:-1]} (s0 len {len(s0)}, b0 len {len(b0)})")
    # block1
    b1l=first_block_len(rest)
    b1=rest[:b1l]
    rc,s1=enc("oracle_probe",0xe00,d[16385:16385+ (b1l if False else 0)] or d[16385:])
    # tail size from parse
    if rest[0]==1:
        ds=struct.unpack_from("<I",rest,1)[0]
    else:
        ds=struct.unpack_from("<I",rest,1)[0]
    rc,s1=enc("oracle_probe",0xe00,d[16385:16385+ds])
    print(f"   b1kind={rest[0]} ds={ds} b1==single(tail)? {b1==s1[:-1]} (s1 {len(s1)}, b1 {len(b1)})")
# 2. small singles
print("== small singles ==")
for n in (9,13,15,16,17,20,24,28,29,30,31,32,33,40,43):
    rc,o=enc("oracle_probe",0xe00,alpha(n))
    print(f"n={n} kind={o[0]} len={len(o)}")
# 3. S1 absorb boundary
print("== S1 boundary ==")
for n in (49160,49161,49162,49170,65535,65536,70000):
    rc,o=enc("oracle_probe",0xe00,alpha(n))
    i=0;kinds=[]
    while i<len(o):
        t=o[i]
        if t==0xFF:kinds.append("END");break
        if t==1:
            ds,bo,fo=struct.unpack_from("<IHH",o,i+1);kinds.append(f"C{ds}");i+=fo+10
        elif t==0:kinds.append(f"R{struct.unpack_from('<I',o,i+1)[0]}");i+=5+struct.unpack_from("<I",o,i+1)[0]
        else:kinds.append(f"?{t}");break
    print(f"n={n} len={len(o)} {kinds}")
# 4. T5 runs
print("== T5 runs ==")
for n in (65535,65536,66000,70000,100000):
    d=b"\x41"*n
    rc,o=enc("oracle_probe",0xe00,d)
    rc2,p=enc("port_cli",0xe00,d)
    i=0;kinds=[]
    while i<len(o):
        t=o[i]
        if t==0xFF:kinds.append("END");break
        if t==1:
            ds,bo,fo=struct.unpack_from("<IHH",o,i+1);kinds.append(f"C{ds}");i+=fo+10
        elif t==0:kinds.append(f"R{struct.unpack_from('<I',o,i+1)[0]}");i+=5+struct.unpack_from("<I",o,i+1)[0]
        else:kinds.append(f"?{t}");break
    print(f"run n={n} olen={len(o)} plen={len(p)} {'IDENT' if o==p else 'DIFF'} {kinds}")
