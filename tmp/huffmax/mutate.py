#!/usr/bin/env python3
"""mutate.py — bit-precise lane-aware mutator + decode oracle.
Maps (lane,bitpos)->file offset, flips/writes bits LSB-first, no-shift only.
Usage: imported as module; see run_mutations.py for batch driver.
All paths under scratch dir. No LZMESH-repo reads.
"""
import struct, subprocess, os

SCRATCH='/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/huffmax'
PROBE=f'{SCRATCH}/huffmax_probe'
DECOUT=f'{SCRATCH}/decout'

def u16(b,o): return b[o]|(b[o+1]<<8)
def u32(b,o): return b[o]|(b[o+1]<<8)|(b[o+2]<<16)|(b[o+3]<<24)

class Block:
    def __init__(self, data, pos):
        self.data=bytearray(data)
        self.pos=pos
        assert data[pos]==0x01
        self.ds=u32(data,pos+1); self.bo=u16(data,pos+5); self.fo=u16(data,pos+7)
        self.flags=u16(data,pos+self.fo)
        self.tc=u16(data,pos+self.fo+2); self.lc=u16(data,pos+self.fo+4)
        self.litc=u16(data,pos+self.fo+6); self.dc=u16(data,pos+self.fo+8)
        self.modes=[(self.flags>>(3*i))&7 for i in range(4)]
        self.counts=[self.litc,self.tc,self.lc,self.dc]
        rs=self.fo-self.bo
        last=data[pos+self.fo-1]
        self.ib=last>>3
        self.isize=max(4,(7*self.ib+12)//8)
        self.ps=rs-self.isize
        self.base=pos+self.bo
        self.lens=[]
        for i in range(7):
            bit=i*self.ib; byte=self.ps+bit//8
            w=struct.unpack_from('<I',bytes(data[self.base+byte:self.base+byte+4]))[0]
            self.lens.append((w>>(bit%8))&((1<<self.ib)-1))
        self.lens.append(self.ps-sum(self.lens))
        self.lane_off=[0]*8
        s=0
        for i,L in enumerate(self.lens):
            self.lane_off[i]=s; s+=L
    def fileoff(self, lane, bitpos):
        """file offset + bit-in-byte for (lane,bitpos) LSB-first."""
        byte=self.base+self.lane_off[lane]+bitpos//8
        bit=bitpos%8
        return byte,bit
    def getbit(self, lane, bitpos):
        fo,bi=self.fileoff(lane,bitpos)
        return (self.data[fo]>>bi)&1
    def getbits(self, lane, bitpos, n):
        v=0
        for i in range(n):
            v|=self.getbit(lane,bitpos+i)<<i
        return v
    def setbits(self, lane, bitpos, n, val):
        for i in range(n):
            fo,bi=self.fileoff(lane,bitpos+i)
            if (val>>i)&1: self.data[fo]|=(1<<bi)
            else: self.data[fo]&=~(1<<bi)
    def flipbit(self, lane, bitpos):
        fo,bi=self.fileoff(lane,bitpos)
        self.data[fo]^=(1<<bi)
    def save(self, path):
        open(path,'wb').write(self.data)

def find_block(data, want):
    pos=0; bi=0
    while True:
        tag=data[pos]
        if tag==0xFF: raise ValueError("END before block")
        if tag==0x00:
            ds=u32(data,pos+1); pos+=5+ds; bi+=1; continue
        if tag!=0x01: raise ValueError("BADTAG")
        if bi==want: return pos
        fo=u16(data,pos+7); pos+=fo+10; bi+=1

def decode_file(path):
    """Run Apple decoder via probe. Returns (retval, outpath)."""
    os.makedirs(DECOUT, exist_ok=True)
    base=os.path.basename(path)
    out=f'{DECOUT}/{base}.out'
    p=subprocess.run([PROBE,'dec',path,out],capture_output=True,text=True)
    # stdout last line is retval
    try: ret=int(p.stdout.strip().split()[-1])
    except: ret=-1
    return ret, out, p.stderr.strip()
