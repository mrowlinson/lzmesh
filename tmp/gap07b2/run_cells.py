#!/usr/bin/env python3
"""run_cells — gap07b2 cell runner (part 1: gen + encode/dump loop). Own code."""
import hashlib
import math
import os
import subprocess
import sys

G = os.path.dirname(os.path.abspath(__file__))
CELLS = G + "/cells"
ENC = G + "/enc"
DUMPS = G + "/dumps"
LOGS = G + "/logs"
for d in (CELLS, ENC, DUMPS, LOGS):
    os.makedirs(d, exist_ok=True)


def xs(seed, n, alpha):
    x = seed & 0xFFFFFFFF or 1
    o = bytearray()
    for _ in range(n):
        x ^= (x << 13) & 0xFFFFFFFF
        x &= 0xFFFFFFFF
        x ^= x >> 17
        x ^= (x << 5) & 0xFFFFFFFF
        x &= 0xFFFFFFFF
        o.append(x % alpha)
    return bytes(o)


SENTS = [
    "The quick brown fox jumps over the lazy dog near the river bank at dawn.",
    "Packers box five dozen liquor jugs while the grey skies gather overhead.",
    "A lazy parser walks the block budget twice before cutting any boundary.",
    "Huffman lanes interleave eight streams across one shared bit region.",
    "Recent distances persist while lane cursors reset at every new block.",
    "The terminator token pads two bytes past cover and the decoder clamps.",
    "Seven packed lane lengths hide their own width in the final index byte.",
    "Canonical codes reverse their bits to meet the LSB-first reader halfway.",
    "Group bitmaps transmit silence in eights and speech in whole symbols.",
    "Length escapes climb a short ladder then leap to a full thirty-two bits.",
    "Distance suffixes follow symbols in a separate pass across the lanes.",
    "First-byte rule fires once per stream and never again per block.",
    "Budgets double per block until the cap holds steady near sixty-two K.",
    "Selectors change the parse effort but never the grammar of the stream.",
    "Deterministic bytes fall the same way every run on every single leg.",
    "Raw fallback catches whatever compression cannot shrink by one byte.",
    "Window spans the whole output buffer with no falloff at sixteen meg.",
    "Scratch holds tables and substreams inside sixty-four K exactly.",
    " Kraft sums guard malformed tables where no checksum ever reaches.",
    "Silent corruption returns full length with wrong content and no signal.",
    "Truncation returns zero while undersize capacity returns a quiet prefix.",
    "Foreign payloads decode to zero across every tested codec pairing.",
    "Block walks sum decoded sizes exactly to the final end marker byte.",
    "Prefix causality freezes leading blocks while tails may freely change.",
    "Levels zero one five nine parse harder for steadily smaller outputs.",
    "Lazy choices break ties by rules no principle could ever re-derive.",
    "Hash tables size by input length in steps the encoder cannot hide.",
    "Backward extension steals up to seven literals before the match start.",
    "Long matches past thirty-nine bytes always win without further trials.",
    "Rep slot zero gets probed at plus one and again at plus two.",
    "Cost formulas weigh distance bits against length gains four to one.",
    "Short matches need nine bytes of look-ahead before the finder trusts.",
    "Minimum useful length belongs to the parser not to the format grammar.",
    "Two-byte matches are legal and terminate blocks every single time.",
    "Overlapping copies replicate one byte into runs of any length wished.",
    "Meta alphabets of eleven values describe tables in compact two levels.",
    "Batch refills keep fifty-seven usable bits ready across eight lanes.",
    "Suffix bits wait until all four symbol streams have fully decoded.",
    "Footer counts constrain tokens lengths literals distances in shuffled order.",
    "Reserved flag bits stay zero in all observed Apple encoder output.",
]


