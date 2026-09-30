#!/usr/bin/env python3
"""P14-STRUCT bed v2: F1 fixpoint take-delta (pass-1 vs final takes).
Applies on top of bed_patch.py output. Usage: bed_patch2.py <file>."""
import sys

P = sys.argv[1]
s = open(P).read()


def rep(old, new, n=1):
    global s
    assert s.count(old) == n, f"anchor x{s.count(old)}: {old[:70]!r}"
    s = s.replace(old, new)


rep("""long p14_bed_h3n = 0, p14_bed_h3multi = 0;
""", """long p14_bed_h3n = 0, p14_bed_h3multi = 0;
long p14_bed_fx_n = 0, p14_bed_fx_ident = 0;
""")

rep("""        p14_bed_tw, p14_bed_te);
}
""", """        p14_bed_tw, p14_bed_te);
    fprintf(stderr, "P14BED2 fixpoint_n=%ld takes_ident=%ld\\n",
            p14_bed_fx_n, p14_bed_fx_ident);
}
""")

rep("""            free(l1cuts);
            /* Fail-safe: pass-1 takes + F1 split. (Keep-latest was
""", """            free(l1cuts);
            p14_bed_fx_n++;
            if (ntok == ntok0
                && memcmp(toks, toks0, ntok * sizeof *toks) == 0)
                p14_bed_fx_ident++;
            /* Fail-safe: pass-1 takes + F1 split. (Keep-latest was
""")

open(P, "w").write(s)
print("BED2-PATCH-OK")
