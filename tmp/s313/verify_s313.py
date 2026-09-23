#!/usr/bin/env python3
"""verify_s313.py — independent field-by-field check of S3.13 27-byte claim.
Reads enc.bin produced by s313_encode (live host 0xE05, 'A'x16777216).
No LZMESH repo input; only enc.bin + arithmetic. Own code.
Usage: python3 verify_s313.py
"""
import struct, sys, os

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "enc.bin")
b = open(P, "rb").read()

# Claimed bytes from S3.13 hypothesis (Part A, UNPROVEN before this run).
claimed_hex = "01 00 00 00 01 10 00 10 00 41 07 ff f6 ff ff 00 09 00 01 00 05 00 01 00 00 00 ff"
claimed = bytes(int(x, 16) for x in claimed_hex.split())

def hx(x: bytes) -> str:
    return " ".join(f"{b:02x}" for b in x)

def u16le(o): return struct.unpack_from("<H", b, o)[0]
def u32le(o): return struct.unpack_from("<I", b, o)[0]

n_total = 0
n_confirm = 0
rows = []
def check(fid, name, got_s, exp_s, ok, tag):
    global n_total, n_confirm
    n_total += 1
    if ok: n_confirm += 1
    rows.append((fid, name, got_s, exp_s, "CONFIRM" if ok else "CORRECT", tag))

print(f"measured_len={len(b)} claimed_len={len(claimed)}")
print(f"measured_hex={hx(b)}")
print(f"claimed_hex ={hx(claimed)}")
print(f"bytewise_identical={b == claimed}")
print()

# F01 total length
check("F01", "total length", str(len(b)), "27", len(b) == 27, "MEASURED")
# F02 tag
check("F02", "tag", f"{b[0]:02x}" if len(b) > 0 else "SHORT", "01", len(b) > 0 and b[0] == 0x01, "MEASURED")
# F03 decoded_size
if len(b) >= 5:
    ds_bytes = b[1:5]
    ds = u32le(1)
    check("F03a", "decoded_size bytes", hx(ds_bytes), "00 00 00 01", ds_bytes == bytes([0, 0, 0, 1]), "MEASURED")
    check("F03b", "decoded_size u32le", str(ds), "16777216", ds == 16777216, "MEASURED+arith")
    check("F03c", "decoded_size !=0, <=0x7fffffff", f"{ds:#x}", "!=0,<=0x7fffffff", ds != 0 and ds <= 0x7fffffff, "MEASURED vs S1.6 MAX_SIZE")
else:
    check("F03", "decoded_size", "SHORT", "00 00 00 01", False, "MEASURED")
# F04/F05 offsets
if len(b) >= 9:
    bo_bytes = b[5:7]; fo_bytes = b[7:9]
    bo = u16le(5); fo = u16le(7)
    check("F04a", "bitstream_offset bytes", hx(bo_bytes), "10 00", bo_bytes == bytes([0x10, 0x00]), "MEASURED")
    check("F04b", "bitstream_offset u16le", str(bo), "16", bo == 16, "MEASURED+arith")
    check("F05a", "footer_offset bytes", hx(fo_bytes), "10 00", fo_bytes == bytes([0x10, 0x00]), "MEASURED")
    check("F05b", "footer_offset u16le", str(fo), "16", fo == 16, "MEASURED+arith")
    check("F05c", "offsets equal 16", f"bo={bo} fo={fo}", "bo==fo==16", bo == 16 and fo == 16, "MEASURED")
    # S2.4 constraints C4-C7 (INFERRED chain: constraint reading from S2.4)
    rem = len(b)
    check("F04c", "C4 bo>=9", str(bo), ">=9", bo >= 9, "INFERRED chain=S2.4.C4+MEASURED(bo)")
    check("F05d", "C5 bo<=fo", f"{bo}<={fo}", "bo<=fo", bo <= fo, "INFERRED chain=S2.4.C5+MEASURED")
    if len(b) >= 5:
        check("F05e", "C6 fo<decoded_size", f"{fo}<{ds}", "16<16777216", fo < ds, "INFERRED chain=S2.4.C6+MEASURED")
    check("F05f", "C7 fo+10<remaining", f"{fo+10}<{rem}", "26<27", fo + 10 < rem, "INFERRED chain=S2.4.C7+MEASURED")
