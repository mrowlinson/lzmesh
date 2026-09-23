#!/usr/bin/env python3
"""R20 OVERSYNTH: sparse spike sweep + gate calibration (ARCH-OVER leg).
zeros + k spikes (val/pos sweep), n=25..33, L1/L5/L9: o tag vs p tag +
rung (r20want) + p footer. Finds oracle-RAW vs oracle-COMP separator
among port-rep-COMP cells. Out: r20work/oversynth.log"""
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


def rung(path, level):
    p = subprocess.run([EB + "/r20want", path, str(level)],
                       capture_output=True, timeout=120, text=True)
    o = p.stdout.replace("\n", " ")
    out = []
    for r in ("u19", "u21", "u23", "u27", "u29", "u30", "u32", "u33",
              "u12", "u15", "u18", "u35"):
        v = o.split(r + "=")[1].split()[0] if r + "=" in o else "?"
        if v == "1":
            out.append(r)
    return "+".join(out) if out else "-"


def parse1(buf):
    if buf is None:
        return ("ENC-FAIL",)
    t = buf[0]
    if t == 0x00:
        return ("RAW", len(buf))
    if t != 0x01:
        return ("OTHER",)
    ds = int.from_bytes(buf[1:5], "little")
    bo = int.from_bytes(buf[5:7], "little")
    fo = int.from_bytes(buf[7:9], "little")
    f = buf[fo:fo + 10]
    modes = int.from_bytes(f[0:2], "little")
    tok = int.from_bytes(f[2:4], "little")
    lenc = int.from_bytes(f[4:6], "little")
    lit = int.from_bytes(f[6:8], "little")
    dist = int.from_bytes(f[8:10], "little")
    return ("COMP", ds, bo, fo, modes, tok, lenc, lit, dist, len(buf))


def synth(n, spikes):
    d = bytearray(n)
    for pos, val in spikes:
        d[pos % n] = val
    return bytes(d)


def main():
    import os
    os.makedirs(WORK, exist_ok=True)
    log = open(WORK + "/oversynth.log", "w")

    def w(s):
        log.write(s + "\n")
        print(s, flush=True)

    tf = WORK + "/over.bin"
    possets = {
        1: [[0], [1], [7], [13]],
        2: [[0, 1], [0, 7], [7, 13], [0, 24]],
        3: [[0, 1, 2], [0, 7, 13], [5, 13, 21]],
    }
    for lv in (1, 5, 9):
        for n in (25, 27, 29, 31, 33):
            for k, sets in possets.items():
                for ps in sets:
                    for val in (1, 0x5A, 0xFF):
                        sp = [(p, val) for p in ps]
                        d = synth(n, sp)
                        open(tf, "wb").write(d)
                        r = rung(tf, lv)
                        ob = enc(ORACLE, lv, d)
                        pb = enc(PCLI, lv, d)
                        po, pp = parse1(ob), parse1(pb)
                        cls = "OVER" if (po[0] == "RAW" and pp[0] == "COMP") \
                            else ("CONTRAST" if (po[0] == "COMP" and pp[0] == "COMP")
                                  else ("oC-pR" if (po[0] == "COMP" and pp[0] == "RAW")
                                        else "agreeRAW"))
                        w("L%d n=%d k=%d pos=%s v=%02x rung=%s o=%s p=%s %s"
                          % (lv, n, k, ps, val, r, po, pp, cls))
    log.close()


if __name__ == "__main__":
    main()
