#!/usr/bin/env python3
"""run_all.py — chainlen mutation grid driver. Writes raw logs + verdicts.
Terse. All artifacts local tmp/chainlen/.
"""
import os, subprocess, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chainlen_lib import *

HERE = os.path.dirname(os.path.abspath(__file__))
DEC = os.path.join(HERE, "chainlen_decode")
LOG = open(os.path.join(HERE, "raw.log"), "w")

def apple_decode(data: bytes, cap: int):
    cpath = os.path.join(HERE, "_t.bin")
    opath = os.path.join(HERE, "_o.bin")
    open(cpath, "wb").write(data)
    try: os.unlink(opath)
    except: pass
    p = subprocess.run([DEC, cpath, str(cap), opath], capture_output=True, text=True, timeout=10)
    out = p.stdout + p.stderr
    LOG.write(f"=== apple cap={cap} clen={len(data)} ===\n{out}\n")
    # parse ret/fnv
    ret = None; fnv = None; allA = None; dss=None
    for line in out.splitlines():
        if "ret=" in line:
            # lib=... dss=.. clen=.. cap=.. ret=.. fnv=.. allA=..
            parts = line.split()
            for pt in parts:
                if pt.startswith("ret="): ret = int(pt[4:])
                if pt.startswith("fnv="): fnv = pt[4:]
                if pt.startswith("allA="): allA = int(pt[5:])
                if pt.startswith("dss="): dss = int(pt[4:])
    ob = b''
    if os.path.exists(opath):
        ob = open(opath, "rb").read()
    return {"ret": ret, "fnv": fnv, "allA": allA, "dss": dss, "out": ob, "raw": out}

def check_equal(apple, naive, cap):
    """compare ACCEPT? + bytes. Returns verdict string."""
    a_ok = (apple["ret"] is not None and apple["ret"] != 0)
    # Apple ret==cap with undersized is ACCEPT-truncated (no error signal). For exact cap, ret==cap==decoded means ACCEPT.
    # Apple ret==0 => REJECT.
    n_ok = naive.ok
    if a_ok != n_ok:
        return f"DIVERGE apple_ok={a_ok} ret={apple['ret']} naive_ok={n_ok} reason={naive.reason}"
    if not a_ok:
        return f"AGREE-REJECT naive_reason={naive.reason}"
    # both accept: compare bytes (up to ret)
    # naive.out may be longer than cap? naive clamps to cap. apple.out len == ret.
    if apple["out"] != naive.out[:len(apple["out"])]:
        # find first diff
        m = min(len(apple["out"]), len(naive.out))
        fd = -1
        for i in range(m):
            if apple["out"][i] != naive.out[i]:
                fd = i; break
        if fd < 0 and len(apple["out"]) != len(naive.out):
            fd = m
        return f"DIVERGE-BYTES firstdiff={fd} alen={len(apple['out'])} nlen={len(naive.out)}"
    return "AGREE-ACCEPT-EXACT"

def hexdump(b, n=64):
    return b[:n].hex() + ("..." if len(b) > n else "")

# ---------- (a) longest-match sweep ----------
def test_a():
    print("=== A longest-match sweep ===")
    res = []
    for L in [64,128,256,512,1024,4096,16384,65535]:
        mc = L - 2
        short, pay = encode_len_value(mc, 7)
        assert short == 7, f"L={L} mc={mc} short={short}"
        lit = b'\x41'
        tok = bytes([(0 << 6) | (0 << 5) | (0 << 3) | short])  # 0x07
        lens = pay
        dsyms = b''
        ds = L + 1
        blk = build_compressed_block(ds, lit, tok, lens, dsyms, modes=(0,0,0,0), bitstream=b'')
        stream = blk + b'\xFF'
        cap = ds
        na = naive_decode(stream, cap)
        ap = apple_decode(stream, cap)
        v = check_equal(ap, na, cap)
        # also big cap
        ap_big = apple_decode(stream, cap + 100)
        na_big = naive_decode(stream, cap + 100)
        v_big = check_equal(ap_big, na_big, cap+100)
        line = f"A L={L} ds={ds} tok={tok.hex()} lenpay={lens.hex()} len_c={len(lens)} blklen={len(blk)} cap={cap} apple_ret={ap['ret']} fnv={ap['fnv']} allA={ap['allA']} naive_ok={na.ok} reason={na.reason} verdict={v} | bigcap_ret={ap_big['ret']} big_verdict={v_big}"
        print(line)
        LOG.write(line + "\n")
        LOG.write(f"  stream={hexdump(stream)} fo+10={len(blk)}\n")
        res.append(line)
    return res

