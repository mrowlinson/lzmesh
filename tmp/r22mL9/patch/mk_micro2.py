import sys
src = open(sys.argv[1]).read()
old = """    uint64_t v;
    if (n == 0u)
        return;
    v = (uint64_t)(val & ((1u << n) - 1u));"""
new = """    uint64_t v;
    /* R22-M2: n==0 early return deleted (MICRO-2: n in 1..10 proven at sole
     * call site p16_huf_emit; census n0=0 both flagships; FULL/HOLD/FRESH/d77
     * prove globally). Fall-through with n==0 would flush + no-op store. */
    v = (uint64_t)(val & ((1u << n) - 1u));"""
assert src.count(old) == 1, f"match count {src.count(old)}"
open(sys.argv[2], "w").write(src.replace(old, new))
print("M2 patched OK")
