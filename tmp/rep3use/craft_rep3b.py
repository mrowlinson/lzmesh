#!/usr/bin/env python3
"""craft_rep3b.py — C6-satisfying rep3 D1 + more"""
import os, subprocess
HERE=os.path.dirname(os.path.abspath(__file__))
PROBE=os.path.join(HERE,"probe3")
import parse3

def test(hexstr,name,cap):
    data=bytes.fromhex(hexstr)
    inf=os.path.join(HERE,f"craft_{name}.bin"); outf=os.path.join(HERE,f"craft_{name}.out")
    open(inf,"wb").write(data)
    # cleanup old out
    try: os.remove(outf)
    except: pass
    r=subprocess.run([PROBE,"decfile","0xE05",inf,str(cap),outf],capture_output=True,text=True)
    dec_len=None
    try:
        dec=open(outf,"rb").read()
        dec_len=len(dec)
        ohex=dec.hex(' ')[:120]
    except FileNotFoundError:
        dec_len=0; ohex="(reject)"
    # parse
    try:
        fdata,blocks,out,recent=parse3.replay_stream(inf)
        b=blocks[0]
        toks=' '.join(f"{x:02x}" for x in b["toks"]) if b["toks"] else "HUFF"
        msg=f"toks=[{toks}] dists={b['dists']} replay={b.get('replay_ok')} our_len={len(out)}"
    except Exception as e:
        msg=f"parse fail {e}"
    print(f"[{name}] probe={r.stdout.strip()} apple_dec={dec_len} {ohex} | {msg}")

if __name__=="__main__":
    # rep3 L16 D1 lit0: tok 1f, lens 07, ds=17 (0x11), b=12,f=12
    # block: 01 11 00 00 00 0c 00 0c 00 | 41 1f 07 | footer 00 00 01 00 01 00 01 00 00 00 | ff
    # byte region: lits[41] toks[1f] lens[07] =3 bytes. b=9+3=12 ok.
    # footer: flags 0000 tc0100 lc0100 litc0100 dc0000
    test("01 11 00 00 00 0c 00 0c 00 41 1f 07 00 00 01 00 01 00 01 00 00 00 ff","rep3L16D1_C6ok",64)
    # rep3 L12 D1: mlen12 code10 extra3 (10-7=3). tok 1f (lit0 rep3 esc), lens 03. ds=13 (0x0d). b=12 f=12. 12<13 true.
    test("01 0d 00 00 00 0c 00 0c 00 41 1f 03 00 00 01 00 01 00 01 00 00 00 ff","rep3L12D1_C6ok",64)
    # rep3 L4 D1 but with large lit to try C6? As argued impossible, but test lit11 (extra8) ds=16 f=23 -> C6 fail, expect REJECT (control for C6)
    # lit11: token DA? lit3 esc rep3 len2 (mlen4). DA=D8+2? D8=11011000 (lit3 rep3 len0), +2 => DA. lens: lit extra 8 (11-3=8). No len esc. lits: 12 bytes (41 + 11 lits). lens 1 byte (08). toks 1 (DA). byte region=12+1+1=14. b=23 f=23. ds=16. 23<16 false -> REJECT.
    # lits: 41 42 43 44 45 46 47 48 49 4a 4b 4c (12)
    test("01 10 00 00 00 17 00 17 00 41 42 43 44 45 46 47 48 49 4a 4b 4c da 08 00 00 01 00 01 00 0c 00 00 00 ff","rep3L4D1_C6fail",64)