# ---------- (b) chained matches ----------
def build_chain(D, total=65536, variant="R0"):
    """variant R0: all rep0. ROT: cycle rep0..3. NEW4: first 4 new_dist d=1..4 then rep0."""
    assert total > 1
    rem = total - 1
    base = rem // D
    extra = rem % D
    lens_list = []
    toks = bytearray()
    dsyms = bytearray()
    # lengths per token
    Ms = []
    for i in range(D):
        Mi = base + (1 if i < extra else 0)
        Ms.append(Mi)
    for i, Mi in enumerate(Ms):
        mc = Mi - 2
        if variant == "NEW4" and i < 4:
            # new_dist token: lit0, new1, len5 escape
            short5, pay = encode_len_value(mc, 31)
            tok = (0 << 6) | (1 << 5) | short5
            toks.append(tok & 0xFF)
            lens_list.append(pay)
            # distance d = i+1 (1..4)
            d = i + 1
            sym = dist_symbol_for_d_small(d)
            assert sym is not None
            dsyms += sym
        elif variant == "ROT":
            rep = i % 4
            short3, pay = encode_len_value(mc, 7)
            tok = (0 << 6) | (0 << 5) | (rep << 3) | short3
            toks.append(tok & 0xFF)
            lens_list.append(pay)
        else:  # R0
            short3, pay = encode_len_value(mc, 7)
            tok = (0 << 6) | (0 << 5) | (0 << 3) | short3
            toks.append(tok & 0xFF)
            lens_list.append(pay)
    lens = b''.join(lens_list)
    lit = b'\x41'
    blk = build_compressed_block(total, lit, bytes(toks), lens, bytes(dsyms), modes=(0,0,0,0), bitstream=b'')
    return blk + b'\xFF', Ms, bytes(toks), lens, bytes(dsyms)

def test_b():
    print("=== B chained matches ===")
    res = []
    # all D 2..32 R0
    for D in list(range(2, 33)):
        stream, Ms, toks, lens, dsyms = build_chain(D, 65536, "R0")
        cap = 65536
        na = naive_decode(stream, cap)
        ap = apple_decode(stream, cap)
        v = check_equal(ap, na, cap)
        line = f"B D={D} R0 Ms0={Ms[0]} MsLast={Ms[-1]} tok_c={len(toks)} len_c={len(lens)} apple_ret={ap['ret']} fnv={ap['fnv']} allA={ap['allA']} naive_ok={na.ok} reason={na.reason} verdict={v}"
        print(line)
        LOG.write(line + "\n")
        res.append(line)
    # variants for selected D
    for D in [4, 8, 16, 32]:
        for var in ["ROT", "NEW4"]:
            stream, Ms, toks, lens, dsyms = build_chain(D, 65536, var)
            cap = 65536
            na = naive_decode(stream, cap)
            ap = apple_decode(stream, cap)
            v = check_equal(ap, na, cap)
            line = f"B D={D} {var} Ms0={Ms[0]} tok0={toks[0]:02x} dist_c={len(dsyms)} apple_ret={ap['ret']} fnv={ap['fnv']} naive_ok={na.ok} reason={na.reason} verdict={v}"
            print(line)
            LOG.write(line + "\n")
            res.append(line)
    return res

