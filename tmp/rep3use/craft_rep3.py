#!/usr/bin/env python3
"""craft_rep3.py — (d) hand-crafted rep3 tokens, decoder ACCEPT?"""
import os, subprocess
HERE=os.path.dirname(os.path.abspath(__file__))
PROBE=os.path.join(HERE,"probe3")

def craft(hexstr, name, cap):
    data=bytes.fromhex(hexstr)
    inf=os.path.join(HERE,f"craft_{name}.bin")
    outf=os.path.join(HERE,f"craft_{name}.out")
    open(inf,"wb").write(data)
    r=subprocess.run([PROBE,"decfile","0xE05",inf,str(cap),outf],capture_output=True,text=True)
    print(f"[{name}] {r.stdout.strip()} {r.stderr.strip()}")
    # also parse with our parser to verify our understanding
    import parse3
    try:
        fdata,blocks,out,recent=parse3.replay_stream(inf)
        b=blocks[0]
        print(f"  parse toks={' '.join(f'{x:02x}' for x in b['toks'])} dists={b['dists']} replay={b.get('replay_ok')} {b.get('replay_msg')}")
        print(f"  our_out len={len(out)} hex={bytes(out).hex(' ')}")
    except Exception as e:
        print(f"  parse fail {e}")
    # check decoder output
    try:
        dec=open(outf,"rb").read()
        print(f"  apple_out len={len(dec)} hex={dec.hex(' ')}")
        # expected? for simple crafts, 'A'*N
    except FileNotFoundError:
        print(f"  apple REJECT (no out file, dec=0)")
    print()

if __name__=="__main__":
    # simple rep3 L4 D1 (initial recent)
    craft("01 05 00 00 00 0b 00 0b 00 41 1a 00 00 01 00 00 00 01 00 00 00 ff","rep3L4D1",16)
    # simple rep3 L2 D1
    craft("01 03 00 00 00 0b 00 0b 00 41 18 00 00 01 00 00 00 01 00 00 00 ff","rep3L2D1",16)
    # distinct recent [5,4,3,2] slot3=2, rep3 L4 D2
    craft("01 1a 00 00 00 18 00 18 00 41 42 43 44 45 46 a2 62 62 62 1a 01 02 03 04 00 00 05 00 00 00 06 00 04 00 ff","rep3L4D2distinct",64)
    # control: same but rep0 instead of rep3? Token 0x0A (rep0? No, rep0 L4 = 0x02? Let's compute: lit0 rep0 len2 => 0x02. Use 02.)
    # rep0 L4 D5 (most recent=5) should also ACCEPT (positive control)
    craft("01 1a 00 00 00 18 00 18 00 41 42 43 44 45 46 a2 62 62 62 02 01 02 03 04 00 00 05 00 00 00 06 00 04 00 ff","rep0L4D5control",64)
    # rep1 L4 (0x0A) control
    craft("01 1a 00 00 00 18 00 18 00 41 42 43 44 45 46 a2 62 62 62 0a 01 02 03 04 00 00 05 00 00 00 06 00 04 00 ff","rep1L4control",64)
    # rep2 L4 (0x12) control
    craft("01 1a 00 00 00 18 00 18 00 41 42 43 44 45 46 a2 62 62 62 12 01 02 03 04 00 00 05 00 00 00 06 00 04 00 ff","rep2L4control",64)
