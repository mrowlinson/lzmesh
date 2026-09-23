import struct, collections
SD = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/simdyn"
post = open(SD + "/scratch-post-r16.bin", "rb").read()

def lut_runs(off, n):
    v = list(struct.unpack_from('<%dH' % n, post, off))
    runs = []
    cur, cnt = v[0], 1
    for x in v[1:]:
        if x == cur:
            cnt += 1
        else:
            runs.append(cnt)
            cur, cnt = x, 1
    runs.append(cnt)
    hist = collections.Counter(runs)
    pow2 = all((r & (r - 1)) == 0 for r in runs)
    nib = sorted(set(x & 0xF for x in v))
    lo8 = sorted(set(x & 0xFF for x in v))
    return pow2, nib, hist.most_common(10), len(set(v)), v[:8]

for off, n in [(0, 256), (0, 512), (0, 1024), (0, 2048), (512, 512), (1024, 1024), (2048, 1024), (4096, 1024), (8192, 1024), (16384, 512), (18512, 256)]:
    try:
        p, nib, hist, uniq, head = lut_runs(off, n)
        print(f"LUT off={off} n={n} pow2runs={p} nibbles={nib} uniq={uniq} hist={hist} head={[hex(x) for x in head]}")
    except Exception as e:
        print(f"LUT off={off} n={n} ERR {e}")

# u32 view at start: base/offset-like?
v32 = list(struct.unpack_from('<16I', post, 0))
print(f"u32[0:16]={v32}")
v32b = list(struct.unpack_from('<16I', post, 18512))
print(f"u32[18512:18576]={v32b}")
# hexdump first 64 and 18512 64
print(f"hex0={post[0:64].hex(' ')}")
print(f"hex18512={post[18512:18512+64].hex(' ')}")
print(f"hex17472={post[17472:17472+32].hex(' ')} gap? should be A5")
