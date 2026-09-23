#!/usr/bin/env python3
# compraw11 driver — black-box Apple encoder only, own build.
# sea: random.Random(400).getrandbits(8) fresh per cell, TOTAL bytes, island 0x41 [P:P+S).
# parse per 02 PartA S2 container + S2.5 footer. No decode calls.
import random, struct, subprocess, os, hashlib, csv, sys

BASE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw11"
ENC = os.path.join(BASE, "enc")
WORK = os.path.join(BASE, "work")
os.makedirs(WORK, exist_ok=True)

def sea_bytes(total, seed=400):
    r = random.Random(seed)
    return bytes(r.getrandbits(8) for _ in range(total))

def make_input(total, P, S, seed=400):
    b = bytearray(sea_bytes(total, seed))
    for i in range(P, min(P+S, total)):
        b[i] = 0x41
    return bytes(b)

def enc_file(inp, outp, algo="e05"):
    p = subprocess.run([ENC, inp, outp, algo], capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(f"enc fail {p.stderr}")
    n = int(p.stdout.strip())
    with open(outp, "rb") as f:
        d = f.read()
    assert len(d) == n, f"len mismatch {len(d)} vs {n}"
    return d

def parse_stream(d):
    # returns (blocks, end_ok, trailing, total_dec)
    pos = 0
    blocks = []
    n = len(d)
    while pos < n:
        tag = d[pos]
        if tag == 0xFF:
            break
        if tag == 0x00:
            if pos+5 > n: return (blocks, False, "trunc-raw-hdr", None)
            dec = struct.unpack_from('<I', d, pos+1)[0]
            tot = 5+dec
            blocks.append({"tag":0,"pos":pos,"dec":dec,"tot":tot})
            pos += tot
        elif tag == 0x01:
            if pos+9 > n: return (blocks, False, "trunc-comp-hdr", None)
            dec = struct.unpack_from('<I', d, pos+1)[0]
            bo = struct.unpack_from('<H', d, pos+5)[0]
            fo = struct.unpack_from('<H', d, pos+7)[0]
            tot = fo+10
            fb = {}
            if pos+fo+10 <= n:
                flags, tc, lc, lic, dc = struct.unpack_from('<HHHHH', d, pos+fo)
                fb = {"flags":flags,"tok":tc,"len":lc,"lit":lic,"dist":dc,
                      "m_lit":flags&7,"m_tok":(flags>>3)&7,"m_len":(flags>>6)&7,"m_dist":(flags>>9)&7,"res":(flags>>12)&15,
                      "bo":bo,"fo":fo,"byte_region":bo-9,"bitstream":fo-bo}
            blocks.append({"tag":1,"pos":pos,"dec":dec,"tot":tot,"bo":bo,"fo":fo,"fb":fb})
            pos += tot
        else:
            return (blocks, False, f"badtag {tag:02x} @{pos}", None)
    end_ok = (pos < n and d[pos]==0xFF)
    trailing = n-(pos+1) if end_ok else None
    total_dec = sum(b["dec"] for b in blocks)
    return (blocks, end_ok, trailing, total_dec)

def sha8(d):
    return hashlib.sha256(d).hexdigest()[:8]

def cell(name, total, P, S, algo="e05", seed=400, do_prefix_only=False):
    inp = os.path.join(WORK, f"{name}.bin")
    outp = os.path.join(WORK, f"{name}.lz")
    data = make_input(total, P, S, seed)
    open(inp,"wb").write(data)
    enc = enc_file(inp, outp, algo)
    blocks, end_ok, trailing, total_dec = parse_stream(enc)
    walk_ok = end_ok and trailing==0 and total_dec==total
    # single-block detail
    det = ""
    if len(blocks)==1 and blocks[0]["tag"]==1:
        fb = blocks[0]["fb"]
        det = f"t{fb['tok']}ln{fb['len']}lit{fb['lit']}d{fb['dist']} m{fb['m_lit']}{fb['m_tok']}{fb['m_len']}{fb['m_dist']} br{fb['byte_region']}bs{fb['bitstream']}"
    elif len(blocks)==1 and blocks[0]["tag"]==0:
        det = "RAW1"
    else:
        det = f"{len(blocks)}blk:" + "+".join("R" if b["tag"]==0 else "C" for b in blocks)
    C = len(enc)+S if (len(blocks)==1 and blocks[0]["tag"]==1) else None
    # prefix-only encode
    pre_n = pre_det = None
    if do_prefix_only and P>0:
        pre_in = os.path.join(WORK, f"{name}.pre.bin")
        pre_out = os.path.join(WORK, f"{name}.pre.lz")
        open(pre_in,"wb").write(data[:P])
        pre_enc = enc_file(pre_in, pre_out, algo)
        pb, pe, pt, ptd = parse_stream(pre_enc)
        pre_n = len(pre_enc)
        if len(pb)==1 and pb[0]["tag"]==1:
            f = pb[0]["fb"]
            pre_det = f"t{f['tok']}ln{f['len']}lit{f['lit']}d{f['dist']}"
        elif len(pb)==1 and pb[0]["tag"]==0:
            pre_det = "RAW"
        else:
            pre_det = f"{len(pb)}blk"
    row = {"name":name,"total":total,"P":P,"S":S,"algo":algo,
           "enc_len":len(enc),"sha":sha8(enc),"C":C if C else "",
           "walk": "OK" if walk_ok else f"BAD end{end_ok} trail{trailing} dec{total_dec}",
           "det":det,"pre_len":pre_n if pre_n else "","pre_det":pre_det if pre_det else ""}
    print(f"{name} T{total}P{P}S{S} {algo} len={len(enc)} sha={row['sha']} C={row['C']} {det} walk={row['walk']} pre={pre_n} {pre_det if pre_det else ''}", flush=True)
    return row, enc, blocks

if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--suite", default="all")
    args = ap.parse_args()
    rows = []
    def run_suite(s):
        if s=="a" or s=="all":
            for P in [250,750,1500,2500,3500,5000]:
                r,_,_ = cell(f"a_P{P}", 8192, P, 40, "e05", 400, True)
                rows.append(r)
        if s=="b1" or s=="all":
            for P in range(450,551,10):
                r,_,_ = cell(f"b1_P{P}", 8192, P, 40, "e05", 400, False)
                rows.append(r)
        if s=="b2" or s=="all":
            for P in range(2950,3051,10):
                r,_,_ = cell(f"b2_P{P}", 8192, P, 40, "e05", 400, False)
                rows.append(r)
        if s=="b3" or s=="all":
            for P in range(3950,4051,10):
                r,_,_ = cell(f"b3_P{P}", 8192, P, 40, "e05", 400, False)
                rows.append(r)
        if s=="c" or s=="all":
            for T in [4096,16384]:
                for P in [750,3500]:
                    r,_,_ = cell(f"c_T{T}_P{P}", T, P, 40, "e05", 400, True)
                    rows.append(r)
    run_suite(args.suite)
    # append csv
    csvp = os.path.join(BASE, "MEASURED11.csv")
    write_hdr = not os.path.exists(csvp)
    # if suite subset, keep existing; dedupe by name later
    import csv as _csv
    existing = {}
    if os.path.exists(csvp):
        with open(csvp) as f:
            for r in _csv.DictReader(f):
                existing[r["name"]] = r
    for r in rows:
        existing[r["name"]] = r
    with open(csvp,"w",newline="") as f:
        w = _csv.DictWriter(f, fieldnames=["name","total","P","S","algo","enc_len","sha","C","walk","det","pre_len","pre_det"])
        w.writeheader()
        for k in sorted(existing):
            w.writerow(existing[k])
    print(f"wrote {csvp} n={len(existing)}")