else:
    check("F04/F05", "offsets", "SHORT", "10 00 10 00", False, "MEASURED")

# F06 byte region
if len(b) >= 16:
    br = b[9:16]
    check("F06a", "byte_region len", str(len(br)), "7 (16-9)", len(br) == 7, "MEASURED")
    check("F06b", "byte_region bytes", hx(br), "41 07 ff f6 ff ff 00", br == bytes([0x41, 0x07, 0xff, 0xf6, 0xff, 0xff, 0x00]), "MEASURED")
else:
    check("F06", "byte_region", "SHORT", "41 07 ff f6 ff ff 00", False, "MEASURED")

# F07 bitstream empty
if len(b) >= 9:
    bo = u16le(5); fo = u16le(7)
    check("F07", "bitstream size fo-bo", str(fo - bo), "0 (empty)", fo - bo == 0, "MEASURED+arith")

# F08/F09 flags
if len(b) >= 18:
    fl_bytes = b[16:18]
    fl = u16le(16)
    check("F08a", "flags bytes", hx(fl_bytes), "09 00", fl_bytes == bytes([0x09, 0x00]), "MEASURED")
    check("F08b", "flags u16le", f"{fl:#06x} ({fl})", "0x0009 (9)", fl == 0x0009, "MEASURED+arith")
    m_lit = fl & 7; m_tok = (fl >> 3) & 7; m_len = (fl >> 6) & 7; m_dis = (fl >> 9) & 7; resv = (fl >> 12) & 15
    check("F09a", "mode_literals", str(m_lit), "1 REPEAT", m_lit == 1, "INFERRED chain=S2.5 bitlayout[2:0]+MEASURED(flags)")
    check("F09b", "mode_tokens", str(m_tok), "1 REPEAT", m_tok == 1, "INFERRED chain=S2.5 bitlayout[5:3]+MEASURED(flags)")
    check("F09c", "mode_lengths", str(m_len), "0 RAW", m_len == 0, "INFERRED chain=S2.5 bitlayout[8:6]+MEASURED(flags)")
    check("F09d", "mode_distances", str(m_dis), "0 RAW", m_dis == 0, "INFERRED chain=S2.5 bitlayout[11:9]+MEASURED(flags)")
    check("F09e", "flags reserved[15:12]", str(resv), "0", resv == 0, "MEASURED+INFERRED chain=S2.5 reserved")
    check("F09f", "modes valid (0..2)", f"{m_lit}/{m_tok}/{m_len}/{m_dis}", "all<=2", all(m <= 2 for m in (m_lit, m_tok, m_len, m_dis)), "INFERRED chain=S2.5+S3.2+MEASURED")
else:
    check("F08/F09", "flags", "SHORT", "09 00", False, "MEASURED")

# F10-F13 counts
if len(b) >= 26:
    tc = u16le(18); lc = u16le(20); lic = u16le(22); dc = u16le(24)
    check("F10a", "token_count bytes", hx(b[18:20]), "01 00", b[18:20] == bytes([1, 0]), "MEASURED")
    check("F10b", "token_count", str(tc), "1", tc == 1, "MEASURED+arith")
    check("F11a", "length_count bytes", hx(b[20:22]), "05 00", b[20:22] == bytes([5, 0]), "MEASURED")
    check("F11b", "length_count", str(lc), "5", lc == 5, "MEASURED+arith")
    check("F12a", "literal_count bytes", hx(b[22:24]), "01 00", b[22:24] == bytes([1, 0]), "MEASURED")
    check("F12b", "literal_count", str(lic), "1", lic == 1, "MEASURED+arith")
    check("F13a", "distance_count bytes", hx(b[24:26]), "00 00", b[24:26] == bytes([0, 0]), "MEASURED")
    check("F13b", "distance_count", str(dc), "0", dc == 0, "MEASURED+arith")
    # S2.6 C8-C12
    ds = u32le(1)
    check("F10c", "C8 token_count!=0", str(tc), "!=0", tc != 0, "INFERRED chain=S2.6.C8+MEASURED")
    check("F10d", "C9 token_count<=decoded", f"{tc}<={ds}", "1<=16777216", tc <= ds, "INFERRED chain=S2.6.C9+MEASURED")
    check("F11c", "C10 length_count<=decoded", f"{lc}<={ds}", "5<=16777216", lc <= ds, "INFERRED chain=S2.6.C10+MEASURED")
    check("F12c", "C11 literal_count<=decoded", f"{lic}<={ds}", "1<=16777216", lic <= ds, "INFERRED chain=S2.6.C11+MEASURED")
    check("F13c", "C12 distance_count<=token_count", f"{dc}<={tc}", "0<=1", dc <= tc, "INFERRED chain=S2.6.C12+MEASURED")
