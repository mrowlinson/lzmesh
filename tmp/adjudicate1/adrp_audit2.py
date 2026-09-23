import struct, subprocess, collections
T='sim27out/libcompression.dylib'
b=open(T,'rb').read()
OFF, VBASE, SZ = 1600, 0x25d29f640, 396484
text = b[OFF:OFF+SZ]
syms={}
for ln in subprocess.run(['nm','-a',T],capture_output=True,text=True).stdout.splitlines():
    p=ln.split()
    if len(p)==3 and p[1] in ('t','T'): syms[p[2]]=int(p[0],16)
order=sorted(syms.items(),key=lambda kv:kv[1])
def owner(addr):
    prev=('?0',0)
    for n,a in order:
        if a>addr: break
        prev=(n,a)
    return prev
LO,HI=0x25d300310,0x25d3003c0
res=collections.defaultdict(list)
for i in range(0,SZ,4):
    w=struct.unpack_from('<I',text,i)[0]
    if (w & 0x9f000000)!=0x90000000: continue
    immhi=(w>>5)&0x7ffff; immlo=(w>>29)&3; rd=w&31
    imm=(immhi<<2)|immlo
    if imm & 0x100000: imm-=0x200000
    pc=VBASE+i
    page=(pc&~0xfff)+imm*0x1000
    if page!=0x25d300000: continue
    # scan next 4 insns for add x?,x_rd,#imm (64-bit add imm, shift 0 or 12)
    for j in (4,8,12,16):
        if i+j>=SZ: break
        w2=struct.unpack_from('<I',text,i+j)[0]
        if (w2&0xff000000)==0x91000000 and ((w2>>5)&31)==rd:
            sh=(w2>>22)&3; imm12=(w2>>10)&0xfff
            tgt=page+(imm12<<(12 if sh else 0))
            if LO<=tgt<HI:
                on,oa=owner(pc)
                res[on].append((pc,tgt,oa))
            break
        # ldr x?,[x_rd,#off] direct (unsigned offset, size 8: F9400000)
        if (w2&0xffc00000)==0xf9400000 and ((w2>>5)&31)==rd:
            off=((w2>>10)&0xfff)*8; tgt=page+off
            if LO<=tgt<HI:
                on,oa=owner(pc)
                res[on].append((pc,tgt,oa))
            break
for on in sorted(res):
    print(f'== {on}: {len(res[on])}')
    for pc,tgt,oa in res[on]:
        print(f'  pc={pc:#x} (+{pc-oa}) -> {tgt:#x}')
