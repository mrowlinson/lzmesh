import sys
# census patch: B1-arm counters on enc-m23b1p2.c copy (NVME only, never committed)
src = open(sys.argv[1]).read()
hdr = "#include <stdio.h>\n"
assert src.count(hdr) >= 1
src = src.replace(hdr, hdr + """/* R23-B1CENSUS (instrumentation, NVME-only): B1-arm counters. */
static unsigned long b1c_region = 0, b1c_ntok0 = 0, b1c_cow = 0, b1c_it = 0,
    b1c_litcut = 0, b1c_restore = 0, b1c_skip = 0;
__attribute__((destructor)) static void b1c_report(void) {
    fprintf(stderr, "B1CENSUS region=%lu ntok0=%lu cow=%lu it=%lu litcut=%lu restore=%lu skip=%lu\\n",
        b1c_region, b1c_ntok0, b1c_cow, b1c_it, b1c_litcut, b1c_restore, b1c_skip);
}
""", 1)
a1 = """                b1cow.dst = toks0;
                b1cow.n = ntok0;"""
assert src.count(a1) == 1, f"a1 {src.count(a1)}"
src = src.replace(a1, a1 + "\n                b1c_region++; b1c_ntok0 += (unsigned long)ntok0;")
a2 = """                if (cow != NULL && cow->dst != NULL && !*cow->done) {
                    memcpy(cow->dst, toks, cow->n * sizeof *toks);
                    *cow->done = 1;
                }"""
assert src.count(a2) == 1, f"a2 {src.count(a2)}"
src = src.replace(a2, a2.replace("*cow->done = 1;", "*cow->done = 1; b1c_cow++;"))
a3 = """                memcpy(toks0, toks, ntok0 * sizeof *toks0);
                b1backed = 1;"""
assert src.count(a3) == 1, f"a3 {src.count(a3)}"
src = src.replace(a3, a3 + " b1c_it++;")
a4 = """                toks[i].litrun -= (uint32_t)(cutpos - pos);
                litcut = 1;"""
assert src.count(a4) == 1, f"a4 {src.count(a4)}"
src = src.replace(a4, a4 + " b1c_litcut++;")
a5 = """            if (toks0 != NULL && b1backed) {
                ntok = ntok0;
                memcpy(toks, toks0, ntok0 * sizeof *toks);
            }"""
assert src.count(a5) == 2, f"a5 {src.count(a5)}"
src = src.replace(a5, """            if (toks0 != NULL && b1backed) {
                ntok = ntok0;
                memcpy(toks, toks0, ntok0 * sizeof *toks);
                b1c_restore++;
            } else if (toks0 != NULL) { b1c_skip++; }""")
open(sys.argv[2], "w").write(src)
print("B1CENSUS patched OK")
