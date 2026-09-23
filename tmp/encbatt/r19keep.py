#!/usr/bin/env python3
"""R19 KEEP: causal keep-edge sweep (ARCH-KEEP leg).
Fixed 128B period-8 bulk + random prefix L=0..64 (seed fixed):
map COMP<->RAW flip (block0 tag + lens) oracle vs port, L1/L5/L9.
Quantifies keep-gap direction/width on one content axis (vis4 showed
port keep fragile to single defects). Out: r19work/keep.log"""
import random
import subprocess

PORT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo"
WORK = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/r19work"
ORACLE = PORT + "/oracle_probe"
PCLI = PORT + "/port_cli"


def enc(probe, level, data):
    p = subprocess.run([probe, "enc", "e%02x" % level], input=data,
                       capture_output=True, timeout=60)
    return p.stdout if p.returncode == 0 else None


def frame(buf):
    # (nblocks, tag0, ds0, total_len)
    if buf is None:
        return ("ENC-FAIL",)
    tags = []
    pos = 0
    while pos < len(buf):
        t = buf[pos]
        if t == 0xFF:
            break
        if t == 0x00:
            ds = int.from_bytes(buf[pos + 1:pos + 5], "little")
            tags.append(("RAW", ds))
            pos += 5 + ds
        elif t == 0x01:
            ds = int.from_bytes(buf[pos + 1:pos + 5], "little")
            fo = int.from_bytes(buf[pos + 7:pos + 9], "little")
            tags.append(("COMP", ds))
            pos += fo + 10
        else:
            return ("BADTAG",)
    return (len(tags), tags[0] if tags else None, len(buf))


def main():
    import os
    os.makedirs(WORK, exist_ok=True)
    rng = random.Random(31337)
    prefix = bytes(rng.randint(1, 255) for _ in range(64))
    per = bytes((i * 37 + 11) % 251 + 1 for i in range(8))
    bulk = bytes((per * 16)[:128])
    log = open(WORK + "/keep.log", "w")
    for lv in (1, 5, 9):
        log.write("== L%d ==\n" % lv)
        for L in range(0, 66, 2):
            data = prefix[:L] + bulk
            ofr = frame(enc(ORACLE, lv, data))
            pfr = frame(enc(PCLI, lv, data))
            mark = ""
            if ofr[1] != pfr[1]:
                mark = " SPLIT"
            log.write("L=%2d n=%3d o=%s p=%s%s\n"
                      % (L, len(data), ofr, pfr, mark))
    log.close()
    print(open(WORK + "/keep.log").read())


if __name__ == "__main__":
    main()