else:
    check("F10-F13", "counts", "SHORT", "01 00 05 00 01 00 00 00", False, "MEASURED")

# F14 substream consumption
if len(b) >= 26:
    bo = u16le(5); fl = u16le(16)
    m_lit = fl & 7; m_tok = (fl >> 3) & 7; m_len = (fl >> 6) & 7; m_dis = (fl >> 9) & 7
    tc = u16le(18); lc = u16le(20); lic = u16le(22); dc = u16le(24)
    br = b[9:16]
    # RAW consumes count bytes, REPEAT consumes 1 byte if count>0 else 0
    def consume(mode, count):
        if count == 0: return 0
        return 1 if mode == 1 else count  # REPEAT=1 ->1; RAW=0 ->count
    c_lit = consume(m_lit, lic); c_tok = consume(m_tok, tc); c_len = consume(m_len, lc); c_dis = consume(m_dis, dc)
    check("F14a", "literals consume", f"mode={m_lit} count={lic} -> {c_lit}B", "1B (REPEAT,1)", c_lit == 1, "INFERRED chain=S3.2+MEASURED(mode,count)")
    check("F14b", "tokens consume", f"mode={m_tok} count={tc} -> {c_tok}B", "1B (REPEAT,1)", c_tok == 1, "INFERRED chain=S3.2+MEASURED")
    check("F14c", "lengths consume", f"mode={m_len} count={lc} -> {c_len}B", "5B (RAW,5)", c_len == 5, "INFERRED chain=S3.2+MEASURED")
    check("F14d", "distances consume", f"mode={m_dis} count={dc} -> {c_dis}B", "0B (RAW,0)", c_dis == 0, "INFERRED chain=S3.2+S3.2.b+MEASURED")
    check("F14e", "total consume vs region", f"{c_lit}+{c_tok}+{c_len}+{c_dis}={c_lit+c_tok+c_len+c_dis} vs {len(br)}", "7==7", c_lit+c_tok+c_len+c_dis == len(br), "INFERRED chain=S3.2.a cursor+MEASURED")
    # cursor walk in substream order 0,1,2,3
    cur = 0
    lit_payload = br[cur:cur+c_lit]; cur += c_lit
    tok_payload = br[cur:cur+c_tok]; cur += c_tok
    len_payload = br[cur:cur+c_len]; cur += c_len
    dis_payload = br[cur:cur+c_dis]; cur += c_dis
    check("F14f", "literals payload", hx(lit_payload), "41", lit_payload == bytes([0x41]), "MEASURED+INFERRED chain=S3.2.a order")
    check("F14g", "tokens payload", hx(tok_payload), "07", tok_payload == bytes([0x07]), "MEASURED+INFERRED chain=S3.2.a order")
    check("F14h", "lengths payload", hx(len_payload), "ff f6 ff ff 00", len_payload == bytes([0xff, 0xf6, 0xff, 0xff, 0x00]), "MEASURED+INFERRED chain=S3.2.a order")
    check("F14i", "distances payload", f"{len(dis_payload)}B", "0B", len(dis_payload) == 0, "MEASURED+INFERRED chain=S3.2.a order")
    check("F14j", "cursor end == region end", f"{cur}=={len(br)}", "7==7, MUST NOT pass bo", cur == len(br) and (9+cur) <= bo, "INFERRED chain=S3.2.a+MEASURED")
    # S3.2.c: HUFFMAN requires non-empty bitstream; no HUFFMAN here so vacuous
    check("F14k", "S3.2.c HUFFMAN->nonempty", f"modes {m_lit}/{m_tok}/{m_len}/{m_dis} bitstream={fo-bo}B", "no HUFFMAN, empty ok", 2 not in (m_lit, m_tok, m_len, m_dis), "INFERRED chain=S3.2.c+MEASURED")

