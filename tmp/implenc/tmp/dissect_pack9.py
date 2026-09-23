#!/usr/bin/env python3
import struct, sys
def dissect(name, out_hex):
    b = bytes.fromhex(out_hex)
    tag = b[0]; ds = struct.unpack_from('<I', b, 1)[0]
    bo = struct.unpack_from('<H', b, 5)[0]; fo = struct.unpack_from('<H', b, 7)[0]
    print(f"== {name}: n={len(b)} tag={tag:02x} ds={ds} bo={bo} fo={fo} body={fo-9} region={fo-bo}")
    f = b[fo:fo+10]
    modes, tc, lc, litc, dc = struct.unpack('<HHHHH', f)
    print(f"   footer: modes=0x{modes:04x} tc={tc} lc={lc} litc={litc} dc={dc} END={b[fo+10]:02x}")
    print(f"   mstr lit={modes&7} tok={(modes>>3)&7} len={(modes>>6)&7} dist={(modes>>9)&7}")
    print(f"   body[{9}:{fo}]: {b[9:fo].hex()}")
    if fo > bo:
        print(f"   region[{bo}:{fo}]: {b[bo:fo].hex()} ib={b[fo-1]>>3}")
    return b
e5 = "01fe010000400045000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f202122232425262728292a2b2cff032522ff6b010000061306020000080800020008002c000200ff"
h1 = "01fe0100000f008701c0fffa010000020005007e000000c283cbde07b62fabe05b207d4fb52ab78cc6b36c76008ab416554d570e19c9bf110156f0d6103c574d3b08c2da02e32b4a2b5774b1711fb881aded36d2eb29dd0493f28aade4fde931f62d25ce78b2330046b1c8415fbb7eb00b1be331de2ef02e056e69f94d3b04433bb8821f4f3a038e5f469891071e331eaf73fef369bfc7a36e7d231794950003e31b810e32f7a69d5f06db143f22dfa1224c9742b11926b42c604317a0951247a9a7bcc2b44e88fa46e19a2d11e365524d278d45fbb18896f595235d3f4f922108e7c66385e4f6ff9f8310a20715d4cca3f9b70dc0053d789708e3b05d1ea03adaafecd25d246c88be5b286e50ad7e4e77436c4f74dde3d56836ca8174af2cd02b0c12aee7df04e3704d07f24de759eca527ffe5ef859d373e6e8f429cc626e40c783dc2d04a3ae094cffb0bcdcf78c336905f0ae378798f7407fc4fdb706a0c8ae4db8fcc368848a06124900b3db36b4969d7fa1ebabeafaae360719f30a7f90476ebb66ddb320a0001000500fe010000ff"
be = dissect("e5", e5)
bh = dissect("h1", h1)
# e5 body parse: lit44 @9..53, then tok? len? dist? region[64:69]
print("e5 lits:", be[9:53].hex())
print("e5 mid[53:64]:", be[53:64].hex(), " region[64:69]:", be[64:69].hex())
# h1: lit-HUF: no lit bytes; tok1? len? dist0; region[15:391]
print("h1 mid[9:15]:", bh[9:15].hex())
print("h1 region tail[380:391]:", bh[380:391].hex())
print("h1 footer bytes:", bh[391:402].hex())