# ---------- (c) block-boundary spill ----------
def test_c():
    print("=== C block-boundary spill ===")
    res = []
    # C1: single-block overshoot by K (decoded_size smaller than produced)
    for K, N1 in [(1, 1024), (6, 1024), (16, 1024), (1, 64)]:
        # produce N1+K via 1 match: total = 1+L = N1+K => L = N1+K-1
        L = N1 + K - 1
        mc = L - 2
        short, pay = encode_len_value(mc, 7)
        lit = b'\x41'; tok = bytes([(0<<6)|(0<<5)|(0<<3)|short]); lens = pay
        blk = build_compressed_block(N1, lit, tok, lens, b'', modes=(0,0,0,0), bitstream=b'')
        stream = blk + b'\xFF'
        cap = N1 + K  # big enough to hold spill if accepted
        na = naive_decode(stream, cap)
        ap = apple_decode(stream, cap)
        v = check_equal(ap, na, cap)
        line = f"C overshoot K={K} N1={N1} L={L} ds={N1} cap={cap} apple_ret={ap['ret']} naive_ok={na.ok} reason={na.reason} verdict={v}"
        print(line); LOG.write(line+"\n")
        res.append(line)
        # also with following raw block (spill into next block)
        blk2 = build_raw_block(b'\x42' * 16)
        stream2 = blk + blk2 + b'\xFF'
        cap2 = N1 + 16 + K
        na2 = naive_decode(stream2, cap2)
        ap2 = apple_decode(stream2, cap2)
        v2 = check_equal(ap2, na2, cap2)
        line2 = f"C overshoot+next K={K} N1={N1} apple_ret={ap2['ret']} naive_ok={na2.ok} reason={na2.reason} verdict={v2}"
        print(line2); LOG.write(line2+"\n")
        res.append(line2)
    # C-valid control: exact (no spill) single + two-block
    L = 1023  # 1+1023=1024
    mc = L-2; short, pay = encode_len_value(mc, 7)
    blk_ok = build_compressed_block(1024, b'\x41', bytes([(0<<6)|(0<<5)|(0<<3)|short]), pay, b'', modes=(0,0,0,0))
    for name, stream, cap in [
        ("C-exact-single", blk_ok + b'\xFF', 1024),
        ("C-exact+raw16", blk_ok + build_raw_block(b'\x42'*16) + b'\xFF', 1040),
    ]:
        na = naive_decode(stream, cap)
        ap = apple_decode(stream, cap)
        v = check_equal(ap, na, cap)
        line = f"{name} apple_ret={ap['ret']} fnv={ap['fnv']} naive_ok={na.ok} reason={na.reason} verdict={v}"
        print(line); LOG.write(line+"\n")
        res.append(line)
    # C-undershoot (produce less than ds) — should REJECT C17-under
    # N1=1024, produce 1000 (L=999)
    L = 999; mc=L-2; short,pay=encode_len_value(mc,7)
    blk_under = build_compressed_block(1024, b'\x41', bytes([(0<<6)|(0<<5)|(0<<3)|short]), pay, b'', modes=(0,0,0,0))
    stream = blk_under + b'\xFF'
    na = naive_decode(stream, 1024); ap = apple_decode(stream, 1024)
    v = check_equal(ap, na, 1024)
    line = f"C undershoot produce1000 ds1024 apple_ret={ap['ret']} naive_ok={na.ok} reason={na.reason} verdict={v}"
    print(line); LOG.write(line+"\n"); res.append(line)
    return res