def text(n, seed, noiseq=5):
    body = (" ".join(SENTS) + " ").encode()
    rep = (body * ((n // len(body)) + 1))[:n]
    if noiseq <= 0:
        return rep
    b = bytearray(rep)
    r = xs(seed, n, 100)
    nz = xs(seed ^ 0x9E37, n, 256)
    for i in range(n):
        if r[i] < noiseq:
            b[i] = nz[i]
    return bytes(b)


def sha16(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        while True:
            c = f.read(1 << 20)
            if not c:
                break
            h.update(c)
    return h.hexdigest()[:16]


def run(cmd):
    p = subprocess.run(cmd, cwd=G, capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def wbin(name, data):
    with open(CELLS + "/" + name, "wb") as f:
        f.write(data)
    return CELLS + "/" + name


def gen_inputs():
    F = {}
    F["v01"] = wbin("v01.bin", b"")
    F["v02"] = wbin("v02.bin", b"A")
    F["v03"] = wbin("v03.bin", b"AB")
    for n in (16, 21, 22, 23, 100, 1000):
        F["run%d" % n] = wbin("run%d.bin" % n, b"A" * n)
    F["v08"] = wbin("v08.bin", b"A" * 16777216)
    F["v14"] = wbin("v14.bin", b"AB" * 500)
    F["v15"] = wbin("v15.bin", b"ABC" * 334)
    F["v16"] = wbin("v16.bin", bytes(range(16)) * 64)
    F["v17"] = wbin("v17.bin", xs(1, 4096, 2))
    F["v18"] = wbin("v18.bin", xs(2, 4096, 256))
    sk = bytearray(xs(3, 4096, 256))
    for i in range(4096):
        if sk[i] < 180:
            sk[i] = sk[i] % 8
    F["v18b"] = wbin("v18b.bin", bytes(sk))
    F["v19"] = wbin("v19.bin", b"\x00" * 65536)
    para = (b"The quick brown fox jumps over the lazy dog while packers box "
            b"five dozen liquor jugs near the river bank at dawn. ")
    F["v20"] = wbin("v20.bin", (para * 60)[:16384])
    F["v21"] = wbin("v21.bin", xs(9, 4096, 256))
    F["v22"] = wbin("v22.bin", text(200000, 11))
    F["v23"] = wbin("v23.bin", text(1000000, 12))
    p = text(100000, 13)
    F["v24p"] = wbin("v24p.bin", p)
    F["v24px"] = wbin("v24px.bin", p + text(10000, 14))
    F["v10"] = wbin("v10.bin", text(4096, 7))
    base = text(2048, 15)
    F["v30a"] = wbin("v30a.bin", base)
    F["v30b8"] = wbin("v30b8.bin", base + base[0:8])
    F["v30b9"] = wbin("v30b9.bin", base + base[0:9])
    P64 = xs(16, 64, 256)
    F["v31"] = wbin("v31.bin", P64 + b"\x00" * (16777216 - 128) + P64)
    F["h01"] = wbin("h01.bin", text(8192, 21))
    F["h02"] = wbin("h02.bin", text(16384, 22))
    F["h03"] = wbin("h03.bin", text(32768, 23))
    F["h04"] = wbin("h04.bin", text(65536, 24))
    for i, t in enumerate((9503, 22028, 48503, 53000)):
        F["h%02d" % (5 + i)] = wbin("h%02d.bin" % (5 + i), xs(31 + i, t, 16))
    for i, t in enumerate((16384, 32768, 49152, 65536)):
        F["h%02d" % (9 + i)] = wbin(
            "h%02d.bin" % (9 + i), text(t + 333, 41 + i, noiseq=15))
    F["h13"] = wbin("h13.bin", b"RUN!comp" * 3000)
    F["h14"] = wbin("h14.bin", b"RUN!comp" * 1500 + xs(51, 12000, 4))
    F["h15"] = wbin("h15.bin", text(20000, 52) + b"Z" * 64 * 100)
    F["h16"] = wbin("h16.bin", bytes(range(64)) * 625)
    F["h17"] = wbin("h17.bin", xs(61, 262144, 32))
    F["h18"] = wbin("h18.bin", xs(62, 524288, 32))
    F["h19"] = wbin("h19.bin", text(524288, 63, noiseq=8))
    F["h20"] = wbin("h20.bin", text(1048576, 64, noiseq=8))
    F["h21"] = wbin("h21.bin", text(1048576, 71, noiseq=8))
    F["h22"] = wbin("h22.bin", text(65536, 72))
    F["h23"] = wbin("h23.bin", xs(73, 106, 16))
    F["h24"] = wbin("h24.bin", xs(74, 186, 16))
    F["d1"] = wbin("d1.bin", text(16384, 81))
    return F


PLAN = [
    ("v01", "e05"), ("v02", "e05"), ("v03", "e05"),
    ("run16", "e05"), ("run21", "e05"), ("run22", "e05"), ("run23", "e05"),
    ("run100", "e05"), ("run1000", "e05"), ("v08", "e05"),
    ("v14", "e05"), ("v15", "e05"), ("v16", "e05"),
    ("v17", "e05"), ("v18", "e05"), ("v18b", "e05"), ("v19", "e05"),
    ("v20", "e05"), ("v21", "e05"), ("v22", "e05"), ("v23", "e05"),
    ("v24p", "e05"), ("v24px", "e05"),
    ("v30a", "e05"), ("v30b8", "e05"), ("v30b9", "e05"), ("v31", "e05"),
] + [("h%02d" % i, "e05") for i in range(1, 17)] + [
    ("h17", "e00"), ("h18", "e00"), ("h19", "e01"), ("h20", "e01"),
    ("h21", "e01"), ("h22", "e01"), ("h23", "e00"), ("h24", "e00"),
    ("v10-e00", None), ("v10-e01", None), ("v10-e05", None),
    ("v10-e09", None),
]


def parse_kv(line):
    d = {}
    for tok in line.split()[1:]:
        if "=" in tok:
            k, v = tok.split("=", 1)
            d[k] = v
    return d


def enc_cell(cid, infile, sel, tag=""):
    efile = ENC + "/%s%s.lz" % (cid, tag)
    rc, out = run(["./g7enc", "enc", sel, infile, efile])
    with open(LOGS + "/%s%s.enc.log" % (cid, tag), "w") as f:
        f.write("$ ./g7enc enc %s %s %s\n" % (sel, infile, efile) + out)
    enc, dec = {}, {}
    hd = ""
    for ln in out.splitlines():
        if ln.startswith("ENC "):
            enc = parse_kv(ln)
        elif ln.startswith("DEC "):
            dec = parse_kv(ln)
        elif ln.startswith("HD "):
            hd = ln[3:3 + 95]
    return {"e": enc.get("e", "?"), "in": enc.get("in", "?"),
            "mok": dec.get("mok", "?"), "same_mok": dec.get("same_mok", "?"),
            "hd": hd, "file": efile if enc.get("e", "0") != "0" else None,
            "log": out}


def dump_cell(cid, efile, infile, tag="", extra=None):
    tfile = DUMPS + "/%s%s.tok" % (cid, tag)
    cmd = ["python3", "tokdump.py", efile, infile, "--quiet",
           "--tokout", tfile] + (extra or [])
    rc, out = run(cmd)
    with open(LOGS + "/%s%s.dump.log" % (cid, tag), "w") as f:
        f.write("$ " + " ".join(cmd) + "\n" + out)
    sumd, blks, huffs, lasts, fails = {}, [], [], [], []
    rej = None
    for ln in out.splitlines():
        if ln.startswith("SUM "):
            sumd = parse_kv(ln)
        elif ln.startswith("BLK "):
            blks.append(parse_kv(ln))
        elif ln.startswith("HUFF "):
            huffs.append(parse_kv(ln))
        elif ln.startswith("LAST "):
            lasts.append(parse_kv(ln))
        elif ln.startswith("FAIL "):
            fails.append(ln)
        elif ln.startswith("REJECT"):
            rej = ln
    return {"sum": sumd, "blks": blks, "huffs": huffs, "lasts": lasts,
            "fails": fails, "rej": rej, "tok": tfile, "log": out}


def main():
    F = gen_inputs()
    R = {}
    for cid, sel in PLAN:
        if cid.startswith("v10-"):
            s = cid.split("-")[1]
            e = enc_cell(cid, F["v10"], s)
        else:
            e = enc_cell(cid, F[cid], sel)
        d = None
        if e["file"]:
            key = "v10" if cid.startswith("v10-") else cid
            d = dump_cell(cid, e["file"], F[key])
        R[cid] = {"enc": e, "dump": d}
        s = d["sum"] if d else {}
        print("%s e=%s moka=%s mokr=%s nb=%s huff=%s toks=%s fails=%d" %
              (cid, e["e"], e["mok"], s.get("mok-r", "?"),
               s.get("nblocks", "?"), s.get("huff", "?"),
               s.get("toks", "?"), len(d["fails"]) if d else -1),
              flush=True)
    # specials
    S = {}
    rc, o = run(["./g7enc", "scratch"])
    S["scratch"] = o.strip()
    with open(LOGS + "/scratch.log", "w") as f:
        f.write(o)
    for s in ("e02", "e04", "e06", "e0f"):
        e = enc_cell("v10zero-" + s, F["v10"], s)
        S["zero-" + s] = e["e"]
    # v24 block0 compare
    b0a = open(ENC + "/v24p.lz", "rb").read()
    b0b = open(ENC + "/v24px.lz", "rb").read()
    S["v24b0"] = (b0a[:64].hex(" "), b0b[:64].hex(" "))
    # v32 + v41 variants (v41 on v22 if multi else v23)
    v22nb = int(R["v22"]["dump"]["sum"].get("nblocks", "0"))
    v41f = "v22" if v22nb > 1 else "v23"
    d_nofb = dump_cell("v32", ENC + "/v10-e05.lz", F["v10"], tag="-nofb",
                       extra=["--no-firstbyte"])
    d_reset = dump_cell(v41f, ENC + "/%s.lz" % v41f, F[v41f], tag="-reset",
                        extra=["--reset-recents"])
    S["v32nofb"] = d_nofb["rej"] or d_nofb["sum"]
    S["v41file"] = v41f
    S["v41reset"] = d_reset["rej"] or d_reset["sum"]
    # v30 growth
    S["v30"] = tuple(int(R[c]["enc"]["e"]) for c in ("v30a", "v30b8", "v30b9"))
    # D1 determinism, D2 explicit scratch
    run(["./g7enc", "enc", "e05", F["d1"], ENC + "/d1a.lz"])
    run(["./g7enc", "enc", "e05", F["d1"], ENC + "/d1b.lz"])
    rc, o2 = run(["./g7enc", "enc", "e05", F["d1"], ENC + "/d1e.lz", "e05",
                  "1"])
    a = open(ENC + "/d1a.lz", "rb").read()
    b = open(ENC + "/d1b.lz", "rb").read()
    e_ = open(ENC + "/d1e.lz", "rb").read()
    S["D1"] = (len(a), a == b)
    S["D2"] = (len(e_), a == e_)
    # aggregates over tok rows
    nrows = nlen2 = nbad = 0
    ndist = nbaddist = 0
    dmax = 0
    for cid, sel in PLAN:
        t = DUMPS + "/%s.tok" % cid
        if not os.path.exists(t):
            continue
        for ln in open(t):
            p = ln.split()
            if len(p) != 9:
                continue
            nrows += 1
            mlen = int(p[7])
            d = int(p[8])
            if mlen < 2:
                nbad += 1
            if mlen == 2:
                nlen2 += 1
            if d > 0:
                ndist += 1
                dmax = max(dmax, d)
                v = d + 7
                sb = v.bit_length() - 1 - 3
                low3 = v & 7
                suf = (v >> 3) ^ (1 << sb) if sb >= 0 else 0
                if (8 << sb) + low3 + 8 * suf - 7 != d or sb < 0:
                    nbaddist += 1
            else:
                nbaddist += 1
    S["agg_tok"] = (nrows, nbad, nlen2, ndist, nbaddist, dmax)
    lasts = []
    metanax = 0
    nhuff = 0
    nfail = 0
    ib_bad = 0
    for cid, sel in PLAN:
        d = R[cid]["dump"]
        if not d:
            continue
        lasts += d["lasts"]
        nfail += len(d["fails"])
        for h in d["huffs"]:
            nhuff += 1
            metanax = max(metanax, int(h["meta_max"]))
        for bb in d["blks"]:
            if bb.get("ib", "-") != "-":
                ib = int(bb["ib"])
                if not (1 <= ib <= 23):
                    ib_bad += 1
    term = sum(1 for L in lasts
               if L["new"] == "0" and L["rep"] == "0" and L["mlen"] == "2")
    S["agg_last"] = (len(lasts), term)
    S["agg_huff"] = (nhuff, metanax, nfail, ib_bad)
    # mokr/moka census
    mokfail = [c for c, s in PLAN
               if R[c]["dump"] and R[c]["dump"]["sum"].get("mok-r") != "1"]
    mokafail = [c for c, s in PLAN if R[c]["enc"]["mok"] != "1"]
    S["mokfail"] = (mokfail, mokafail)
    import json
    with open(G + "/RESULTS.json", "w") as f:
        json.dump({"cells": {c: {"e": R[c]["enc"]["e"],
                                 "hd": R[c]["enc"]["hd"],
                                 "moka": R[c]["enc"]["mok"],
                                 "sum": R[c]["dump"]["sum"] if R[c]["dump"]
                                 else None,
                                 "fails": R[c]["dump"]["fails"] if R[c]["dump"]
                                 else None,
                                 "rej": R[c]["dump"]["rej"] if R[c]["dump"]
                                 else None,
                                 "blks": R[c]["dump"]["blks"] if R[c]["dump"]
                                 else None,
                                 "huffs": R[c]["dump"]["huffs"] if R[c]["dump"]
                                 else None,
                                 "lasts": R[c]["dump"]["lasts"] if R[c]["dump"]
                                 else None} for c, s in PLAN},
                   "specials": {k: str(v) for k, v in S.items()}}, f,
                  indent=1)
    # RUNLOG.md
    with open(G + "/RUNLOG.md", "w") as f:
        f.write("# GAP-07-B2 RUNLOG — transcripts + meas\n\n")
        f.write("scratch: %s\n\n" % S["scratch"])
        for c, s in PLAN:
            r = R[c]
            key = "v10" if c.startswith("v10-") else c
            f.write("## %s sel=%s in=%s sha=%s e=%s esha=%s\n" %
                    (c, s, F[key].split("/")[-1], sha16(F[key]), r["enc"]["e"],
                     sha16(r["enc"]["file"]) if r["enc"]["file"] else "-"))
            f.write("HD %s\nDEC mok=%s same=%s\n" %
                    (r["enc"]["hd"], r["enc"]["mok"], r["enc"]["same_mok"]))
            if r["dump"]:
                dd = r["dump"]
                f.write("SUM %s\n" % dd["sum"])
                for bb in dd["blks"]:
                    f.write("BLK %s\n" % bb)
                for hh in dd["huffs"]:
                    f.write("HUFF %s\n" % hh)
                for L in dd["lasts"]:
                    f.write("LAST %s\n" % L)
                for fl in dd["fails"]:
                    f.write("%s\n" % fl)
                if dd["rej"]:
                    f.write("%s\n" % dd["rej"])
            f.write("\n")
        f.write("## specials\n")
        for k, v in S.items():
            f.write("- %s: %s\n" % (k, v))
    print("SPECIALS:")
    for k, v in S.items():
        print("  %s: %s" % (k, v))


if __name__ == "__main__":
    main()

