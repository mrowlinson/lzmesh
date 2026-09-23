"""V3-08 follow-up: true+1 phenomenon scope. Logs v308.log"""
import os, sys, struct
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dlopen_harness import apple_decode, apple_encode, E05
from forge_v1 import v1_cell
from forge_v3 import run_block_small100

LOG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "v308.log")
def log(s):
    print(s, flush=True)
    open(LOG, "a").write(s + "\n")

def t(name, src, cap):
    ret, out, _ = apple_decode(src, cap, E05)
    log(f"{name}: ret={ret} cap={cap} srclen={len(src)} outlen={len(out)} head={out[:8].hex() if out else ''}")

def main():
    open(LOG, "w").write("")
    # A: compressed V1-base true100 forged 99/100/101/102, caps 128/101/100/200
    base, _ = v1_cell(23, 23)
    for fds in [99, 100, 101, 102]:
        b = bytearray(base)
        struct.pack_into("<I", b, 1, fds)
        for cap in [100, 101, 128, 200]:
            t(f"A-comp-fds{fds}-cap{cap}", bytes(b), cap)
    # B: empty-region comp true100 forged 101
    blk = run_block_small100(first=True)
    s = blk + b"\xff"
    b = bytearray(s)
    struct.pack_into("<I", b, 1, 101)
    for cap in [100, 101, 128]:
        t(f"B-empty-f101-cap{cap}", bytes(b), cap)
    # C: raw true16 forged 15/16/17. raw payload 16B 'Z'
    pay = b"Z" * 16
    for fds in [15, 16, 17]:
        raw = struct.pack("<BI", 0x00, fds) + pay + b"\xff"
        # note: forged 17 claims 17 payload bytes but only 16 present + END byte follows; walk lands mid?
        for cap in [16, 17, 32]:
            t(f"C-raw-fds{fds}-cap{cap}", raw, cap)
    # D: Apple real encode 1K, patch first-block ds +1
    src = bytes((i * 7919 + 13) & 0xFF for i in range(1024))
    eret, enc = apple_encode(src, E05)
    log(f"D-carrier enclen={len(enc)}")
    # assume single block? walk first block
    if enc[0] == 0x01:
        ds0 = struct.unpack_from("<I", enc, 1)[0]
        log(f"D ds0={ds0}")
        for delta in [0, 1, 2, -1]:
            b = bytearray(enc)
            struct.pack_into("<I", b, 1, (ds0 + delta) & 0xFFFFFFFF)
            for cap in [1024, 1025, 2048]:
                t(f"D-apple-d{delta:+d}-cap{cap}", bytes(b), cap)
    elif enc[0] == 0x00:
        ds0 = struct.unpack_from("<I", enc, 1)[0]
        log(f"D raw ds0={ds0}")
        for delta in [0, 1]:
            b = bytearray(enc)
            struct.pack_into("<I", b, 1, (ds0 + delta) & 0xFFFFFFFF)
            t(f"D-raw-d{delta:+d}", bytes(b), 2048)

if __name__ == "__main__":
    main()
