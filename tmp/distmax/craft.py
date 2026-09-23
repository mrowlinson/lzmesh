#!/usr/bin/env python3
"""OF-05 block crafter: [raw A] + [single crafted comp, no Huffman] + FF.
Comp block: tok0 = rep0 fill (d=1, len D2), tok1 = new_dist probe (d=D2, len ML).
Mutable single distance with dst=A+D2 (arbitrary A,D2 -- no encoder needed).
Positive control: decode must return total + byte-exact expected output.
"""
import random, struct, sys

def enc_inv(t):
    v = t + 7
    k = v.bit_length() - 1 - 3
    lo = v & 7
    suf = (v >> 3) & ((1 << k) - 1) if k > 0 else 0
    return k, lo, suf

def craft(A, D2, ML, seed):
    assert A >= 1 and D2 >= 9 and ML >= 2
    rng = random.Random(seed)
    raw = rng.randbytes(A) if hasattr(rng, "randbytes") else bytes(rng.getrandbits(8) for _ in range(A))
    fillb = raw[-1:]
    # block params
    assert ML - 2 < 31, "keep probe match escape-free"
    tok_fill = 0x07  # lit0,new0,rep0,len-esc
    tok_probe = 0x20 | (ML - 2)  # lit0,new1,len direct
    lenbytes = b"\xff" + struct.pack("<I", D2 - 9)
    assert len(lenbytes) == 5
    k, lo, suf = enc_inv(D2)
    assert (8 << k) + lo + 8*suf - 7 == D2, "inverse check"
    sym = (k << 3) | lo
    # bitstream: lane0 = suffix k bits, lanes1-7 empty
    P = (k + 7)//8 or 1
    pay = bytearray(P)
    for i in range(k):
        if (suf >> i) & 1: pay[i//8] |= 1 << (i % 8)
    ib = P.bit_length()  # floor(log2(P))+1
    assert 1 <= ib <= 23
    idx_size = max(4, (7*ib + 12)//8)
    # pack fields f0=P, f1..f6=0 LSB-first (7*ib bits), ib in top5 of last byte
    idx = bytearray(idx_size)
    v = P  # f0 at bit0; rest zero
    for i in range((7*ib + 7)//8):
        if i < idx_size: idx[i] = (v >> (8*i)) & 0xFF
    idx[-1] |= ib << 3
    region = bytes(pay) + bytes(idx)
    # assemble comp block
    ds = D2 + ML
    body = bytes([tok_fill, tok_probe]) + lenbytes + bytes([sym])
    bo = 9 + len(body)
    fo = bo + len(region)
    hdr = b"\x01" + struct.pack("<IHH", ds, bo, fo)
    footer = struct.pack("<HHHHH", 0, 2, 5, 0, 1)
    comp = hdr + body + region + footer
    assert len(comp) == fo + 10
    stream = b"\x00" + struct.pack("<I", A) + raw + comp + b"\xff"
    # expected output
    out = bytearray(raw + fillb * D2)
    dst = A + D2
    for i in range(ML):
        out.append(out[dst - D2 + i])
    assert len(out) == A + D2 + ML
    return stream, bytes(out), {"k": k, "lo": lo, "suf": suf, "sym": sym,
                                "P": P, "ib": ib, "dst": dst, "total": len(out)}

def main(a):
    A, D2, ML, seed, olz, obin = int(a[1]), int(a[2]), int(a[3]), int(a[4]), a[5], a[6]
    s, o, m = craft(A, D2, ML, seed)
    open(olz, "wb").write(s); open(obin, "wb").write(o)
    print("craft A=%d D2=%d ML=%d comp_len=%d stream=%d total=%d dst=%d k=%d sym=0x%02x" % (
        A, D2, ML, len(s)-A-5-1, len(s), m["total"], m["dst"], m["k"], m["sym"]))

if __name__ == "__main__":
    main(sys.argv)
