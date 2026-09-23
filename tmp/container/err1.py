#!/usr/bin/env python3
"""error matrix part 1: truncation + undersized + invalid tags — own code"""
import subprocess, os, struct, glob
D="/Users/mrowlinson/Projects/LZMESH/tmp/re/container"
CRE=f"{D}/cre"
E=f"{D}/encoded"; C=f"{D}/corpora"
T=f"{D}/err"
os.makedirs(T, exist_ok=True)

def dec_bytes(data, cap, tag="tmp"):
    inp=f"{T}/_{tag}.bin"; out=f"{T}/_{tag}.out"
    open(inp,"wb").write(data)
    r=subprocess.run([CRE,"dec",inp,out,str(cap)],capture_output=True,text=True)
    # parse dec= from stdout "enc=.. cap=.. dec=.."
    dec=-1
    for tok in r.stdout.strip().split():
        if tok.startswith("dec="):
            dec=int(tok.split("=")[1])
    dout=b""
    if os.path.exists(out):
        dout=open(out,"rb").read()
        os.remove(out)
    os.remove(inp)
    return dec, dout, r.stdout.strip()

def test_truncation():
    print("=== TRUNCATION ===")
    log=open(f"{D}/err_trunc.log","w")
    # use 3 streams: small COMP (c03 23B), text COMP (c05 79B), mixed (c08 50137B), RAW (c06 100006B)
    cases=[
        ("c03_zeros64.bin.lzmesh", 64),
        ("c05_text100k.bin.lzmesh", 100000),
        ("c04_run64k.bin.lzmesh", 65536),
        ("c08_mixed200k.bin.lzmesh", 200000),
    ]
    for encname, orig_len in cases:
        data=open(f"{E}/{encname}","rb").read()
        elen=len(data)
        # 8+ cut points: 0,1,2,5,9, elen//4, elen//2, elen-2, elen-1
        cuts=sorted(set([0,1,2,5,9, elen//4, elen//2, elen-10, elen-2, elen-1]))
        cuts=[c for c in cuts if 0<=c<elen]
        # ensure >=8
        log.write(f"--- {encname} elen={elen} orig={orig_len} cuts={cuts}\n")
        print(f"--- {encname} elen={elen} cuts={len(cuts)}")
        for cut in cuts:
            trunc=data[:cut]
            dec,dout,_=dec_bytes(trunc, orig_len, f"tr{cut}")
            log.write(f"cut={cut}/{elen} dec={dec} expect0={dec==0}\n")
            print(f"  cut {cut}/{elen} -> dec={dec}")
        # also full (control, should decode)
        dec,dout,_=dec_bytes(data, orig_len, "full")
        log.write(f"full dec={dec} match={dout==open(f'{C}/{encname.replace('.lzmesh','')}','rb').read()}\n")
        print(f"  full -> dec={dec}")
    log.close()

def test_undersized():
    print("=== UNDERSIZED ===")
    log=open(f"{D}/err_under.log","w")
    cases=[
        ("c05_text100k.bin", 100000),
        ("c04_run64k.bin", 65536),
        ("c01_1B.bin", 1),
        ("c08_mixed200k.bin", 200000),
    ]
    for base, orig_len in cases:
        enc=open(f"{E}/{base}.lzmesh","rb").read()
        orig=open(f"{C}/{base}","rb").read()
        caps=[0,1, orig_len//2, orig_len-1, orig_len, orig_len+1, orig_len+100]
        caps=sorted(set(c for c in caps if c>=0))
        log.write(f"--- {base} orig={orig_len} elen={len(enc)} caps={caps}\n")
        print(f"--- {base} orig={orig_len}")
        for cap in caps:
            dec,dout,_=dec_bytes(enc, cap, f"uc{cap}")
            # prefix correct? dout should equal orig[:dec] if dec==cap (truncated) or orig if full
            if dec>0:
                prefix_ok = (dout==orig[:len(dout)])
                # also check first mismatch
                if prefix_ok:
                    extra="prefix_ok"
                else:
                    # find first diff
                    mm=next((i for i in range(min(len(dout),len(orig))) if dout[i]!=orig[i]), -1)
                    extra=f"PREFIX_MISMATCH first={mm}"
            else:
                prefix_ok=None; extra="dec0"
                # for cap=0, dec=0 expected; check no crash
            log.write(f"cap={cap} dec={dec} dout_len={len(dout)} {extra}\n")
            print(f"  cap={cap} dec={dec} {extra}")
    log.close()

def test_invalid_tags():
    print("=== INVALID TAGS ===")
    log=open(f"{D}/err_badtag.log","w")
    # base: valid 1-byte RAW stream: 00 01 00 00 00 41 ff ; replace tag
    base=open(f"{E}/c01_1B.bin.lzmesh","rb").read()
    assert base==bytes.fromhex("00 01 00 00 00 41 ff"), base.hex()
    nreject=0; ntotal=0
    for tag in range(0x02, 0xFF):  # 02-FE
        forged=bytes([tag])+base[1:]
        dec,_,_=dec_bytes(forged, 10, f"bt{tag:02x}")
        ok=(dec==0)
        if ok: nreject+=1
        ntotal+=1
        if not ok:
            log.write(f"tag {tag:02x} dec={dec} NOT-REJECTED!\n")
            print(f"  tag {tag:02x} -> dec={dec} NOT-REJECTED")
    log.write(f"single-block invalid tags: reject {nreject}/{ntotal}\n")
    print(f"  single-block reject {nreject}/{ntotal}")
    # multi-block: c08 has 3 blocks; corrupt 2nd block tag (at offset 16408)
    mixed=open(f"{E}/c08_mixed200k.bin.lzmesh","rb").read()
    # find 2nd block offset via walk: we know from earlier: block1 @16408 tag 00
    assert mixed[16408]==0x00, f"{mixed[16408]:02x}"
    for tag in [0x02,0x03,0x7F,0x80,0xFE]:
        forged=mixed[:16408]+bytes([tag])+mixed[16408+1:]
        dec,_,_=dec_bytes(forged, 200000, f"bt2_{tag:02x}")
        log.write(f"2nd-block tag->{tag:02x} dec={dec}\n")
        print(f"  2nd-block tag {tag:02x} -> dec={dec}")
        if dec!=0: print("    NOT-REJECTED!")
    # single-byte streams 00..FF (no header): all should return 0 except FF (empty stream -> dec 0 with cap? FF alone decodes to 0 bytes, returns 0)
    # For single-byte FF, decode with cap 10 should return 0 (0 bytes written, terminator found). That's success-with-0, indistinguishable from error by return alone.
    # Record all.
    log.write("--- single-byte streams ---\n")
    for tag in [0x00,0x01,0x02,0x7F,0xFE,0xFF]:
        dec,_,_=dec_bytes(bytes([tag]), 100, f"sb{tag:02x}")
        log.write(f"single byte {tag:02x} dec={dec}\n")
        print(f"  single {tag:02x} -> dec={dec}")
    log.close()

if __name__=="__main__":
    test_truncation()
    test_undersized()
    test_invalid_tags()
    print("done part1")
