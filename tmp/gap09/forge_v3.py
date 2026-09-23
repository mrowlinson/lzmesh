"""V3 forges. Own code."""
import struct

def build_compressed(ds, boregion: bytes, bitstream: bytes, flags, tc, lc, litc, dc):
    boff = 9 + len(boregion)
    foff = boff + len(bitstream)
    hdr = struct.pack("<BIHH", 0x01, ds & 0xFFFFFFFF, boff & 0xFFFF, foff & 0xFFFF)
    footer = struct.pack("<HHHHH", flags & 0xFFFF, tc & 0xFFFF, lc & 0xFFFF, litc & 0xFFFF, dc & 0xFFFF)
    return hdr + boregion + bitstream + footer

def run_block(ds: int, first: bool):
    """Compressed run of 'A' length ds. Empty bitstream, all RAW. first=True uses tok 0x07, else 0x47."""
    tok = 0x07 if first else 0x47
    if ds >= 10:
        # len bytes: FF + u32(ds-10). length_count=5
        lb = bytes([0xFF]) + struct.pack("<I", (ds - 10) & 0xFFFFFFFF)
        lc = 5
    else:
        # small ds: single extra byte ds-10? negative. Use direct small encoding:
        # for ds<=10+7+2? match_len=ds-1 (first) or ds-1 (non-first with lit1)? use single-byte extra.
        # match_code=ds-3, extra=match_code-7=ds-10. if ds<10, extra negative -> use non-escape? simpler: ds>=11 only here.
        raise ValueError("run_block ds<10 unsupported, use custom")
    lit = b"A"
    t = bytes([tok])
    bore = lit + t + lb
    return build_compressed(ds, bore, b"", 0x0000, 1, lc, 1, 0)

def run_block_small100(first=True):
    # ds=100: extra=90 single byte, lc=1
    tok = 0x07 if first else 0x47
    bore = b"A" + bytes([tok]) + bytes([90])
    return build_compressed(100, bore, b"", 0x0000, 1, 1, 1, 0)
