#!/usr/bin/env python3
"""smoke.py — harness positive controls, copysteps-A tmp only."""
import os, subprocess, struct, sys
W = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/copystepsA"
H = os.path.join(W, "mesh_copy_probe")

def run_case(name, enc_bytes, exp_size, exp_out):
    enc_p = os.path.join(W, f"smoke_{name}.enc")
    out_p = os.path.join(W, f"smoke_{name}.out")
    with open(enc_p, "wb") as f:
        f.write(enc_bytes)
    r = subprocess.run([H, enc_p, str(exp_size), out_p],
                       capture_output=True, text=True, timeout=30)
    print(f"--- {name} ---")
    print("stdout:", r.stdout.strip())
    print("stderr:", r.stderr.strip()[-500:] if r.stderr else "")
    print("exit:", r.returncode)
    if r.returncode != 0:
        print("HARNESS FAIL");
        return False
    with open(out_p, "rb") as f:
        got = f.read()
    # parse RET
    ret = None
    for tok in r.stdout.split():
        if tok.startswith("RET="):
            ret = int(tok.split("=")[1])
    ok_len = (ret == exp_size)
    ok_bytes = (got[:len(exp_out)] == exp_out)
    print(f"ret==exp? {ok_len} bytes_match? {ok_bytes} got={got[:16].hex()} exp={exp_out[:16].hex()}")
    return ok_len and ok_bytes

ok = True
# S2.7: "A" -> 00 01 00 00 00 41 ff
ok &= run_case("A", bytes.fromhex("00 01 00 00 00 41 ff"), 1, b"A")
# S2.7: "AB"
ok &= run_case("AB", bytes.fromhex("00 02 00 00 00 41 42 ff"), 2, b"AB")
# S3.13: 'A'*16M -> 27 bytes (heavy but decisive); decoded 16777216
# run it — 16MB buffers fine
try:
    enc27 = bytes.fromhex("01 00 00 00 01 10 00 10 00 41 07 ff f6 ff ff 00 09 00 01 00 05 00 01 00 00 00 ff".replace(" ",""))
    # fix: spec string "01 00 00 00 01 10 00 10 00 41 07 ff f6 ff ff 00 09 00 01 00 05 00 01 00 00 00 ff"
    enc27 = bytes.fromhex("01"+"00000001"+"1000"+"1000"+"4107fff6ffff00"+"0900"+"0100"+"0500"+"0100"+"0000"+"ff")
    print("enc27 len", len(enc27), enc27.hex())
    ok27 = run_case("RUN27", enc27, 16777216, b"A"*32)
    # only checked prefix 32 + ret; full 16M compare too slow to print but cheap to check
    import hashlib
    with open(os.path.join(W,"smoke_RUN27.out"),"rb") as f:
        d=f.read()
    print("RUN27 full check len", len(d), "all-A?", d==b"A"*16777216)
    ok &= (d==b"A"*16777216) and ok27
except Exception as ex:
    print("RUN27 exception", ex)
    ok = False
print("SMOKE_OVERALL", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
