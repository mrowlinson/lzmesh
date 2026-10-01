#!/usr/bin/env python3
"""p20-memo1 cut-spine + RAW-law probes (timing-free, port + oracle).
- text-256k block ds + cut positions x e00/e01/e05/e09 (port) + e09 (oracle).
- pure-rand R-block law n=64k..1M (cap test) both sides.
Appends to spine.tsv. Run: python3 spine.py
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
            assert pos + 1 == n, "trailing"
            return tags
        if t == 0x00:
            ds = struct.unpack("<I", buf[pos+1:pos+5])[0]
            tags.append(("R", ds)); pos += 5 + ds
        elif t == 0x01:
            ds, bo, fo = struct.unpack("<IHH", buf[pos+1:pos+9])
            assert ds and bo >= 9 and bo <= fo < ds
            tags.append(("C", ds)); pos += fo + 10
        else:
            raise AssertionError(f"badtag {t:02x}")

def enc(cli, data, sel="e09"):
    p = subprocess.run([cli, "enc", sel], input=data,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    assert p.returncode == 0, (cli, sel, len(data))
    return p.stdout

def main():
    text = open(CORPUS, "rb").read()
    rng = random.Random(12345)
    rand1m = bytes(rng.randrange(256) for _ in range(1048576))
    fh = open(os.path.join(HERE, "spine.tsv"), "w")
    fh.write("input\tcodec\tsel\tn\tout\ttags\tds\tcuts\tport_ident\n")
    def row(name, cli, codec, sel, data):
        o = enc(cli, data, sel)
        blks = walk(o)
        cuts = []
        c = 0
        for _, d in blks[:-1]:
            c += d
            cuts.append(str(c))
        ident = ""
        if codec == "oracle":
            ident = str(o == enc(CLI, data, sel))
        line = f"{name}\t{codec}\t{sel}\t{len(data)}\t{len(o)}\t{''.join(t for t,_ in blks)}\t{'.'.join(str(d) for _,d in blks)}\t{'.'.join(cuts)}\t{ident}\n"
        fh.write(line)
        print(line.strip(), flush=True)
    for sel in ["e00", "e01", "e05", "e09"]:
        row("text-256k", CLI, "port", sel, text)
    row("text-256k", OPROBE, "oracle", "e09", text)
    for n in [65536, 131072, 262144, 524288, 1048576]:
        row(f"rand-{n}", CLI, "port", "e09", rand1m[:n])
        row(f"rand-{n}", OPROBE, "oracle", "e09", rand1m[:n])
    fh.close()

if __name__ == "__main__":
    sys.exit(main())
