#!/usr/bin/env python3
"""P15-PACK implementation transform (mechanical, identical-by-construction).
Applies P1+P2a+P2b+P5 to port/src/lzmesh_enc.c. Twin blocks (g1_emit +
h3_huf_block) are byte-identical, patched n=2. Committed as provenance;
the shipped artifact is the resulting enc.c diff. Usage: impl_p15_pack.py <file>.
"""
import sys

P = sys.argv[1]
s = open(P).read()


def rep(old, new, n=1):
    global s
    assert s.count(old) == n, f"anchor x{s.count(old)}: {old[:70]!r}"
    s = s.replace(old, new)


# P1a: fuse lastL store into vals-emit loop (twins x2). Same stores, same
# (s,i) order as the deleted walk; lastL read only at pads (after).
rep("""        for (i = 0u; i < strn[s]; i++)
            lzmesh_u35_acc_put(&uacc[i & 7u], &pos[i & 7u],
                               h[s].codes[sp[i]], h[s].lens[sp[i]]);""",
    """        for (i = 0u; i < strn[s]; i++) {
            lzmesh_u35_acc_put(&uacc[i & 7u], &pos[i & 7u],
                               h[s].codes[sp[i]], h[s].lens[sp[i]]);
            /* P15-PACK P1: lastL fused here (was separate walk below). */
            lastL[i & 7u] = h[s].lens[sp[i]];
        }""", n=2)

# P1b: delete the now-redundant lastL walk (twins x2). The lastL[k]=0
# init in the pos-check loop above stays (lanes with no mode-2 syms).
rep("""    for (s = 0u; s < 4u; s++) {
        const uint8_t *sp = str[s];
        if (mode[s] != 2u)
            continue;
        for (i = 0u; i < strn[s]; i++)
            lastL[i & 7u] = h[s].lens[sp[i]];
    }""",
    """    /* P15-PACK P1: lastL walk deleted (fused into vals-emit loop). */""",
    n=2)

# P2a: payload zero byte-loop -> memset (twins x2).
rep("""    for (i = 0u; i < payload; i++)
        dst[bo + i] = 0u;""",
    """    memset(dst + bo, 0, payload); /* P15-PACK P2a (was byte loop). */""",
    n=2)

# P2a': h3_multi RAW zero loop -> memset (x1, cold on bench).
rep("""                    for (t = 0u; t < payload; t++)
                        dst[s + bo + t] = 0u;""",
    """                    memset(dst + s + bo, 0, payload); /* P15-PACK P2a. */""")

# P2b: raw-copy byte-loop -> memmove (twins x2). memmove (not memcpy):
# byte-loop == memmove under any aliasing; streams are malloc'd disjoint
# from dst, but the proof is one word, not one audit.
rep("""        else {
            for (i = 0u; i < strn[s]; i++)
                dst[b++] = sp[i];
        }""",
    """        else {
            /* P15-PACK P2b (was byte loop). */
            memmove(dst + b, sp, strn[s]);
            b += strn[s];
        }""", n=2)

# P5 commentary refresh (stale P2-bitio wording).
rep("""/* LSB-first bit put into zeroed lane base; *pos advances.
 * P2-bitio: byte-at-a-time OR (same bits ORed, same *pos advance). */""",
    """/* LSB-first bit put into lane base; *pos advances.
 * P2-bitio shape (same bits ORed, same *pos advance); P15-PACK P5
 * implements it as one masked 64-bit RMW (was per-byte loop). */""")

# P5: u35_put bit-loop -> masked 64-bit RMW (sole call site: h3 suffix).
# Bits [sh,sh+n) OR'd identically; bytes past the lane end (next lane /
# idx / footer, all mapped: fo+10 capacity checked) read OR-written with
# 0 -> identical bytes. Unaligned-safe via memcpy (P5-W3 precedent).
rep("""static void lzmesh_u35_put(uint8_t *base, unsigned *pos, unsigned val,
                           unsigned n) {
    unsigned p = *pos;
    unsigned b = p >> 3;
    unsigned sh = p & 7u;
    *pos = p + n;
    while (n > 0u) {
        unsigned take = 8u - sh;
        if (take > n)
            take = n;
        base[b] |= (uint8_t)(((val & ((1u << take) - 1u))) << sh);
        val >>= take;
        n -= take;
        b++;
        sh = 0u;
    }
}""",
    """static void lzmesh_u35_put(uint8_t *base, unsigned *pos, unsigned val,
                           unsigned n) {
    /* P15-PACK P5: word RMW (was per-byte loop). Sole caller: h3 suffix
     * (sb<=31). n==0 no-op, n>32 fail-safe two-put (acc_put precedent)
     * preserve the generic contract. */
    unsigned p = *pos;
    unsigned b = p >> 3;
    unsigned sh = p & 7u;
    uint32_t mask;
    uint64_t w, v;
    if (n == 0u)
        return;
    if (n > 32u) {
        lzmesh_u35_put(base, pos, val, 32u);
        lzmesh_u35_put(base, pos, 0u, n - 32u);
        return;
    }
    mask = (n >= 32u) ? 0xFFFFFFFFu : (uint32_t)((1u << n) - 1u);
    v = ((uint64_t)(val & mask)) << sh;
    *pos = p + n;
    memcpy(&w, base + b, sizeof w);
    w |= v;
    memcpy(base + b, &w, sizeof w);
}""")

# P1c (bugfix during battery gate): the lastL[k]=0 init lived in the
# pos-check loop AFTER emit -> it wiped fused stores (66 NEW, all pads).
# Relocate init to the lane-init loop BEFORE emit (unobservable: no
# lastL read between lane-init and pads in either twin).
rep("""    for (k = 0u; k < 8u; k++) {
        if (pos[k] != bitc[k])
            return 0u;
        lastL[k] = 0u;
    }""",
    """    for (k = 0u; k < 8u; k++) {
        if (pos[k] != bitc[k])
            return 0u;
    }""", n=2)
rep("""        start[k] = (unsigned)(b - bo);
        b += laneb[k];
        pos[k] = 0u;
        uacc[k].acc = 0u; /* P6-W4 */""",
    """        start[k] = (unsigned)(b - bo);
        b += laneb[k];
        pos[k] = 0u;
        lastL[k] = 0u; /* P15-PACK P1: init precedes fused emit stores. */
        uacc[k].acc = 0u; /* P6-W4 */""")
rep("""        startb[k] = (unsigned)(b - bo);
        b += laneb[k];
        pos[k] = 0u;
        uacc[k].acc = 0u; /* P6-W4 */""",
    """        startb[k] = (unsigned)(b - bo);
        b += laneb[k];
        pos[k] = 0u;
        lastL[k] = 0u; /* P15-PACK P1: init precedes fused emit stores. */
        uacc[k].acc = 0u; /* P6-W4 */""")

open(P, "w").write(s)
print("IMPL-PATCHED", P)
