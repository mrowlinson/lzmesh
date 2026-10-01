#!/usr/bin/env python3
"""p20-memo1 e05 arms (L9-only vs shared split; timing-free).
- splice 64k-rand @0/98304/196608 x port/oracle e05.
- ramp 90/94/95/100 x port/oracle e05.
Writes e05arms.tsv. Compare vs e09 rows in census.tsv + ANSWER-p20ratio-1.
"""
import os, random, struct, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
CLI = os.path.join(HERE, "../../port/port_cli")
OPROBE = os.path.join(HERE, "oracle_probe")
CORPUS = os.path.join(HERE, "../../port/bench/corpus/text-256k.bin")

def walk(buf):
    tags = []
    pos = 0
    n = len(buf)
    while True:
        t = buf[pos]
        if t == 0xFF:
            assert pos + 1 == n
            return "".join(tags)
        if t == 0x00:
            ds = struct.unpack("<I", buf[pos+1:pos+5])[0]
            tags.append("R"); pos += 5 + ds
        elif t == 0x01:
            ds, bo, fo = struct.unpack("<IHH", buf[pos+1:pos+9])
            tags.append("C"); pos += fo + 10
        else:
            raise AssertionError("badtag")

def enc(cli, data, sel):
    p = subprocess.run([cli, "enc", sel], input=data,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    assert p.returncode == 0
    return p.stdout

def main():
    text = open(CORPUS, "rb").read()
    rng = random.Random(12345)
    randblk = bytes(rng.randrange(256) for _ in range(262144))
    fh = open(os.path.join(HERE, "e05arms.tsv"), "w")
    fh.write("input\tcodec\tsel\tout\ttags\tport_ident\n")
    def row(name, data, sel="e05"):
        po, oo = enc(CLI, data, sel), enc(OPROBE, data, sel)
        for codec, o in (("port", po), ("oracle", oo)):
            fh.write(f"{name}\t{codec}\t{sel}\t{len(o)}\t{walk(o)}\t{po==oo}\n")
        print(f"{name}: port={len(po)}/{walk(po)} oracle={len(oo)}/{walk(oo)} ident={po==oo}", flush=True)
    for off in [0, 98304, 196608]:
        row(f"splice-{off}", text[:off] + randblk[off:off+65536] + text[off+65536:])
    for pct in [90, 94, 95, 100]:
        row(f"ramp-{pct}", bytes(randblk[i] if (i*pct) % 100 < pct else text[i] for i in range(262144)))
    fh.close()

if __name__ == "__main__":
    sys.exit(main())
