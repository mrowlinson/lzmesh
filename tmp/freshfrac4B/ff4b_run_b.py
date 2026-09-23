#!/usr/bin/env python3
"""ff4b_run_b: L-coupling large-d cells. Terse."""
import os, subprocess, sys
BASE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/freshfrac4B"
sys.path.insert(0, BASE)
import ff4b_parse
ENC = os.path.join(BASE, "ff4b_enc")
LOG = os.path.join(BASE, "b_raw.log")

def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)

def build_input(L, d, trail=200):
    P = bytes([0xA0+i for i in range(L)])
    assert d >= L
    # L up to 16, P distinct 0xA0..0xAF ok
    return P + bytes([0xCC])*(d-L) + P + bytes([0xDD])*trail

def cell(L, d):
    tag = f"L{L}_d{d}"
    print(f"START {tag} ...", flush=True)
    data = build_input(L, d)
    inp = os.path.join(BASE, f"b_{tag}.bin")
    encp = os.path.join(BASE, f"b_{tag}.enc")
    decp = os.path.join(BASE, f"b_{tag}.dec")
    # write input (may be large; stream)
    open(inp, "wb").write(data)
    in_len = len(data)
    del data
    pe = run([ENC, "enc", inp, encp, "0xE05", "system"])
    try:
        enc = open(encp, "rb").read()
    except:
        enc = b""
    # need original for verify; re-read (or keep? re-read to save mem)
    orig = open(inp, "rb").read()
    pd = run([ENC, "dec", encp, decp, str(len(orig)), "system"])
    try:
        dec = open(decp, "rb").read()
        rt = (dec == orig)
    except:
        rt = False
    # parse (need orig for replay compare)
    try:
        blks = ff4b_parse.walk(enc)
        nblk = len([b for b in blks if b["tag"] != 0xFF])
        comp0 = None
        for b in blks:
            if b["tag"] == 0x01:
                try:
                    comp0 = ff4b_parse.parse_compressed_block(enc, b)
                    break
                except Exception as e:
                    comp0 = f"FAIL {e}"
                    break
        try:
            out, info = ff4b_parse.replay_stream(enc)
            replay_ok = (out == orig)
            matches = []
            for binfo in info["blocks"]:
                if binfo.get("type") != "comp": continue
                for ti in binfo["toks"]:
                    matches.append((binfo["blk"]["idx"], ti["i"], ti["t"], ti["ml"], ti["d"], ti["tf"]["new"]))
        except Exception as e:
            replay_ok = f"FAIL {e}"
            matches = []
    except Exception as e:
        nblk = -1; matches = []; replay_ok = f"WALKFAIL {e}"; comp0 = None
    found = [m for m in matches if m[3]==L and m[4]==d and m[5]==1]
    anyd = [m for m in matches if m[4]==d and m[5]==1]
    verdict = "MATCH" if found else "LITERAL"
    if isinstance(comp0, dict):
        f = comp0["footer"]
        det = f"nblk={nblk} tc={f['tc']} lc={f['lc']} litc={f['litc']} dc={f['dc']} flags=0x{f['flags']:04x} toks={[hex(x) for x in comp0['toks']]} dsyms={[hex(x) for x in comp0['dsyms']]} dists={comp0['dists']} sbs={comp0['sbs']} sufs={comp0['sufs']} lanes={comp0['lanes']['lane_lens']} ib={comp0['lanes']['ib']}"
    else:
        det = f"nblk={nblk} comp0={comp0}"
    line = f"{tag}: in={in_len} enc={len(enc)} rt={rt} replay={replay_ok} verdict={verdict} found={found} anyd={anyd} matches={matches} | {det}"
    print(line, flush=True)
    with open(LOG, "a") as lf:
        lf.write(line + "\n")
        lf.write(f"  enc: {pe.stderr.strip()}\n  dec: {pd.stderr.strip()}\n")
    return line

if __name__ == "__main__":
    import glob
    # don't delete on rerun? caller handles
    if len(sys.argv) > 1 and sys.argv[1] == "clean":
        for x in glob.glob(os.path.join(BASE, "b_*")):
            try: os.remove(x)
            except: pass
        open(LOG, "w").write("# task b\n")
    else:
        open(LOG, "a").write("# run\n")
    # 9 cells
    cells = [(6,2097152),(6,8388608),(6,16777216),
             (8,2097152),(8,8388608),(8,16777216),
             (16,2097152),(16,8388608),(16,16777216)]
    for L,d in cells:
        cell(L,d)
