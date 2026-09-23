#!/usr/bin/env python3
"""R16 struct: per-block geometry + COMP footers for all fail cells.
Out: r16work/struct.jsonl
"""
import json, os, subprocess

REPO = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
PORT = REPO + "/tmp/portrepo"
R15 = PORT + "/results/encbatt-r15"
WORK = REPO + "/tmp/encbatt/r16work"
ORACLE = PORT + "/oracle_probe"
PCLI = PORT + "/port_cli"
SHARDS = ["shard0", "shard8", "shard16", "shard24", "shard32", "shard40",
          "shard48", "shard56", "shard64", "shard71"]

def enc(probe, level, data):
    p = subprocess.run([probe, "enc", "e%02x" % level], input=data,
                       capture_output=True, timeout=60)
    return p.stdout if p.returncode == 0 else None

def blocks(buf):
    blks = []
    pos, n = 0, len(buf)
    while True:
        tag = buf[pos]
        if tag == 0xFF:
            return blks, (pos + 1 == n)
        if tag == 0x00:
            ds = int.from_bytes(buf[pos+1:pos+5], "little")
            blks.append({"tag": "RAW", "ds": ds})
            pos += 5 + ds
        elif tag == 0x01:
            ds = int.from_bytes(buf[pos+1:pos+5], "little")
            bo = int.from_bytes(buf[pos+5:pos+7], "little")
            fo = int.from_bytes(buf[pos+7:pos+9], "little")
            f = buf[pos+fo:pos+fo+10]
            modes = int.from_bytes(f[0:2], "little")
            tok = int.from_bytes(f[2:4], "little")
            lenc = int.from_bytes(f[4:6], "little")
            lit = int.from_bytes(f[6:8], "little")
            dist = int.from_bytes(f[8:10], "little")
            blks.append({"tag": "COMP", "ds": ds, "bo": bo, "fo": fo,
                         "modes": modes, "tok": tok, "len": lenc,
                         "lit": lit, "dist": dist})
            pos += fo + 10
        else:
            return blks, False

def main():
    out = open(WORK + "/struct.jsonl", "w")
    n = 0
    for sh in SHARDS:
        for line in open("%s/%s/findings.jsonl" % (R15, sh)):
            r = json.loads(line)
            inp, size, sel = r["input"], r["size"], r["selector"]
            level = int(sel, 16) - 0xE00
            data = open("%s/%s/vectors/%s-%s.bin" % (R15, sh, inp, sel),
                        "rb").read()
            ob = enc(ORACLE, level, data)
            pb = enc(PCLI, level, data)
            oblk, ook = blocks(ob)
            pblk, pok = blocks(pb)
            out.write(json.dumps({"input": inp, "size": size,
                                  "selector": sel, "o": oblk, "p": pblk,
                                  "o_ok": ook, "p_ok": pok}) + "\n")
            n += 1
    out.close()
    print("struct rows=%d" % n)

if __name__ == "__main__":
    main()
