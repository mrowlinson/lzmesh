import struct, subprocess
T='sim27out/libcompression.dylib'
b=open(T,'rb').read()
# __text: offset 1600, vmaddr 0x25d29f640, size 396484
OFF, VBASE, SZ = 1600, 0x25d29f640, 396484
text = b[OFF:OFF+SZ]
# nm function addrs
syms={}
for ln in subprocess.run(['nm','-a',T],capture_output=True,text=True).stdout.splitlines():
    p=ln.split()
    if len(p)==3 and p[1] in ('t','T'): syms[p[2]]=(int(p[0],16))
order=sorted(syms.items(),key=lambda kv:kv[1])
def owner(addr):
    prev=None
    for n,a in order:
        if a>addr: break
        prev=(n,a)
    return prev
msh_names={'_msh_decode_buffer','_msh_encode_buffer','_MshDecoderFetchStream','_MshEncoderFlush','_MshEncoderAppendStream','_msh_decode_scratch_size','_msh_encode_scratch_size'}
def in_msh(addr):
    o=owner(addr)
    return o and o[0] in msh_names, (o[0] if o else '?')
# scan adrp
import collections
hits=collections.defaultdict(list)
for i in range(0,SZ,4):
    w=struct.unpack_from('<I',text,i)[0]
    if (w & 0x9f000000)==0x90000000:  # adrp
        immhi=(w>>5)&0x7ffff; immlo=(w>>29)&3; rd=w&31
        imm=(immhi<<2)|immlo
        if imm & 0x100000: imm-=0x200000
        pc=VBASE+i
        tgt=((pc)&~0xfff)+imm*0x1000
        if tgt==0x25d300000:
            ismsh,own=in_msh(pc)
            # peek next 3 insns for add/ldr x, [rd, #off] or add rd,rd,#off
            extra=[]
            for j in (4,8,12):
                if i+j>=SZ: break
                w2=struct.unpack_from('<I',text,i+j)[0]
                extra.append('%08x'%w2)
            hits[own].append((pc,rd,extra))
for own in sorted(hits):
    print(f'== {own}: {len(hits[own])} adrp->0x25d300000')
    for pc,rd,ex in hits[own][:12]:
        print(f'  pc={pc:#x} rd=x{rd} next={ex}')
