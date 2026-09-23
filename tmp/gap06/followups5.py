#!/usr/bin/env python3
import ctypes, struct, random
LIB = ctypes.CDLL("/usr/lib/libcompression.dylib")
LZMESH = 0xE05
LIB.compression_decode_buffer.argtypes=[ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_void_p,ctypes.c_int]
LIB.compression_decode_buffer.restype=ctypes.c_size_t
LIB.compression_encode_buffer.argtypes=[ctypes.c_char_p,ctypes.c_size_t,ctypes.c_char_p,ctypes.c_size_t,ctypes.c_void_p,ctypes.c_int]
LIB.compression_encode_buffer.restype=ctypes.c_size_t
def walk(eb):
    pos=0;blocks=[]
    while pos<len(eb):
        t=eb[pos]
        if t==0xFF:blocks.append(("END",pos));pos+=1;break
        if t==0x00:
            ds=struct.unpack_from("<I",eb,pos+1)[0];blocks.append(("RAW",pos,ds));pos+=5+ds
        elif t==0x01:
            ds=struct.unpack_from("<I",eb,pos+1)[0];bo,fo=struct.unpack_from("<H H",eb,pos+5)
            fl,tc,lc,lic,dc=struct.unpack_from("<H H H H H",eb,pos+fo)
            blocks.append(("COMP",pos,ds,((fl&7),(fl>>3)&7,(fl>>6)&7,(fl>>9)&7),(lic,tc,lc,dc)));pos+=fo+10
        else:blocks.append((f"BAD{t:02x}",pos));break
    return blocks
rnd=random.Random(777)
data=b"ABCD"*4000+bytes(rnd.randrange(256) for _ in range(80*1024))+b"ABCD"*4000
cap=len(data)+2048;dst=ctypes.create_string_buffer(cap);sbuf=ctypes.create_string_buffer(data,len(data))
er=LIB.compression_encode_buffer(dst,cap,ctypes.cast(sbuf,ctypes.c_char_p),len(data),None,LZMESH)
eb=bytes(dst.raw[:er]);open("logs/R4-16.enc","wb").write(eb)
print(f"R4-16: enc={er} inlen={len(data)} blocks={walk(eb)}",flush=True)
d2=ctypes.create_string_buffer(len(data));e2=ctypes.create_string_buffer(eb,len(eb))
dr=LIB.compression_decode_buffer(d2,len(data),ctypes.cast(e2,ctypes.c_char_p),len(eb),None,LZMESH)
print(f"  roundtrip={'OK' if dr==len(data) and bytes(d2.raw[:dr])==data else 'MISS'}",flush=True)
# R4-15b tokdump blk1
d=open("logs/R4-15.enc","rb").read()
ds=struct.unpack_from("<I",d,1)[0];bo,fo=struct.unpack_from("<H H",d,5)
fl,tc,lc,lic,dc=struct.unpack_from("<H H H H H",d,fo)
print(f"R4-15b: ds={ds} bo={bo} fo={fo} flags={fl:04x} tok={tc} len={lc} lit={lic} dist={dc}",flush=True)
cur=9;lit=d[cur:cur+lic];cur+=lic;tok=d[cur:cur+tc];cur+=tc;ln=d[cur:cur+lc];cur+=lc;dist=d[cur:cur+dc] if (fl>>9)&7==0 else d[cur:cur+1]*dc;cur+=1 if (fl>>9)&7==1 else dc
print(f"  tok={tok.hex(' ')} len={ln.hex(' ')} dist={dist.hex(' ')} lit0={lit[:8].hex(' ')}",flush=True)
