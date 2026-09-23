#!/usr/bin/env python3
"""ff3b2run.py — 6 bound-edge cells minimal (own work). Layout from FRESHFRAC2 U1 line only."""
import os, subprocess, struct, sys
TMP='/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/freshfrac3B2'
ENC=os.path.join(TMP,'ff3b2enc')
def dsym_expect(d):
    v=d+7; sb=v.bit_length()-1-3; low3=v&7; dsym=(sb<<3)|low3
    suf=(v>>3)&(((1<<sb)-1) if sb>0 else 0)
    return sb,low3,dsym,suf
def gen(L,d,tail=200):
    P=bytes(0xA0+i for i in range(L))
    fill=b'\xcc'*(d-L)
    tailb=b'\xdd'*tail
    planted=P+fill+P+tailb
    # control: flip last byte of second P
    c=bytearray(planted); c[d+L-1]^=0xFF
    return bytes(planted),bytes(c)
def enc_file(data,tag):
    ip=os.path.join(TMP,f'{tag}.bin'); op=os.path.join(TMP,f'{tag}.lz')
    open(ip,'wb').write(data)
    p=subprocess.run([ENC,ip,op],capture_output=True,text=True)
    return op,p.stderr.strip(),p.returncode
def cell(L,d):
    pl,ct=gen(L,d)
    sb,low3,dsym,suf=dsym_expect(d)
    print(f'=== CELL L{L}/d{d} expect sb{sb} dsym 0x{dsym:02x} suf={suf} (0x{suf:x}) tok_expect 0x{0x20+(L-2):02x} ===',flush=True)
    print(f'in_len planted={len(pl)} control={len(ct)}',flush=True)
    op1,log1,rc1=enc_file(pl,f'cL{L}d{d}_p')
    op2,log2,rc2=enc_file(ct,f'cL{L}d{d}_c')
    print(f'planted: {log1} rc={rc1}',flush=True)
    print(f'control: {log2} rc={rc2}',flush=True)
    # sizes
    import os as _o
    s1=_o.path.getsize(op1) if _o.path.exists(op1) else -1
    s2=_o.path.getsize(op2) if _o.path.exists(op2) else -1
    print(f'sizes planted={s1} control={s2} delta(c-p)={s2-s1}',flush=True)
    # parse both
    for tag,op in (('planted',op1),('control',op2)):
        print(f'--- parse {tag} ---',flush=True)
        p=subprocess.run(['python3',os.path.join(TMP,'ff3b2parse.py'),op],capture_output=True,text=True)
        print(p.stdout,flush=True)
        if p.stderr: print('parse_stderr:',p.stderr,flush=True)
    print('',flush=True)
if __name__=='__main__':
    cells=[(3,4095),(3,4096),(4,65535),(4,65536),(5,1048575),(5,1048576)]
    only=sys.argv[1:]  # e.g. 3,4095
    if only:
        for a in only:
            L,d=map(int,a.split(','))
            cell(L,d)
    else:
        for L,d in cells:
            cell(L,d)
