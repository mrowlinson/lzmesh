#!/usr/bin/env python3
# walk6: block walk per S2 (allowed spec). terse.
import struct, sys, os
def walk(p):
    b = open(p,'rb').read()
    n = len(b); pos = 0; blks = []; nb = 0
    while True:
        assert nb < 100000, "bound blocks"
        if pos >= n: return (False, f"oob pos={pos} n={n}", blks)
        t = b[pos]
        if t == 0xFF:
            trail = n - pos - 1
            return (trail==0, f"END@{pos} trail={trail}", blks)
        elif t == 0x00:
            if pos+5 > n: return (False,"trunc raw hdr",blks)
            ds = struct.unpack_from('<I', b, pos+1)[0]
            blks.append(('raw',pos,ds,5+ds,None))
            pos += 5+ds; nb+=1
        elif t == 0x01:
            if pos+9 > n: return (False,"trunc comp hdr",blks)
            ds = struct.unpack_from('<I', b, pos+1)[0]
            bo = struct.unpack_from('<H', b, pos+5)[0]
            fo = struct.unpack_from('<H', b, pos+7)[0]
            tot = fo+10
            f = None
            if pos+fo+10 <= n:
                f = struct.unpack_from('<HHHHH', b, pos+fo)
            blks.append(('comp',pos,ds,tot,(bo,fo,f)))
            pos += tot; nb+=1
        else:
            return (False, f"badtag 0x{t:02x}@{pos}", blks)
if __name__ == "__main__":
    assert len(sys.argv) >= 2
    for p in sys.argv[1:]:
        assert os.path.isfile(p)
        ok, msg, blks = walk(p)
        ds = sum(x[2] for x in blks)
        print(f"{os.path.basename(p)} ok={int(ok)} {msg} nblk={len(blks)} dssum={ds}")
        for k,pos,d,tot,f in blks[:8]:
            if k=='raw': print(f"  raw@{pos} ds={d} len={tot}")
            else:
                bo,fo,ff = f if f else (0,0,None)
                print(f"  comp@{pos} ds={d} len={tot} bo={bo} fo={fo} footer={ff}")
