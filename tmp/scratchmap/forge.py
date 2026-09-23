#!/usr/bin/env python3
"""forge footer counts of block0 in a copy of enc file. own code.
usage: forge.py <in_enc> <out_enc> [tok=N] [len=N] [lit=N] [dist=N]
patches ONLY the 4 count u16s of block0's footer; offsets/modes untouched.
"""
import struct, sys

def main():
    inp, outp = sys.argv[1], sys.argv[2]
    mods = {}
    for a in sys.argv[3:]:
        k, v = a.split('=')
        mods[k] = int(v)
    b = bytearray(open(inp, 'rb').read())
    assert b[0] == 0x01, "block0 must be COMP"
    foff = struct.unpack_from('<H', b, 7)[0]
    fp = foff
    flags, tc, lc, litc, dc = struct.unpack_from('<HHHHH', b, fp)
    print(f"orig: flags=0x{flags:04x} tok={tc} len={lc} lit={litc} dist={dc}")
    tc = mods.get('tok', tc); lc = mods.get('len', lc)
    litc = mods.get('lit', litc); dc = mods.get('dist', dc)
    # keep flags
    struct.pack_into('<HHHHH', b, fp, flags, tc, lc, litc, dc)
    print(f"forged: tok={tc} len={lc} lit={litc} dist={dc}")
    open(outp, 'wb').write(b)

if __name__ == '__main__':
    main()