# ---------- (d) cross-block distance ----------
def test_d():
    print("=== D cross-block distance ===")
    res = []
    # D1: raw 1024xB + comp rep0 len64
    b1 = build_raw_block(b'\x42' * 1024)
    L=64; mc=L-2; short,pay=encode_len_value(mc,7)
    # block2: global offset 1024 !=0, no first-byte, lit0, tok1 rep0
    blk2 = build_compressed_block(64, b'', bytes([(0<<6)|(0<<5)|(0<<3)|short]), pay, b'', modes=(0,0,0,0))
    stream = b1 + blk2 + b'\xFF'
    cap = 1024+64
    na = naive_decode(stream, cap); ap = apple_decode(stream, cap)
    v = check_equal(ap, na, cap)
    # check tail bytes are B
    tail_ok = ap["out"][1024:] == b'\x42'*64 if ap["ret"]==cap else False
    line = f"D1 raw1024B + rep0-d1-L64 apple_ret={ap['ret']} tailB={tail_ok} naive_ok={na.ok} reason={na.reason} verdict={v}"
    print(line); LOG.write(line+"\n"); res.append(line)
    # D2: raw pattern + new_dist d8 L8 (non-overlap exact copy of last 8)
    pat = bytes([i % 256 for i in range(1024)])
    b1p = build_raw_block(pat)
    L=8; mc=L-2; short5,pay=encode_len_value(mc,31)  # new_dist escape31, mc=6 <31 => short=6 no pay
    tok_new = bytes([(0<<6)|(1<<5)|short5])
    dsym = dist_symbol_for_d_small(8)  # d8
    blk2b = build_compressed_block(8, b'', tok_new, pay, dsym, modes=(0,0,0,0))
    stream = b1p + blk2b + b'\xFF'
    cap = 1032
    na = naive_decode(stream, cap); ap = apple_decode(stream, cap)
    v = check_equal(ap, na, cap)
    exp = pat[-8:]
    got = ap["out"][1024:] if ap["ret"]==cap else b''
    line = f"D2 pat1024 + new-d8-L8 apple_ret={ap['ret']} exp={exp.hex()} got={got.hex()} match={exp==got} naive_ok={na.ok} reason={na.reason} verdict={v}"
    print(line); LOG.write(line+"\n"); res.append(line)
    # D3: raw pattern + new d8 L64 (overlap periodic)
    L=64; mc=L-2; short5,pay=encode_len_value(mc,31)
    tok_new = bytes([(0<<6)|(1<<5)|short5])
    blk2c = build_compressed_block(64, b'', tok_new, pay, dsym, modes=(0,0,0,0))
    stream = b1p + blk2c + b'\xFF'
    cap = 1088
    na = naive_decode(stream, cap); ap = apple_decode(stream, cap)
    v = check_equal(ap, na, cap)
    line = f"D3 pat1024 + new-d8-L64 apple_ret={ap['ret']} fnv={ap['fnv']} naive_ok={na.ok} nfnv={fnv1a_hex(na.out) if na.ok else '-'} verdict={v}"
    print(line); LOG.write(line+"\n"); res.append(line)
    # D4: comp 1024xC + rep0 (prev block compressed)
    Lc=1023; mcc=Lc-2; sh,payy=encode_len_value(mcc,7)
    blk1c = build_compressed_block(1024, b'\x43', bytes([(0<<6)|(0<<5)|(0<<3)|sh]), payy, b'', modes=(0,0,0,0))
    # blk2 rep0 L64 as D1
    L=64; mc=L-2; short,pay=encode_len_value(mc,7)
    blk2d = build_compressed_block(64, b'', bytes([(0<<6)|(0<<5)|(0<<3)|short]), pay, b'', modes=(0,0,0,0))
    stream = blk1c + blk2d + b'\xFF'
    cap = 1088
    na = naive_decode(stream, cap); ap = apple_decode(stream, cap)
    v = check_equal(ap, na, cap)
    tailC = ap["out"][1024:] == b'\x43'*64 if ap["ret"]==cap else False
    line = f"D4 comp1024C + rep0-d1-L64 apple_ret={ap['ret']} tailC={tailC} naive_ok={na.ok} reason={na.reason} verdict={v}"
    print(line); LOG.write(line+"\n"); res.append(line)
    # D5: invalid cross-block: distance beyond start (d > written). At block2 start written=16, use d beyond? With sb0 max d8, can't exceed 16. Use tiny b1=4 + d8 at start written=4 => d8>4 => C13.
    b1s = build_raw_block(b'\x44'*4)
    # blk2 new d8 L8, ds=8, written at token=4, d8>4 => C13
    L=8; mc=6; short5,pay=encode_len_value(mc,31)
    blk2e = build_compressed_block(8, b'', bytes([(0<<6)|(1<<5)|short5]), pay, dist_symbol_for_d_small(8), modes=(0,0,0,0))
    stream = b1s + blk2e + b'\xFF'
    cap = 12
    na = naive_decode(stream, cap); ap = apple_decode(stream, cap)
    v = check_equal(ap, na, cap)
    line = f"D5 tiny-raw4 + new-d8-L8 (d>written) apple_ret={ap['ret']} naive_ok={na.ok} reason={na.reason} verdict={v}"
    print(line); LOG.write(line+"\n"); res.append(line)
    return res