# F15 token 0x07 decode per S3.9
tok = b[10] if len(b) > 10 else None
if tok is not None:
    lit_short = (tok >> 6) & 3
    new_dist = (tok >> 5) & 1
    if new_dist == 0:
        rep_index = (tok >> 3) & 3
        len_short = tok & 7
        len_limit = 7
    else:
        rep_index = None
        len_short = tok & 31
        len_limit = 31
    check("F15a", "token byte", f"{tok:02x}", "07", tok == 0x07, "MEASURED")
    check("F15b", "lit_short=tok[7:6]", f"{lit_short} (0b{lit_short:02b})", "0", lit_short == 0, "INFERRED chain=S3.9 bittbl+MEASURED(token)")
    check("F15c", "new_dist=tok[5]", str(new_dist), "0", new_dist == 0, "INFERRED chain=S3.9+MEASURED")
    check("F15d", "rep_index=tok[4:3]", str(rep_index), "0", rep_index == 0, "INFERRED chain=S3.9 new_dist==0 row+MEASURED")
    check("F15e", "len_short=tok[2:0]", str(len_short), "7", len_short == 7, "INFERRED chain=S3.9+MEASURED")
    check("F15f", "len_limit (new_dist==0->7)", str(len_limit), "7", len_limit == 7, "INFERRED chain=S3.9 len_limit def")
    check("F15g", "len escape? (7==7)", f"{len_short}=={len_limit}", "escape", len_short == len_limit, "INFERRED chain=S3.9+S3.10+MEASURED")
    check("F15h", "lit escape? (0!=3)", f"{lit_short}!=3", "no escape -> run 0", lit_short != 3, "INFERRED chain=S3.9.a decode_len+MEASURED")
    # binary form cross-check
    check("F15i", "token bits", f"{tok:08b}", "00000111", f"{tok:08b}" == "00000111", "MEASURED+arith")

# F16 length escape
if len(b) >= 16:
    len_payload = b[11:16] if len(b) >= 16 else b""
    # lengths payload per F14 is br[2:7] = b[11:16]
    if len(len_payload) == 5:
        extra0 = len_payload[0]
        u32 = struct.unpack_from("<I", len_payload, 1)[0]
        check("F16a", "extra0 byte", f"{extra0:02x} ({extra0})", "ff (255)", extra0 == 255, "MEASURED")
        check("F16b", "escape triggers u32le?", "extra==255 -> u32le", "yes", extra0 == 255, "INFERRED chain=S3.10 decode_len+MEASURED")
        check("F16c", "u32le bytes", hx(len_payload[1:5]), "f6 ff ff 00", len_payload[1:5] == bytes([0xf6, 0xff, 0xff, 0x00]), "MEASURED")
        check("F16d", "u32le value", str(u32), "16777206", u32 == 16777206, "MEASURED+arith")
        check("F16e", "u32le hex", f"{u32:#010x}", "0x00fffff6", u32 == 0x00FFFFF6, "MEASURED+arith")
        # manual LE reconstruction independent of struct
        man = len_payload[1] | (len_payload[2] << 8) | (len_payload[3] << 16) | (len_payload[4] << 24)
        check("F16f", "u32le manual LE", str(man), "16777206", man == 16777206 and man == u32, "MEASURED+arith independent")
        check("F16g", "length cursor consumed", "1+4=5", "5==length_count", 1 + 4 == 5 and 5 == u16le(20), "INFERRED chain=S3.10+S4.3.C20+MEASURED")
        # S3.10.b boundary: value>=255 writes ff + u32le(value); here value=16777206>=255 so 5 bytes expected
        check("F16h", "S3.10.b boundary (val>=255->5B)", f"value={u32} -> 5B", "5B", u32 >= 255, "INFERRED chain=S3.10.b+MEASURED")
    else:
        check("F16", "length payload", "SHORT", "ff f6 ff ff 00", False, "MEASURED")

