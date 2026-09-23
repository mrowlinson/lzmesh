#!/usr/bin/env python3
"""R20 ANCHOR: L1 VIS-step boundary probes (ARCH-ANCHOR leg).
FamA: period-p n-sweep across 257 (take/lens continuity, hb steps).
FamB: rep0-3B-head straddle P=250..265 on cert-clean bg (step1-zone
  take vs P>=258 MISS prediction from u35_no_rep_take + Q28 chain).
FamC: stride takes at large n (tokc/block census o vs p).
Out: r20work/anchor.log"""
import subprocess

ROOT = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
PORT = ROOT + "/tmp/portrepo"
WORK = ROOT + "/tmp/encbatt/r20work"
EB = ROOT + "/tmp/encbatt"
ORACLE = PORT + "/oracle_probe"
PCLI = PORT + "/port_cli"


def enc(probe, level, data):
    p = subprocess.run([probe, "enc", "e%02x" % level], input=data,
                       capture_output=True, timeout=120)
    return p.stdout if p.returncode == 0 else None


def first_take(buf):
    if buf is None or buf[0] != 0x01:
        return ("RAW",)
    bo = int.from_bytes(buf[5:7], "little")
    fo = int.from_bytes(buf[7:9], "little")
    f = buf[fo:fo + 10]
    modes = int.from_bytes(f[0:2], "little")
    tokc = int.from_bytes(f[2:4], "little")
    lenc = int.from_bytes(f[4:6], "little")
    litc = int.from_bytes(f[6:8], "little")
    distc = int.from_bytes(f[8:10], "little")
    m = [(modes >> s) & 7 for s in (0, 3, 6, 9)]
    if any(mm == 2 for mm in m):
        return ("HUF", tokc, lenc, litc, distc)
    cnt = [litc, tokc, lenc, distc]
    nb = [1 if (c and mm == 1) else (0 if c == 0 else c)
          for c, mm in zip(cnt, m)]
    pay = buf[9:bo]
    if sum(nb) != len(pay) or nb[1] == 0:
        return ("UNPARSE", tokc, lenc, litc, distc)
    t0 = pay[nb[0]]
    v1 = (t0 >> 6) & 3
    if v1 == 3:
        if nb[0] + nb[1] >= len(pay):
            return ("UNPARSE",)
        return (pay[nb[0] + nb[1]] + 4, t0, tokc, lenc, litc, distc)
    return (v1 + 1, t0, tokc, lenc, litc, distc)


def frame(buf):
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


def period_data(p, n):
    base = bytes((i * 37 + 11) % 251 + 1 for i in range(p))
    return bytes((base * (n // p + 1))[:n])


def hb(n):
    return min(18, (n + 1).bit_length() - 1 + 5)


def no_triple(s, n):
    if n < 3:
        return True
    seen = set()
    for i in range(n - 2):
        t = bytes(s[i:i + 3])
        if t in seen:
            return False
        seen.add(t)
    return True


def rep_heads(s, n):
    return [p for p in range(1, n - 1) if s[p - 1] == s[p] == s[p + 1]]


def main():
    import os
    import random
    os.makedirs(WORK, exist_ok=True)
    log = open(WORK + "/anchor.log", "w")

    def w(s):
        log.write(s + "\n")
        print(s, flush=True)

    # FamA: p=8 n sweep + p=4/16 spots
    w("== FamA p8 n-sweep L1 ==")
    for n in list(range(240, 282, 2)) + [300, 400, 512, 600]:
        d = period_data(8, n)
        ot = first_take(enc(ORACLE, 1, d))
        pt = first_take(enc(PCLI, 1, d))
        w("n=%d hb=%d o=%s p=%s %s" % (
            n, hb(n), ot, pt, "AGREE" if ot == pt else "SPLIT"))
    for p in (4, 16):
        for n in (256, 257, 258, 259):
            d = period_data(p, n)
            ot = first_take(enc(ORACLE, 1, d))
            pt = first_take(enc(PCLI, 1, d))
            w("p=%d n=%d hb=%d o=%s p=%s %s" % (
                p, n, hb(n), ot, pt, "AGREE" if ot == pt else "SPLIT"))
    # FamC: stride census
    w("== FamC stride L1 p8 ==")
    for n in (256, 257, 258, 259, 512, 600):
        d = period_data(8, n)
        ob = enc(ORACLE, 1, d)
        pb = enc(PCLI, 1, d)
        w("n=%d o_fr=%s o_ft=%s p_fr=%s p_ft=%s" % (
            n, frame(ob), first_take(ob), frame(pb), first_take(pb)))
    # FamB: rep0-head straddle on cert-clean bg
    w("== FamB rep0 straddle L1 n=270 ==")
    rng = random.Random(20260918)
    while True:
        bg = bytearray(rng.randint(1, 255) for _ in range(270))
        if no_triple(bg, 270) and not rep_heads(bg, 270):
            break
    w("bg clean triple=%d heads=%s" % (no_triple(bg, 270), rep_heads(bg, 270)))
    for P in list(range(250, 266)) + ["NONE"]:
        if P == "NONE":
            d = bytes(bg)
        else:
            d = bytearray(bg)
            v = 0x5A
            d[P - 1] = v
            d[P] = v
            d[P + 1] = v
            # keep neighbors off-value (exact-3 run)
            if d[P - 2] == v:
                d[P - 2] = v ^ 0xFF
            if d[P + 2] == v:
                d[P + 2] = v ^ 0x01
            assert no_triple(d, 270), P
            assert rep_heads(d, 270) == [P], (P, rep_heads(d, 270))
            d = bytes(d)
        ob = enc(ORACLE, 1, d)
        pb = enc(PCLI, 1, d)
        tf = WORK + "/anchorB.bin"
        open(tf, "wb").write(d)
        wp = subprocess.run([EB + "/r20want", tf, "1"],
                            capture_output=True, timeout=120,
                            text=True).stdout.replace("\n", " ")
        w("P=%s o_fr=%s o_ft=%s p_fr=%s p_ft=%s want=[%s]" % (
            P, frame(ob), first_take(ob), frame(pb), first_take(pb), wp))
    log.close()


if __name__ == "__main__":
    main()
