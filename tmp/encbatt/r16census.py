#!/usr/bin/env python3
"""R16 census: re-encode all R15 fail vectors (oracle+port), parse framing.
Out: r16work/census.jsonl (one row per fail cell).
Read-allow: R15 findings+vectors (failset baseline), enc.c knowledge only.
"""
import json, os, subprocess, sys

REPO = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
PORT = REPO + "/tmp/portrepo"
R15 = PORT + "/results/encbatt-r15"
WORK = REPO + "/tmp/encbatt/r16work"
ORACLE = PORT + "/oracle_probe"
PCLI = PORT + "/port_cli"

SHARDS = ["shard0", "shard8", "shard16", "shard24", "shard32", "shard40",
          "shard48", "shard56", "shard64", "shard71"]

def enc(probe, level, data):
    sel = "e%02x" % level
    p = subprocess.run([probe, "enc", sel], input=data,
                       capture_output=True, timeout=60)
    if p.returncode != 0:
        return None
    return p.stdout

def parse_frame(buf):
    """Parse LZMESH stream into blocks. Returns (blocks, ok).
    blocks: list of (tag, ds, bo, fo, blen). RAW: bo=fo=-1."""
    blocks = []
    pos = 0
    n = len(buf)
    try:
        while True:
            if pos >= n:
                return blocks, False
            tag = buf[pos]
            if tag == 0xFF:
                pos += 1
                return blocks, (pos == n)
            elif tag == 0x00:
                if pos + 5 > n:
                    return blocks, False
                ds = int.from_bytes(buf[pos+1:pos+5], "little")
                blen = 5 + ds
                blocks.append(("RAW", ds, -1, -1, blen))
                pos += blen
            elif tag == 0x01:
                if pos + 9 > n:
                    return blocks, False
                ds = int.from_bytes(buf[pos+1:pos+5], "little")
                bo = int.from_bytes(buf[pos+5:pos+7], "little")
                fo = int.from_bytes(buf[pos+7:pos+9], "little")
                blen = fo + 10
                blocks.append(("COMP", ds, bo, fo, blen))
                pos += blen
            else:
                return blocks, False
    except Exception:
        return blocks, False

def shaper_of(name):
    # s<seed>-n<size>-<shaper>
    parts = name.split("-")
    return parts[2] if len(parts) > 2 else "?"

def main():
    os.makedirs(WORK, exist_ok=True)
    out = open(WORK + "/census.jsonl", "w")
    nrow = nok = 0
    for sh in SHARDS:
        fpath = "%s/%s/findings.jsonl" % (R15, sh)
        for line in open(fpath):
            r = json.loads(line)
            inp, size, sel = r["input"], r["size"], r["selector"]
            level = int(sel, 16) - 0xE00
            esel = "0x%s" % sel[2:] if sel.startswith("0x") else sel
            vname = "%s/%s/vectors/%s-%s.bin" % (R15, sh, inp, sel)
            if not os.path.exists(vname):
                # try alternate selector spelling
                vname = "%s/%s/vectors/%s-0x%s.bin" % (R15, sh, inp, sel)
            data = open(vname, "rb").read()
            assert len(data) == size, (vname, len(data), size)
            ob = enc(ORACLE, level, data)
            pb = enc(PCLI, level, data)
            assert ob is not None and pb is not None, (inp, sel)
            assert len(ob) == r["o_len"], (inp, sel, len(ob), r["o_len"])
            assert len(pb) == r["p_len"], (inp, sel, len(pb), r["p_len"])
            oblk, ook = parse_frame(ob)
            pblk, pok = parse_frame(pb)
            row = {"input": inp, "size": size, "selector": sel,
                   "shaper": shaper_of(inp), "shard": sh,
                   "o_len": len(ob), "p_len": len(pb),
                   "o_blocks": [list(b) for b in oblk], "o_ok": ook,
                   "p_blocks": [list(b) for b in pblk], "p_ok": pok,
                   "o_nblk": len(oblk), "p_nblk": len(pblk),
                   "o_allraw": all(b[0] == "RAW" for b in oblk),
                   "p_allraw": all(b[0] == "RAW" for b in pblk)}
            out.write(json.dumps(row) + "\n")
            nrow += 1
            nok += (ook and pok)
    out.close()
    print("rows=%d parse_ok_both=%d" % (nrow, nok))

if __name__ == "__main__":
    main()
