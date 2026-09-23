"""check_3mer — inspect src/dest neighborhoods, hash widths."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw5")
import c5lib as C
orig = C.gen_sea(C.ORIG)
buf = C.base_input(1994, 47)
src, dst = 2664, 3442
print("src-8..+12:", buf[src-8:src+12].hex(" "))
print("dst-8..+12:", buf[dst-8:dst+12].hex(" "))
# longest match at dst from src?
l = 0
while dst+l < len(buf) and src+l < len(buf) and buf[dst+l] == buf[src+l]:
    l += 1
print("matchlen src->dst:", l)
# check 8-mer at dst elsewhere?
# check 4-mer 45 c3 66 ?? occurrences
needle3 = buf[dst:dst+3]
print("needle3:", needle3.hex(" "))
# count occurrences in 0..8192
cnt = 0
pos = []
for i in range(0, 8192-3):
    if buf[i:i+3] == needle3:
        cnt += 1
        pos.append(i)
print("3mer count:", cnt, "pos:", pos[:20])
# 4mer
needle4 = buf[dst:dst+4]
cnt4 = sum(1 for i in range(8192-4) if buf[i:i+4] == needle4)
print("needle4:", needle4.hex(" "), "count:", cnt4)
# 8mer at dst
needle8 = buf[dst:dst+8]
cnt8 = sum(1 for i in range(8192-8) if buf[i:i+8] == needle8)
print("needle8:", needle8.hex(" "), "count:", cnt8)
# what about src 8mer?
s8 = buf[src:src+8]
print("src8:", s8.hex(" "), "dst8:", needle8.hex(" "))
# alt bytes at src/dst
alt = C.gen_sea(C.ALT)
print("alt src8:", alt[src:src+8].hex(" "), "alt dst8:", alt[dst:dst+8].hex(" "))
