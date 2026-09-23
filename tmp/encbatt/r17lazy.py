#!/usr/bin/env python3
"""R17 lazy: first-take-pos probe vs u3_lazy_decide (ARCH-LAZY leg).
Inputs: period-p base (p=16) with single defect byte at offset d,
lengths ~200, L5/L9. Decode oracle first-take pos from first token
(V1+1; esc3 reads lit-extra). Compare take/skip pattern across the
defect sweep vs long-take + L5-short/L9-skip model expectations:
- long (ml>38 at p): must take at p regardless of +1.
- L9 short L<=4 at +1: must take cur.
Record (no land without finder proof). Out: r17work/lazy.log"""
import subprocess
from collections import Counter

PORT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo"
WORK = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/r17work"
ORACLE = PORT + "/oracle_probe"

def enc(level, data):
    p = subprocess.run([ORACLE, "enc", "e%02x" % level], input=data,
                       capture_output=True, timeout=60)
    return p.stdout if p.returncode == 0 else None

def first_take(buf):
    # single COMP no-H only; returns (take_pos, tok0, is_new) or None
    if buf[0] != 0x01:
        return None
    ds = int.from_bytes(buf[1:5], "little")
    bo = int.from_bytes(buf[5:7], "little")
    fo = int.from_bytes(buf[7:9], "little")
    if bo != fo:
        return ("HUF", None, None)
    f = buf[fo:fo + 10]
    modes = int.from_bytes(f[0:2], "little")
    tokc = int.from_bytes(f[2:4], "little")
    lenc = int.from_bytes(f[4:6], "little")
    litc = int.from_bytes(f[6:8], "little")
    distc = int.from_bytes(f[8:10], "little")
    m = [(modes >> s) & 7 for s in (0, 3, 6, 9)]
    cnt = [litc, tokc, lenc, distc]
    nb = [1 if (c and mm == 1) else (0 if c == 0 else c)
          for c, mm in zip(cnt, m)]
    pay = buf[9:bo]
    if sum(nb) != len(pay):
        return None
    lit = pay[0:nb[0]]
    t0 = pay[nb[0]]
    is_new = bool(t0 & 0x20)
    v1 = (t0 >> 6) & 3
    if v1 == 3:
        le = pay[nb[0] + nb[1]]  # first len byte = lit-extra
        v1 = le + 3 + 1  # lit_run=v1extra+3? lit=v1+1: esc3 rest=lit-4
        # S3.10: lit_run=lit-1, extra=lit-4 → lit=extra+4
        v1 = le + 4 - 1
    take = v1 + 1
    return (take, t0, is_new)

def main():
    import os
    os.makedirs(WORK, exist_ok=True)
    log = open(WORK + "/lazy.log", "w")
    for lv in (5, 9):
        takes = {}
        huf = raw = 0
        for d in range(0, 48, 2):
            n = 64
            base = bytes((i * 37 + 11) % 251 + 1 for i in range(8))
            data = bytearray((base * (n // 8 + 1))[:n])
            data[d] ^= 0xFF
            if data[d] == 0:
                data[d] = 1
            b = enc(lv, bytes(data))
            if b is None or b[0] != 0x01:
                raw += 1
                continue
            ft = first_take(b)
            if ft is None:
                raw += 1
            elif ft[0] == "HUF":
                huf += 1
            else:
                takes[d] = ft
        log.write("L%d: raw/unparse=%d huf=%d decoded=%d\n"
                  % (lv, raw, huf, len(takes)))
        for d in sorted(takes):
            t, t0, isn = takes[d]
            log.write("  d=%2d take=%3d tok0=%02x %s\n"
                      % (d, t, t0, "NEW" if isn else "rep"))
    log.close()
    print(open(WORK + "/lazy.log").read())

if __name__ == "__main__":
    main()
