#!/usr/bin/env python3
"""probe_q6d.py — (d) HUF x rep-chain interaction.

D-leg1 (encode): run-cores + novel trail R=1..20, e05. Cores: A30,
  A30B30, A30X2B12. Does lit-HUF ever switch on? RT-OK each.
D-leg2 (decode forges): T2-HUF e05 n75 (m0002) m1 2->0; litc +-1;
  C2b-R5 COMP (m0200) m1 0->2. Verdicts + outputs.
D-leg3 (HUF+match EXACT-gate): T2-HUF e05 n75 footer tc/lc/lic/dc +-1
  (8) + ib-low3 tolerance (1).
Resumable via res_q6d.txt.
"""
import sys
import o6
from o6 import shape1, huf_combo, rt, enc, dec, parse
from probe_q6b import gen

RES = "res_q6d.txt"


def done_keys():
    done = set()
    try:
        with open(RES) as f:
            for line in f:
                if line.startswith("ROW"):
                    p = line.split()
                    done.add((p[1], p[2]))
    except FileNotFoundError:
        pass
    return done


def main():
    done = done_keys()
    log = open(RES, "a")
    try:
        cores = {"A30": b"A" * 30, "A30B30": b"A" * 30 + b"B" * 30,
                 "A30X2B12": b"A" * 30 + b"X" * 2 + b"B" * 12}
        for cn, core in cores.items():
            for R in range(1, 21):
                k = ("Dleg1", "%s-R%d" % (cn, R))
                if k in done:
                    continue
                trail = bytes(0x40 + i for i in range(R))
                src = core + trail
                blob, p, ok, note = rt(src, "e05")
                assert ok, (k, note)
                b0 = p["blocks"][0]
                cls = "RAW" if b0["tag"] == 0 else (
                    "HUF" if huf_combo(p) else "COMP")
                log.write("ROW Dleg1 %s-%s n=%d %s len=%d %s huf=%s\n" % (
                    cn, "R%d" % R, len(src), cls, len(blob), shape1(p),
                    huf_combo(p)))
            log.flush()
            print("Dleg1", cn, "done", o6.stats(), flush=True)
        # D-leg2/3 bases (mint fresh, RT-verify)
        t2 = gen("T2", 75)
        blob, p, ok, note = rt(t2, "e05")
        assert ok, note
        log.write("BASE T2HUF len=%d %s huf=%s\n" % (len(blob), shape1(p),
                                                    huf_combo(p)))
        b0 = p["blocks"][0]
        fo = b0["fo"]
        modes = b0["modes"]
        log.write("BASE T2HUF fo=%d modes=%04x\n" % (fo, modes))
        c2b = bytes(i % 8 for i in range(60)) + bytes(i % 8 for i in range(5))
        blob2, p2, ok2, note2 = rt(c2b, "e05")
        assert ok2, note2
        log.write("BASE C2bR5 len=%d %s huf=%s\n" % (len(blob2), shape1(p2),
                                                    huf_combo(p2)))
        fo2 = p2["blocks"][0]["fo"]
        log.flush()

        def forge(tag, key, base_blob, off, val):
            k = (tag, key)
            if k in done:
                return
            m = bytearray(base_blob)
            m[off] = val
            out, partial = dec(bytes(m))
            if out is None:
                res = "REFUSE"
            elif partial:
                res = "PARTIAL-%d" % len(out)
            else:
                res = ("SAME" if out == t2 or out == c2b else
                       "DIFF-%d" % len(out))
            log.write("ROW %s %s off=%d val=%02x -> %s\n" % (
                tag, key, off, val, res))
            log.flush()

        # D-leg2: strip HUF (m1 2->0): modes 0x0002 -> 0x0000 (lo byte @fo)
        forge("Dleg2", "T2-m1strip", blob, fo, modes & 0xFF & ~0x07)
        # litc +-1 (@fo+6 u16LE lo byte; lic=41: 40/42)
        lic = b0["litc"]
        forge("Dleg2", "T2-litcm1", blob, fo + 6, (lic - 1) & 0xFF)
        forge("Dleg2", "T2-litcp1", blob, fo + 6, (lic + 1) & 0xFF)
        # add HUF to non-HUF (m1 0->2): C2bR5 modes 0x0200 -> 0x0202
        m2 = p2["blocks"][0]["modes"]
        forge("Dleg2", "C2b-m1add", blob2, fo2, (m2 & 0xFF) | 0x02)
        print("Dleg2 done", o6.stats(), flush=True)
        # D-leg3: tc/lc/lic/dc +-1 on T2HUF (fo+2..fo+9)
        tc, lc, dc = b0["tokc"], b0["lenc"], b0["distc"]
        for nm, off, v in (("tc", fo + 2, tc), ("lc", fo + 4, lc),
                           ("lic", fo + 6, lic), ("dc", fo + 8, dc)):
            forge("Dleg3", "T2-%sm1" % nm, blob, off, (v - 1) & 0xFF)
            forge("Dleg3", "T2-%sp1" % nm, blob, off, (v + 1) & 0xFF)
        # ib byte (last byte of region = @fo-1): low3 tolerance
        ib = blob[fo - 1]
        forge("Dleg3", "T2-iblow3", blob, fo - 1, ib | 0x07)
        print("Dleg3 done", o6.stats(), flush=True)
    finally:
        log.close()
    print("FINAL", o6.stats())


if __name__ == "__main__":
    sys.exit(main())
