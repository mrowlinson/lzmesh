#!/usr/bin/env python3
"""R20 U35SWEEP: alphabet-family fire/agree map (ARCH-U35 leg).
k=256/16 random inputs: cert (py) + r20want (u35/emit) + enc both +
agree/byte-diff. Hunts emit bugs + cert-pass-but-RAW (keep/layout).
Out: r20work/u35sweep.log"""
import random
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


def want_emit(path, level):
    p = subprocess.run([EB + "/r20want", path, str(level)],
                       capture_output=True, timeout=180, text=True)
    o = p.stdout.replace("\n", " ")
    u35 = o.split("u35=")[1].split()[0] if "u35=" in o else "?"
    em = o.split("u35_emit=")[1].split()[0] if "u35_emit=" in o else "?"
    wc = o.split("want_comp=")[1].split()[0] if "want_comp=" in o else "?"
    return u35, em, wc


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


def no_rep_take(s, n):
    if n < 3:
        return True
    for p in range(1, n - 1):
        if s[p - 1] == s[p] == s[p + 1] and p <= 257:
            return False
    return True


def taglen(buf):
    if buf is None:
        return ("ENC-FAIL",)
    if buf[0] == 0x00:
        return ("RAW", len(buf))
    if buf[0] == 0x01:
        return ("COMP", len(buf))
    return ("OTHER", len(buf))


def main():
    import os
    os.makedirs(WORK, exist_ok=True)
    log = open(WORK + "/u35sweep.log", "w")

    def w(s):
        log.write(s + "\n")
        print(s, flush=True)

    tf = WORK + "/sweep.bin"
    for k in (256, 16):
        for n in (60, 100, 130, 256, 512, 1024):
            for seed in range(6):
                rng = random.Random(1000000 + k * 10000 + n * 10 + seed)
                d = bytes(rng.randint(1, k if k <= 255 else 255)
                          for _ in range(n))
                tr = no_triple(d, n)
                rt = no_rep_take(d, n)
                open(tf, "wb").write(d)
                u35, em, wc = want_emit(tf, 1)
                ob = enc(ORACLE, 1, d)
                pb = enc(PCLI, 1, d)
                ot, pt = taglen(ob), taglen(pb)
                if ob is not None and pb is not None and ob == pb:
                    res = "AGREE"
                elif ot[0] == "COMP" and pt[0] == "COMP":
                    nd = sum(1 for a, b in zip(ob, pb) if a != b)
                    res = "BYTEDIFF-%d" % nd
                else:
                    res = "SPLIT"
                w("k=%d n=%d s=%d tri=%d rep=%d u35=%s emit=%s wc=%s "
                  "o=%s p=%s %s" % (k, n, seed, tr, rt, u35, em, wc,
                                    ot, pt, res))
    log.close()


if __name__ == "__main__":
    main()
