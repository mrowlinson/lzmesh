import struct, collections
from fractions import Fraction
SD = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/simdyn"
post = open(SD + "/scratch-post-r16.bin", "rb").read()
r = post[18512:19024]
print(f"r512 len={len(r)}")
h = collections.Counter(r)
print(f"byte_hist={sorted(h.items())}")
print(f"min={min(r)} max={max(r)}")
# Kraft over first 256 as lengths?
for name, lens in [("first256", list(r[:256])), ("last256", list(r[256:])), ("all512", list(r))]:
    try:
        s = sum(Fraction(1, 1 << L) for L in lens if L)
        print(f"Kraft {name}: sum={s} float={float(s)} nonzero={sum(1 for L in lens if L)} max={max(lens)}")
    except Exception as e:
        print(f"Kraft {name} ERR {e}")
# print first 64 as ints
print(f"r0_64={list(r[:64])}")
print(f"r256_320={list(r[256:320])}")
# check if r is two identical halves? or distinct?
print(f"halves_equal={r[:256] == r[256:]}")
# u16 view of r512
v = list(struct.unpack_from('<256H', post, 18512))
print(f"u16 head={v[:16]}")
# scan post u32 for bucket-like (pow2 deltas, nondecreasing) in 0-17471
u = list(struct.unpack_from('<%dI' % (17472 // 4), post, 0))
def is_pow2(d):
    return d > 0 and (d & (d - 1)) == 0
# find longest run of pow2 deltas
best, cur, start, best_start = 0, 0, 0, 0
for i in range(len(u) - 1):
    d = (u[i + 1] - u[i]) & 0xFFFFFFFF
    if d > 0 and d < 0x80000000 and is_pow2(d):
        if cur == 0:
            start = i
        cur += 1
    else:
        if cur > best:
            best, best_start = cur, start
        cur = 0
print(f"u32_pow2delta_bestrun={best} at_idx={best_start} vals={u[best_start:best_start+6] if best else []}")
# check monotonic CDF-like in u16 over 18512? 
w = list(struct.unpack_from('<256H', post, 18512))
mono = all(w[i] <= w[i+1] for i in range(len(w)-1))
print(f"r512_u16_mono={mono} last={w[-1]}")
# check 0-17471 as bytes: are they all <16? (rand16 symbols?)
b0 = post[0:17472]
hb = collections.Counter(b0)
print(f"b0_hist_top20={hb.most_common(20)}")
print(f"b0_min={min(b0)} b0_max={max(b0)}")