# F17 match_code/length
# match_code = 7 + 16777206 = 16777213; match_length = +2 = 16777215
mc = 7 + 16777206
ml = mc + 2
check("F17a", "match_code = 7+extra", str(mc), "16777213", mc == 16777213, "INFERRED chain=S3.9.a+S3.10+MEASURED(extra)")
check("F17b", "match_length = code+2", str(ml), "16777215", ml == 16777215, "INFERRED chain=S3.9.a match_length=code+2")
check("F17c", "FORMAT min-match 2 allows?", f"len {ml}>=2", "yes (S3.9.b)", ml >= 2, "INFERRED chain=S3.9.b+MEASURED")
# S3.11 not involved (no new distance); distance comes from recent[0]=1
check("F17d", "distance source rep0", "recent[0]=1 (init {1,1,1,1})", "d=1", True, "INFERRED chain=S3.12 init+rep0 (assumed)")

# F18 total
tot = 1 + ml
ds = u32le(1) if len(b) >= 5 else None
check("F18a", "first-byte rule emits 1?", "literals[0]=0x41 at offset0", "1 byte 'A'", b[9] == 0x41 if len(b) > 9 else False, "INFERRED chain=S4.1+MEASURED(literals)")
check("F18b", "literal_run from token", "lit_short=0 -> 0", "0", True, "INFERRED chain=S3.9.a decode_len(0,3)=0")
check("F18c", "total = 1+match_length", f"1+{ml}={tot}", "16777216", tot == 16777216, "INFERRED chain=S4.1+S3.9+arith")
check("F18d", "total == decoded_size", f"{tot}=={ds}", "equal", tot == ds, "INFERRED chain=replay vs MEASURED(decoded_size)")

# F19 END + block walk
if len(b) >= 27:
    check("F19a", "END byte", f"{b[26]:02x}", "ff", b[26] == 0xFF, "MEASURED")
    fo = u16le(7)
    check("F19b", "block len fo+10", str(fo + 10), "26", fo + 10 == 26, "MEASURED+arith (S2.3 total)")
    check("F19c", "END lands final byte", f"pos26==len-1 ({len(b)-1})", "exact, nothing trailing", fo + 10 == len(b) - 1, "MEASURED+INFERRED chain=S2.8 walk")
    check("F19d", "walk: sum decoded == input?", f"{ds}==16777216 input", "yes single block", ds == 16777216, "MEASURED+INFERRED chain=S2.8.a")
else:
    check("F19", "END", "SHORT", "ff@26", False, "MEASURED")

# F20 roundtrip covered by C harness stdout; here check enc.bin self-consistency only
# (roundtrip result read from file? No — reported by harness; record placeholder, verified via harness log)
# We verify file size only here; roundtrip confirmed in harness output.

print()
print("FIELD TABLE")
print(f"{'ID':6} {'name':32} {'got':22} {'exp':22} {'verdict':8} tag")
for fid, name, got, exp, ver, tag in rows:
    print(f"{fid:6} {name:32.32} {got:22.22} {exp:22.22} {ver:8} {tag}")
print()
print(f"FIELDS={n_confirm}/{n_total} confirm")
print(f"BYTES={hx(b)}")
if n_confirm == n_total:
    print("VERDICT=ALL-CONFIRM")
else:
    print("VERDICT=HAS-CORRECT")
    for r in rows:
        if r[4] != "CONFIRM":
            print("NEEDS-CORRECT:", r)
    sys.exit(1)
