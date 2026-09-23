#!/usr/bin/env python3
"""ff4b_run_c: const-hunt cells (encoder bounds). Terse."""
import os, subprocess, sys
BASE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/freshfrac4B"
sys.path.insert(0, BASE)
import ff4b_parse
ENC = os.path.join(BASE, "ff4b_enc")
LOG = os.path.join(BASE, "c_raw.log")

def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)

def build_input(L, d, trail=200):
    P = bytes([0xA0+i for i in range(L)])
    assert d >= L
    return P + bytes([0xCC])*(d-L) + P + bytes([0xDD])*trail

def cell(L, d):
    tag = f"L{L}_d{d}"
    data = build_input(L, d)
    inp = os.path.join(BASE, f"c_{tag}.bin")
    encp = os.path.join(BASE, f"c_{tag}.enc")
    decp = os.path.join(BASE, f"c_{tag}.dec")
    open(inp, "wb").write(data)
    # encode E05
    pe = run([ENC, "enc", inp, encp, "0xE05", "system"])
    try:
        enc = open(encp, "rb").read()
    except:
        enc = b""
    # decode + verify round-trip
    pd = run([ENC, "dec", encp, decp, str(len(data)), "system"])
    try:
        dec = open(decp, "rb").read()
        rt = (dec == data)
    except:
        rt = False
        dec = b""
    # parse
    try:
        blks = ff4b_parse.walk(enc)
        nblk = len([b for b in blks if b["tag"] != 0xFF])
        # collect matches
        matches = []  # (blk_idx, tok_idx, t, Lml, d, new?)
        huff = False
        parse_err = ""
        comp_parses = []
        for bi, b in enumerate(blks):
            if b["tag"] != 0x01: continue
            try:
                p = ff4b_parse.parse_compressed_block(enc, b)
            except Exception as e:
                if "HUFFMAN" in str(e): huff = True
                parse_err = str(e)
                continue
            comp_parses.append(p)
            # need replay to get per-token L/d with len escapes? Use replay_stream for full?
            # Simpler: use replay_stream token infos
        # full replay for token L/d
        try:
            out, info = ff4b_parse.replay_stream(enc)
            replay_ok = (out == data)
            # gather new-dist matches
            for binfo in info["blocks"]:
                if binfo.get("type") != "comp": continue
                for ti in binfo["toks"]:
                    t = ti["t"]; ml = ti["ml"]; dd = ti["d"]; new = ti["tf"]["new"]
                    matches.append((binfo["blk"]["idx"], ti["i"], t, ml, dd, new))
        except Exception as e:
            replay_ok = f"FAIL {e}"
    except Exception as e:
        nblk = -1; matches = []; replay_ok = f"WALKFAIL {e}"; huff=False; parse_err=str(e); comp_parses=[]
    # verdict: target found?
    found = [m for m in matches if m[3]==L and m[4]==d and m[5]==1]
    # also any new match with d==target (any L)?
    anyd = [m for m in matches if m[4]==d and m[5]==1]
    verdict = "MATCH" if found else "LITERAL"
    # details for log
    # first comp parse summary if exists
    if comp_parses:
        p0 = comp_parses[0]
        f = p0["footer"]
        det = f"nblk={nblk} tc={f['tc']} lc={f['lc']} litc={f['litc']} dc={f['dc']} flags=0x{f['flags']:04x} toks={[hex(x) for x in p0['toks']]} dsyms={[hex(x) for x in p0['dsyms']]} dists={p0['dists']} sbs={p0['sbs']}"
    else:
        det = f"nblk={nblk} parse_err={parse_err} huff={huff}"
    line = f"{tag}: in={len(data)} enc={len(enc)} rt={rt} replay={replay_ok} verdict={verdict} found={found} anyd={anyd} matches={matches} | {det}"
    print(line, flush=True)
    with open(LOG, "a") as lf:
        lf.write(line + "\n")
        lf.write(f"  enc_stderr: {pe.stderr.strip()}\n  dec_stderr: {pd.stderr.strip()}\n")
    return (tag, verdict, line)

if __name__ == "__main__":
    import glob
    for x in glob.glob(os.path.join(BASE, "c_*")):
        try: os.remove(x)
        except: pass
    open(LOG, "w").write("# task c\n")
    for L, d in [(5, 1048576), (5, 2097152), (4, 1048575)]:
        cell(L, d)
