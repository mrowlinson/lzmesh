"""check_link — verify 2nd-match source/dest bytes + distance."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw5")
import c5lib as C
orig = C.gen_sea(C.ORIG)
alt = C.gen_sea(C.ALT)
# U4 P1994 S47: island 1994..2040, island_end 2041
P, S = 1994, 47
buf = C.base_input(P, S)
# from replay: tok0 lit1998 m42 -> off 2041; tok1 lit1401 -> match at 3442 len3 dist?
off_match = 1 + 1998 + 42 + 1401
print("match_at", off_match, "expect 3442")
# distance from dist_sym 0x31 + suffix low6 of 0x62
sym = 0x31
sb = sym >> 3
low3 = sym & 7
suf = 0x62 & 0x3F
dist = (8 << sb) + low3 + 8*suf - 7
print(f"sym=0x{sym:02x} sb={sb} low3={low3} suf={suf} dist={dist}")
src = off_match - dist
print("src", src, "expect ~2664")
print("dest3", buf[off_match:off_match+3].hex(" "), "src3", buf[src:src+3].hex(" "), "eq", buf[off_match:off_match+3] == buf[src:src+3])
print("orig src3", orig[src:src+3].hex(" "), "alt src3", alt[src:src+3].hex(" "))
print("orig dest3", orig[off_match:off_match+3].hex(" "), "alt dest3", alt[off_match:off_match+3].hex(" "))
# poison windows vs src
print("src in 2657..2673?", 2657 <= src <= 2673, 2657 <= src+2 <= 2673)
print("src in 2657..2664?", 2657 <= src <= 2664)
# check S41 P2000 same suffix/match candidate
P2, S2 = 2000, 41
buf2 = C.base_input(P2, S2)
print("S41 island_end", P2+S2, "S47 island_end", P+S)
print("suffix same?", buf[2041:] == buf2[2041:])
print("S41 dest3", buf2[off_match:off_match+3].hex(" "), "src3", buf2[src:src+3].hex(" "), "eq", buf2[off_match:off_match+3] == buf2[src:src+3])
# scan: any other len>=3 matches with dest in 3400..3500 src in 2650..2680?
