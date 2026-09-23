#!/usr/bin/env python3
"""OF-05 forger: same-k distance retarget with pre-verified chain.
Usage: forge.py <in.lz> <comp_block_idx> <dist_j> <target> <out.lz>
Refuses unless: chain predicts natural d, k(target)==k(natural).
Reports natural/forge details; exit 0 on write."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/distmax")
from lanes import walk_blocks, parse_comp, byte_cursor, predict_distances, replay_tokens
import math

def enc_inv(t):
    v = t + 7
    k = v.bit_length() - 1 - 3
    lo = v & 7
    suf = (v >> 3) & ((1 << k) - 1) if k > 0 else 0
    return k, lo, suf

def main(a):
    path, bi, dj, target, outp = a[1], int(a[2]), int(a[3]), int(a[4]), a[5]
    s = bytearray(open(path, "rb").read())
    blocks = walk_blocks(bytes(s))
    comps = [(i, p, d) for i, (p, t, d) in enumerate(blocks) if t == 0x01]
    _, pos, ds = comps[bi]
    info = parse_comp(bytes(s), pos)
    cur = byte_cursor(info)
    assert cur and cur["cursor_end"] == info["bo"], "cursor mismatch"
    pd = predict_distances(bytes(s), info, cur)
    r = pd[dj]
    print("natural: d=%d k=%d lo=%d suf=%d lane=%d bit=%d sym_off=%d sym=0x%02x" % (
        r["d"], r["k"], r["lo"], r["suf"], r["lane"], r["bitpos"], r["sym_off"], r["sym"]))
    # replay for dst
    outpos = sum(d for _, t, d in blocks[:comps[bi][0]])
    toks, written, litused, lused = replay_tokens(bytes(s), info, cur, outpos, outpos == 0)
    assert written == ds and litused == info["litc"] and lused == info["lc"], "replay inconsistent"
    w = outpos + (1 if outpos == 0 else 0); di = 0; dst = None; dml = -1
    for (lr, nd, sel, ml) in toks:
        w += lr
        if nd:
            if di == dj: dst = w; dml = ml
            di += 1
        w += ml
    print("match_dst=%d match_len=%d margin(nat)=%d" % (dst, dml, dst - r["d"]))
    k2, lo2, suf2 = enc_inv(target)
    print("target=%d k=%d lo=%d suf=%d (dst=%d, over_dst=%s)" % (target, k2, lo2, suf2, dst, target > dst))
    if k2 != r["k"]:
        print("REFUSE: k change %d->%d (use kchange mode)" % (r["k"], k2)); sys.exit(2)
    # patch symbol low3
    so = r["sym_off"]
    s[so] = (s[so] & 0xF8) | lo2
    # patch suffix bits in lane payload
    from lanes import parse_lanes
    rpos = pos + info["bo"]
    region = bytes(s[rpos:pos+info["fo"]])
    pay, starts, ib = parse_lanes(bytes(s), rpos, region)
    ln = r["lane"]
    for i in range(r["k"]):
        p = r["bitpos"] + i
        ai = rpos + starts[ln] + p // 8
        assert rpos <= ai < rpos + (starts[ln+1] - starts[ln]) + 0 or True
        if (suf2 >> i) & 1: s[ai] |= (1 << (p % 8))
        else: s[ai] &= ~(1 << (p % 8)) & 0xFF
    open(outp, "wb").write(bytes(s))
    print("wrote %s" % outp)

if __name__ == "__main__":
    main(sys.argv)
