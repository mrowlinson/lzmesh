"""R24-HUF v2: pack L9 code+len tables in the carried struct (table-repack).

v1 (emit-local pk[]) FAILED: compiler SROA'd fill+use in one function and
reloaded codes/lens directly (inner loop still ldrb+ldrh; +736B text for
nothing). v2 fills h[s].packed[] in MEASURE and consumes in EMIT across
the ctx round-trip (opaque at -O2, no LTO): inner loop does ONE table
load (ldr w, packed[byte]) + extracts.

Hot loop p16_huf_emit data loop dual-loads h[s].codes[sp[i]] (u16) +
h[s].lens[sp[i]] (u8) per symbol (~24K syms mixed-L9). v2: single
packed u32 (code|len<<16, put_l0 precedent) + extract; put_huff body
untouched (mask kept; M2-proof covers n==0 at this sole site).

Scope: lzmesh_g1_huff += packed[256] (additive; old fields kept) +
measure fill (mode-2, post-gates) + p16 hot site. g1_emit L1 path
untouched (keeps old loads; fills nothing). ctx memcpy grows by
4KB/block-carry (both sides same TU, consistent; no persistence/ABI).
L0-inert by dispatch (L0 never enters u37; see LANE).
"""
import sys

src = open(sys.argv[1]).read()

# 1. struct: additive packed table (anchor thru vals+bm: unique to
#    lzmesh_g1_huff; u35 twin has no bm).
old_struct = """    uint8_t vals[256];
    uint32_t bm;"""
new_struct = """    uint8_t vals[256];
    /* R24-HUF: packed code|len<<16 (filled in measure, used in emit). */
    uint32_t packed[256];
    uint32_t bm;"""
assert src.count(old_struct) == 1, f"struct match {src.count(old_struct)}"
src = src.replace(old_struct, new_struct)

# 2. measure fill: post-gates, pre-stash (anchor: ctx stash block).
old_stash = """    if (ctx != NULL) {
        memcpy(ctx->h, h, sizeof ctx->h);"""
new_stash = """    /* R24-HUF: pack mode-2 tables once (post-gates: no wasted fill
     * on measure-fail paths). */
    for (s = 0u; s < 4u; s++) {
        if (mode[s] != 2u)
            continue;
        for (i = 0u; i < 256u; i++)
            h[s].packed[i] = (uint32_t)h[s].codes[i]
                | ((uint32_t)h[s].lens[i] << 16);
    }
    if (ctx != NULL) {
        memcpy(ctx->h, h, sizeof ctx->h);"""
assert src.count(old_stash) == 1, f"stash match {src.count(old_stash)}"
src = src.replace(old_stash, new_stash)

# 3. emit hot site: single packed load + extract (p16-unique anchor via
#    the R9/R11 comment; g1_emit L1 twin deliberately untouched).
old_hot = """            /* R9-TEXT1-E1: hottest put site (~77k calls/rep text-L1).
             * R11-L1CONT2-H3: huff specialization (n in 1..10: table
             * built from this stream, q-floor+rank cap 10). */
            lzmesh_u35_acc_put_huff(&uacc[i & 7u], &pos[i & 7u],
                                    h[s].codes[sp[i]],
                                    h[s].lens[sp[i]]);"""
new_hot = """            /* R9-TEXT1-E1: hottest put site (~77k calls/rep text-L1).
             * R11-L1CONT2-H3: huff specialization (n in 1..10: table
             * built from this stream, q-floor+rank cap 10). */
            /* R24-HUF: single packed load (was codes+lens dual load). */
            { uint32_t e = h[s].packed[sp[i]];
              lzmesh_u35_acc_put_huff(&uacc[i & 7u], &pos[i & 7u],
                                      e & 0xFFFFu, e >> 16); }"""
assert src.count(old_hot) == 1, f"hot match {src.count(old_hot)}"
src = src.replace(old_hot, new_hot)

open(sys.argv[2], "w").write(src)
print("HUF v2 packed OK")
