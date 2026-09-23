#!/usr/bin/env python3
"""error matrix part 2: trailing + foreign + bitflips + forged sizes — own code"""
import subprocess, os, struct, random
D="/Users/mrowlinson/Projects/LZMESH/tmp/re/container"
CRE=f"{D}/cre"; FOR=f"{D}/foreign"
E=f"{D}/encoded"; C=f"{D}/corpora"; T=f"{D}/err"
os.makedirs(T, exist_ok=True)

def dec_bytes(data, cap, tag="tmp2"):
    inp=f"{T}/_{tag}.bin"; out=f"{T}/_{tag}.out"
    open(inp,"wb").write(data)
    r=subprocess.run([CRE,"dec",inp,out,str(cap)],capture_output=True,text=True)
    dec=-1
    for tok in r.stdout.strip().split():
        if tok.startswith("dec="): dec=int(tok.split("=")[1])
    dout=b""
    if os.path.exists(out):
        dout=open(out,"rb").read(); os.remove(out)
    os.remove(inp)
    return dec, dout

def test_trailing():
    print("=== TRAILING ===")
    log=open(f"{D}/err_trailing.log","w")
    for base, orig_len in [("c01_1B.bin",1),("c05_text100k.bin",100000),("c00_empty.bin",0)]:
        enc=open(f"{E}/{base}.lzmesh","rb").read()
        orig=open(f"{C}/{base}","rb").read() if orig_len>0 else b""
        for trail in [b"\x00", b"\xff", b"ABCD", b"\x00"*10]:
            forged=enc+trail
            cap=orig_len if orig_len>0 else 10
            dec,dout=dec_bytes(forged,cap,f"tr{len(trail)}")
            # also walk: terminator not final?
            log.write(f"{base} +{len(trail)}B trail {trail[:4].hex()} dec={dec} (full_ok={dec==orig_len})\n")
            print(f"  {base} +{len(trail)}B -> dec={dec}")
            if orig_len>0 and dec>0:
                log.write(f"    prefix_ok={dout==orig[:len(dout)]}\n")
    log.close()

def test_foreign():
    print("=== FOREIGN ===")
    log=open(f"{D}/err_foreign.log","w")
    # input: 10KB text (compressible by all)
    inp_data=(b"The quick brown fox jumps over the lazy dog. "*250)[:10000]
    open(f"{T}/foreign_in.bin","wb").write(inp_data)
    for algo in ["lzfse","zlib","lz4","lzma","lzmesh"]:
        out=f"{T}/foreign_{algo}.bin"
        r=subprocess.run([FOR,algo,f"{T}/foreign_in.bin",out],capture_output=True,text=True)
        log.write(r.stdout)
        print(f"  encode {algo}: {r.stdout.strip()}")
    # decode each foreign payload with LZMESH decoder, cap 20000
    for algo in ["lzfse","zlib","lz4","lzma"]:
        data=open(f"{T}/foreign_{algo}.bin","rb").read()
        log.write(f"{algo} payload head: {data[:16].hex(' ')}\n")
        dec,dout=dec_bytes(data, 20000, f"for{algo}")
        log.write(f"LZMESH-dec({algo}_payload)={dec}\n")
        print(f"  LZMESH dec {algo} payload ({len(data)}B) -> {dec}")
    # control: lzmesh payload decodes
    data=open(f"{T}/foreign_lzmesh.bin","rb").read()
    dec,dout=dec_bytes(data,20000,"forctl")
    log.write(f"LZMESH-dec(lzmesh_payload)={dec} match={dout==inp_data}\n")
    print(f"  LZMESH dec lzmesh payload -> {dec} match={dout==inp_data}")
    # reverse: LZMESH payload into foreign decoders? use compression_decode_buffer with other algo — need C helper
    # write tiny C for cross-decode
    log.close()

