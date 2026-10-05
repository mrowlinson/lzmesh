#!/usr/bin/env python3
# mk_canon.py: generate enc-canon.c (B-canon O(n) single-pass vehicle) from base lzmesh_enc.c.
# replaces lzmesh_pack1_canon body: O(maxlen x n) -> count + start-codes + single assign pass.
# success-path codes EXACT (same recurrence, incremental-gap == skip-gap); return EXACT
# (same checked (code,len) pairs + unchanged kraft gate); failure-path partial codes differ
# but unread at all 12 call sites (11x immediate-return-0, 1x fallback-overwrite L16304-10).
# overflow check KEPT per assignment (dead under Kraft-exact, fail-closed-identical).
# usage: python3 mk_canon.py (run from worktree root)
SRC = "port/src/lzmesh_enc.c"
DST = "scratch-flex6/enc-canon.c"

OLD = """    for (len = 1u; len <= maxlen; len++) {
        for (sym = 0u; sym < nsym; sym++) {
            if (lens[sym] != len)
                continue;
            code <<= (len - prev);
            prev = len;
            if (code >= (1u << len))
                return 0u;
            codes[sym] = lzmesh_pack1_rev(code, len);
            code++;
        }
    }
    return 1u;
}"""

NEW = """    /* R28-FLEX6 B-canon: O(n) single-pass (count-then-assign). start[len]
     * replicates the shift-by-gap recurrence incrementally through empty
     * lens (identical: chained <<=1 == single <<=gap); per-len subsequences
     * keep sym order, so assigned codes are EXACT. */
    {
        unsigned bl_count[11] = {0u, 0u, 0u, 0u, 0u, 0u, 0u, 0u, 0u, 0u, 0u};
        unsigned start[11];
        for (sym = 0u; sym < nsym; sym++) {
            unsigned l = lens[sym];
            if (l >= 1u && l <= maxlen)
                bl_count[l]++;
        }
        for (len = 1u; len <= maxlen; len++) {
            code <<= (len - prev);
            prev = len;
            start[len] = code;
            code += bl_count[len];
        }
        for (sym = 0u; sym < nsym; sym++) {
            unsigned l = lens[sym];
            unsigned c;
            if (l == 0u || l > maxlen)
                continue;
            c = start[l]++;
            if (c >= (1u << l))
                return 0u;
            codes[sym] = lzmesh_pack1_rev(c, l);
        }
    }
    return 1u;
}"""

src = open(SRC).read()
assert src.count(OLD) == 1, "OLD anchor not unique: %d" % src.count(OLD)
open(DST, "w").write(src.replace(OLD, NEW))
print("wrote", DST)
