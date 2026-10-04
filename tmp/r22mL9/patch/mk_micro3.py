import sys
src = open(sys.argv[1]).read()
old = "i5ts = (unsigned char *)calloc(size > 0u ? size : 1u, 1u);"
new = """i5ts = (unsigned char *)malloc(size > 0u ? size : 1u);
/* R22-M3: i5ts calloc>malloc (MICRO-3: take-start bitmap write-only;
 * take-start/LIT-off reader legs removed Z-S13TAKE, ho_tc snapshot has
 * zero consumers; receivers direct/flood void it. buffer never read
 * under any env: zeroing unobservable. OOM behavior identical (same
 * NULL check below). L9-only alloc: L5-neutral by construction. */"""
assert src.count(old) == 1, f"match count {src.count(old)}"
open(sys.argv[2], "w").write(src.replace(old, new))
print("M3 patched OK")
