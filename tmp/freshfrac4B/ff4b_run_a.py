#!/usr/bin/env python3
"""ff4b_run_a: decoder policy cells (hand-crafted beyond-bound). Terse."""
import os, subprocess, sys
BASE = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/freshfrac4B"
sys.path.insert(0, BASE)
import ff4b_craft, ff4b_parse

ENC = os.path.join(BASE, "ff4b_enc")
LOG = os.path.join(BASE, "a_raw.log")

def run(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True)
    return p

def cell(L, d, trailing=50):
    tag = f"L{L}_d{d}"
    s, e, info = ff4b_craft.build_stream_for_decoder_test(L, d, trailing)
    sp = os.path.join(BASE, f"a_{tag}.bin")
    ep = os.path.join(BASE, f"a_{tag}.exp")
    dp = os.path.join(BASE, f"a_{tag}.dec")
    open(sp, "wb").write(s)
    open(ep, "wb").write(e)
    # our replay
    try:
        out, _ = ff4b_parse.replay_stream(s)
        replay_ok = (out == e)
    except Exception as ex:
        replay_ok = f"FAIL {ex}"
    # apple decode
    p = run([ENC, "dec", sp, dp, str(len(e)), "system"])
    # read dec if exists
    try:
        dec = open(dp, "rb").read()
        exact = (dec == e)
        declen = len(dec)
    except:
        dec = None; exact = False; declen = 0
    # parse apple stderr for out=
    apple_out = p.stderr.strip()
    verdict = "ACCEPT-EXACT" if exact else ("REJECT" if declen == 0 and dec is None else f"MISMATCH declen={declen}")
    # Actually harness writes file only if d>0; if reject, no file or old? Remove stale first.
    line = f"{tag}: stream={len(s)} exp={len(e)} t0=0x{info['cinfo']['t0']:02x} dsym=0x{info['cinfo']['dsym']:02x} sb{info['cinfo']['sb']} suf{info['cinfo']['suf']} region={info['cinfo']['region']} bytereg={info['cinfo']['bytereg']} bo={info['cinfo']['bo']} fo={info['cinfo']['fo']} ds={info['cinfo']['ds']} replay={replay_ok} apple='{apple_out}' verdict={verdict}"
    print(line, flush=True)
    with open(LOG, "a") as f:
        f.write(line + "\n")
        f.write(f"  stderr: {p.stderr.strip()} stdout: {p.stdout.strip()}\n")
    return line

if __name__ == "__main__":
    # clean stale decs
    import glob
    for x in glob.glob(os.path.join(BASE, "a_*.dec")):
        try: os.remove(x)
        except: pass
    open(LOG, "w").write("# task a decoder policy\n")
    for L, d in [(3, 4096), (4, 65536), (5, 1048576)]:
        cell(L, d, 50)
