#!/usr/bin/env python3
"""Debug +2 replay overrun on rand128 blk0."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from parse import parse_stream, parse_comp
from replay import decode_block

BASE = os.path.dirname(os.path.abspath(__file__))
ps = parse_stream(os.path.join(BASE, "enc", "rand128_50000.lzmesh"))
b = ps["bytes"]
bl = [x for x in ps["blocks"] if x["type"] == "COMP"][0]
c = parse_comp(bl, b)
print("comp:", {k: c[k] for k in ("decoded","bitoff","footoff","flags","tok_c","len_c","lit_c","dis_c","mode_lit","mode_tok","mode_len","mode_dis")})
dec = decode_block(c, b, 0, 0)
if "fail" in dec:
    print("decode fail:", dec["fail"]); sys.exit()
s = dec["syms"]
print("tok bytes:", [hex(x) for x in s["tok"]])
print("len bytes:", [hex(x) for x in s["len"]])
print("lit_n:", len(s["lit"]), "lit[:8]:", [hex(x) for x in s["lit"][:8]])
print("byte_region_len:", dec["byte_region_len"], "bcursor_end:", dec["bcursor_end"])
# manual replay trace
lits, toks, lens = s["lit"], s["tok"], s["len"]
litpos = 0; lenpos = 0
out = 0
# first byte rule
out += 1; litpos = 1
print(f"first-byte: out={out} litpos={litpos}")
def dl(short, esc):
    global lenpos
    if short != esc: return short
    e = lens[lenpos]; lenpos += 1
    if e == 255:
        e = lens[lenpos] | (lens[lenpos+1]<<8) | (lens[lenpos+2]<<16) | (lens[lenpos+3]<<24)
        lenpos += 4
    return esc + e
for ti, tok in enumerate(toks):
    ls = (tok >> 6) & 3; nd = (tok >> 5) & 1
    if nd: lsh = tok & 0x1F; lim = 31; rep = None
    else: rep = (tok >> 3) & 3; lsh = tok & 7; lim = 7
    lr = dl(ls, 3); mc = dl(lsh, lim); ml = mc + 2
    print(f"tok{ti}={tok:#04x} lit_short={ls} new_dist={nd} rep={rep} len_short={lsh} lim={lim} -> lit_run={lr} match_code={mc} match_len={ml} lenpos={lenpos}")
    out += lr + ml
    litpos += lr
print(f"total out={out} decoded={c['decoded']} litpos={litpos} litn={len(lits)} lenpos={lenpos} lenn={len(lens)}")