def test_bitflips():
    print("=== BITFLIPS ===")
    log=open(f"{D}/err_bitflip.log","w")
    # two streams: small COMP c03 (23B, ds=64) and larger COMP c05 (79B, ds=100K) + RAW c06 slice?
    # flip single bit at each byte offset (bit0) for full stream, decode, record dec + content
    for base, orig_len in [("c03_zeros64.bin",64),("c05_text100k.bin",100000)]:
        enc=bytearray(open(f"{E}/{base}.lzmesh","rb").read())
        orig=open(f"{C}/{base}","rb").read()
        elen=len(enc)
        n0=0; nsilent=0; nother=0
        log.write(f"--- {base} elen={elen} orig={orig_len} ---\n")
        for off in range(elen):
            for bit in ([0] if elen>30 else [0,7]):  # for small, test 2 bits; large test bit0 only
                f=bytearray(enc); f[off]^=(1<<bit)
                dec,dout=dec_bytes(bytes(f),orig_len,f"bf{off}_{bit}")
                if dec==0:
                    n0+=1
                    res="ZERO"
                elif dec==orig_len:
                    if dout==orig:
                        # same content despite flip? (e.g., flip in padding?) — record
                        res="SAME_LEN_SAME_CONTENT??"
                        nother+=1
                    else:
                        # find first mismatch + count correct prefix
                        mm=next((i for i in range(min(len(dout),len(orig))) if dout[i]!=orig[i]), len(dout))
                        res=f"SILENT_CORRUPT first_diff={mm} correct_prefix={mm}/{orig_len}"
                        nsilent+=1
                else:
                    res=f"OTHER_LEN dec={dec}"
                    nother+=1
                log.write(f"off={off} bit={bit} orig_byte={enc[off]:02x} -> dec={dec} {res}\n")
        print(f"  {base}: zero={n0} silent={nsilent} other={nother}")
        log.write(f"SUMMARY {base}: zero={n0} silent={nsilent} other={nother}\n")
    # targeted: length vs content — flip in ds field vs payload mid
    # c04 run 27B: ds at 1..4, f0 at 5..6, f1 at 7..8, payload, footer, term
    log.write("--- targeted c04_run64k ---\n")
    enc=bytearray(open(f"{E}/c04_run64k.bin.lzmesh","rb").read())
    orig=open(f"{C}/c04_run64k.bin","rb").read()
    targets={"ds_LSB":1,"ds_MSB":4,"f0_LSB":5,"f1_LSB":7,"payload":10,"footer":18,"term":26}
    for name,off in targets.items():
        f=bytearray(enc); f[off]^=0x01
        dec,dout=dec_bytes(bytes(f),65536,f"t{name}")
        if dec==65536 and dout!=orig:
            mm=next((i for i in range(65536) if dout[i]!=orig[i]), -1)
            res=f"SILENT first_diff={mm}"
        elif dec==0: res="ZERO"
        else: res=f"dec={dec} match={dout==orig}"
        log.write(f"{name} off={off} -> {res}\n")
        print(f"  {name} -> {res}")
    log.close()

def test_forged_size():
    print("=== FORGED DS ===")
    log=open(f"{D}/err_forged.log","w")
    # RAW single-block: c01 (ds=1), c06 (ds=100000)
    # COMP single-block: c04 (ds=65536), c05 (ds=100000)
    for base, true_ds, is_raw in [("c01_1B.bin",1,True),("c06_rand100k.bin",100000,True),
                                   ("c04_run64k.bin",65536,False),("c05_text100k.bin",100000,False)]:
        enc=bytearray(open(f"{E}/{base}.lzmesh","rb").read())
        orig=open(f"{C}/{base}","rb").read()
        elen=len(enc)
        log.write(f"--- {base} true_ds={true_ds} raw={is_raw} elen={elen} ---\n")
        print(f"--- {base} true={true_ds}")
        for forged in [0, 1, true_ds-1 if true_ds>1 else 0, true_ds+1, true_ds+100,
                       0x7fffffff, 0x80000000, 0xffffffff]:
            if forged==true_ds: continue
            f=bytearray(enc)
            struct.pack_into('<I',f,1,forged & 0xffffffff)
            # decode with cap = max(true, forged, small) — use 200000 cap (or bigger for huge forged? cap huge not possible; use true cap + large cap)
            # test two caps: true cap and large cap
            for cap in sorted(set([true_ds if true_ds>0 else 10, 200000, 2000000])):
                # skip absurd caps for huge test? still test, malloc 2M ok
                dec,_=dec_bytes(bytes(f),cap,f"fg{forged:x}_{cap}")
                log.write(f"forged={forged} (0x{forged:08x}) cap={cap} dec={dec}\n")
            print(f"  forged {forged} done")
    log.close()

if __name__=="__main__":
    test_trailing()
    test_foreign()
    test_bitflips()
    test_forged_size()
    print("done part2")
