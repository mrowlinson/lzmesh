#!/usr/bin/env python3
# o7.py — Q7 fresh oracle harness (zero prior-rig reads).
# dlopen /usr/lib/libcompression.dylib, selectors {0xE00..} as algorithm
# ids, NULL scratch. ENC mints, DEC verdicts. Container walk per S2.3/S2.5.
import ctypes, os, sys

SEL = {'e00': 0xE00, 'e01': 0xE01, 'e05': 0xE05, 'e09': 0xE09}

_lib = ctypes.CDLL('/usr/lib/libcompression.dylib')

def _bind(name):
    try:
        fn = getattr(_lib, name)
    except AttributeError:
        return None
    fn.argtypes = [ctypes.c_char_p, ctypes.c_size_t,
                   ctypes.c_char_p, ctypes.c_size_t,
                   ctypes.c_void_p, ctypes.c_int]
    fn.restype = ctypes.c_size_t
    return fn

_enc = _bind('msh_encode_buffer') or _bind('compression_encode_buffer')
_dec = _bind('msh_decode_buffer') or _bind('compression_decode_buffer')
ENCNAME = 'msh_encode_buffer' if _bind('msh_encode_buffer') else 'compression_encode_buffer'
DECNAME = 'msh_decode_buffer' if _bind('msh_decode_buffer') else 'compression_decode_buffer'
if _enc is None or _dec is None:
    raise SystemExit('no enc/dec symbols found')

def enc(src: bytes, sel: int, cap_extra=4096) -> bytes:
    dst = ctypes.create_string_buffer(len(src) + cap_extra)
    rc = _enc(dst, len(dst), src, len(src), None, sel)
    return bytes(dst.raw[:rc])

def dec(blob: bytes, sel: int, cap: int) -> bytes:
    dst = ctypes.create_string_buffer(cap)
    rc = _dec(dst, cap, blob, len(blob), None, sel)
    return bytes(dst.raw[:rc])

def walk(blob: bytes):
    """Container walk -> (blocks, end_ok). Each block: dict(tag,ds,bo,fo,
    modes,tokc,lenc,litc,distc,m1..m4,off,blen)."""
    blocks, pos, end_ok = [], 0, False
    n = len(blob)
    while pos < n:
        tag = blob[pos]
        if tag == 0xFF:
            end_ok = True
            pos += 1
            break
        if tag == 0x00:
            if pos + 5 > n:
                break
            ds = int.from_bytes(blob[pos+1:pos+5], 'little')
            blocks.append(dict(tag=0, ds=ds, off=pos, blen=5+ds))
            pos += 5 + ds
        elif tag == 0x01:
            if pos + 9 > n:
                break
            ds = int.from_bytes(blob[pos+1:pos+5], 'little')
            bo = int.from_bytes(blob[pos+5:pos+7], 'little')
            fo = int.from_bytes(blob[pos+7:pos+9], 'little')
            blen = fo + 10
            b = dict(tag=1, ds=ds, bo=bo, fo=fo, off=pos, blen=blen)
            fpos = pos + fo
            if fpos + 10 <= n:
                f = blob[fpos:fpos+10]
                modes = int.from_bytes(f[0:2], 'little')
                b.update(dict(modes=modes,
                              tokc=int.from_bytes(f[2:4], 'little'),
                              lenc=int.from_bytes(f[4:6], 'little'),
                              litc=int.from_bytes(f[6:8], 'little'),
                              distc=int.from_bytes(f[8:10], 'little'),
                              m1=modes & 7, m2=(modes >> 3) & 7,
                              m3=(modes >> 6) & 7, m4=(modes >> 9) & 7))
            blocks.append(b)
            pos += blen
        else:
            blocks.append(dict(tag=tag, off=pos, blen=0))
            break
    return blocks, end_ok, pos

def shape1(blob: bytes):
    """One-line shape for single-COMP blobs: (tag,ds,bo,fo,modes,tc,lc,lic,dc,len)."""
    blocks, end_ok, _ = walk(blob)
    if len(blocks) == 1 and blocks[0]['tag'] == 1:
        b = blocks[0]
        return 'COMP ds=%d bo=%d fo=%d m=%04x tc=%d lc=%d lic=%d dc=%d len=%d end=%s' % (
            b['ds'], b['bo'], b['fo'], b.get('modes', -1), b.get('tokc', -1),
            b.get('lenc', -1), b.get('litc', -1), b.get('distc', -1),
            len(blob), end_ok)
    if len(blocks) == 1 and blocks[0]['tag'] == 0:
        return 'RAW ds=%d len=%d end=%s' % (blocks[0]['ds'], len(blob), end_ok)
    return 'MULTI nblk=%d end=%s lens=%s' % (
        len(blocks), end_ok, [b.get('blen') for b in blocks])

def rt(blob: bytes, src: bytes, sel: int):
    """Round-trip check -> (ok, out). cap = ds-sum + 64 (S1.8 walk sizer)."""
    blocks, _, _ = walk(blob)
    ds = sum(b.get('ds', 0) for b in blocks if b['tag'] in (0, 1))
    cap = max(ds + 64, 64)
    out = dec(blob, sel, cap)
    return (out == src, out)

# ---- textures (minted in-q7) ----
def ucycle(u, n, base=0):
    return bytes(((i % u) + base) & 0xFF for i in range(n))

def q7lcg(n, u, seed):
    x = seed & 0x7fffffff or 1
    out = bytearray()
    for _ in range(n):
        x = (1103515245 * x + 12345) & 0x7fffffff
        out.append((x >> 16) % u)
    return bytes(out)

def kcycle(k, n, step=37, off=11):
    vals = [(off + i * step) & 0xFF for i in range(k)]
    return bytes(vals[i % k] for i in range(n))

def lorem(n):
    words = (b'lorem ipsum dolor sit amet consectetur adipiscing elit sed do '
             b'eiusmod tempor incididunt ut labore et dolore magna aliqua ')
    return (words * ((n // len(words)) + 1))[:n]

def wordcycle(n):
    words = [b'alpha ', b'beta ', b'gamma ', b'delta ', b'omega ']
    out = bytearray()
    i = 0
    while len(out) < n:
        out += words[i % len(words)]
        i += 1
    return bytes(out[:n])

if __name__ == '__main__':
    print('enc=%s dec=%s' % (ENCNAME, DECNAME))