# ---------- (e) zero-length ----------
def test_e():
    print("=== E zero-length ===")
    res = []
    # E0 control: min-2 ACCEPT (match_code=0, no escape)
    # lit0, new0, rep0, len0 => tok 0x00, no length bytes, ds=1+2=3
    blk_min2 = build_compressed_block(3, b'\x41', b'\x00', b'', b'', modes=(0,0,0,0))
    stream = blk_min2 + b'\xFF'
    na = naive_decode(stream, 3); ap = apple_decode(stream, 3)
    v = check_equal(ap, na, 3)
    line = f"E0 min2-tok00 ds3 apple_ret={ap['ret']} out={ap['out'].hex() if ap['ret'] else '-'} naive_ok={na.ok} nout={na.out.hex() if na.ok else na.reason} verdict={v}"
    print(line); LOG.write(line+"\n"); res.append(line)
    # E1: overflow to zero: extra = 0xFFFFFFF7 (for escape7), ds=1 (C6 fail)
    extra = 0xFFFFFFF7
    lens = b'\xFF' + u32le(extra)
    blk = build_compressed_block(1, b'\x41', b'\x07', lens, b'', modes=(0,0,0,0))
    stream = blk + b'\xFF'
    na = naive_decode(stream, 1); ap = apple_decode(stream, 1)
    # naive will try huge match then C17-overshoot or C6? C6 fo(16)<ds(1) false => C6
    v = check_equal(ap, na, 1)
    line = f"E1 overflow-zero ds1 fo16 apple_ret={ap['ret']} naive_ok={na.ok} reason={na.reason} verdict={v}"
    print(line); LOG.write(line+"\n"); res.append(line)
    # E2: overflow with ds=17 (pass C6, huge match, exact cap 17)
    blk2 = build_compressed_block(17, b'\x41', b'\x07', lens, b'', modes=(0,0,0,0))
    stream2 = blk2 + b'\xFF'
    # naive with cap17 will attempt huge match, clamp? Our naive enforces block end => C17-match-overshoot (since huge >16). Actually our naive checks block end per byte, so will hit C17-overshoot after filling? Wait it checks if len(out)>=block_start+ds before append => after 17 bytes, next byte would overshoot => but match_len huge, after 16 match bytes (1+16=17) next iteration k=16 will see len==block_start+ds? No, we check at top of byte loop: if len>=block_start+ds => C17-overshoot. At k=16 (17th match byte, total would be 18), len==17==block_start+ds => overshoot => reject. So naive REJECT.
    na2 = naive_decode(stream2, 17); ap2 = apple_decode(stream2, 17)
    v2 = check_equal(ap2, na2, 17)
    line = f"E2 overflow-huge ds17 cap17 apple_ret={ap2['ret']} naive_ok={na2.ok} reason={na2.reason} verdict={v2}"
    print(line); LOG.write(line+"\n"); res.append(line)
    # E2b: same stream, big cap 4096 (if Apple clamps to cap, ret=cap? or 0?)
    na2b = naive_decode(stream2, 4096); ap2b = apple_decode(stream2, 4096)
    v2b = check_equal(ap2b, na2b, 4096)
    line = f"E2b overflow-huge ds17 cap4096 apple_ret={ap2b['ret']} naive_ok={na2b.ok} reason={na2b.reason} verdict={v2b}"
    print(line); LOG.write(line+"\n"); res.append(line)
    # E3: token_count=0 (C8) — nearest to "no match" (not zero-len but boundary)
    # build manually: flags0, tok0, len0, lit1, dist0, byte_region 1B lit, bo=10, fo=10, ds=1? fo10<ds1 false C6. Need ds>10, e.g., ds=11 with lit1 but no tokens => C8 first? C8 tok==0 => reject before replay. Use ds=11.
    hdr = b'\x01' + u32le(11) + u16le(10) + u16le(10)
    footer = u16le(0) + u16le(0) + u16le(0) + u16le(1) + u16le(0)
    blk3 = hdr + b'\x41' + footer
    stream3 = blk3 + b'\xFF'
    na3 = naive_decode(stream3, 11); ap3 = apple_decode(stream3, 11)
    v3 = check_equal(ap3, na3, 11)
    line = f"E3 tok0 ds11 apple_ret={ap3['ret']} naive_ok={na3.ok} reason={na3.reason} verdict={v3}"
    print(line); LOG.write(line+"\n"); res.append(line)
    # E4: S3.13 27B control (16M run) — longest known ACCEPT
    s313 = bytes.fromhex("01 00 00 00 01 10 00 10 00 41 07 ff f6 ff ff 00 09 00 01 00 05 00 01 00 00 00 ff".replace(" ",""))
    # fix: actual S3.13 hex: 01 00 00 00 01 10 00 10 00 41 07 ff f6 ff ff 00 09 00 01 00 05 00 01 00 00 00 ff
    # above has ds bytes 00 00 00 01? Wait decoded_size 16777216 = 0x01000000 => le 00 00 00 01. Yes.
    # flags 0x0009? Our builder uses RAW flags0, but S3.13 uses REPEAT flags 0x0009. Naive supports REPEAT? Yes (ml==1 etc). Test naive on S3.13.
    na4 = naive_decode(s313, 16777216); ap4 = apple_decode(s313, 16777216)
    v4 = check_equal(ap4, na4, 16777216)
    line = f"E4 S3.13-16M apple_ret={ap4['ret']} fnv={ap4['fnv']} allA={ap4['allA']} naive_ok={na4.ok} reason={na4.reason} verdict={v4}"
    print(line); LOG.write(line+"\n"); res.append(line)
    return res

if __name__ == "__main__":
    all_lines = []
    all_lines += test_a()
    all_lines += test_b()
    all_lines += test_c()
    all_lines += test_d()
    all_lines += test_e()
    open(os.path.join(HERE, "verdicts.log"), "w").write("\n".join(all_lines) + "\n")
    print(f"wrote {len(all_lines)} verdicts")
    LOG.close()
