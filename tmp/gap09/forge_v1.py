"""V1 forges. Own code. No repo reads."""
import struct

def build_compressed(ds, boregion: bytes, bitstream: bytes, flags, tc, lc, litc, dc):
    boff = 9 + len(boregion)
    foff = boff + len(bitstream)
    hdr = struct.pack("<BIHH", 0x01, ds & 0xFFFFFFFF, boff & 0xFFFF, foff & 0xFFFF)
    # NOTE: struct "<BIHH" => B=tag, I=ds, H=boff, H=foff. sizes 1+4+2+2=9. ok.
    footer = struct.pack("<HHHHH", flags & 0xFFFF, tc & 0xFFFF, lc & 0xFFFF, litc & 0xFFFF, dc & 0xFFFF)
    return hdr + boregion + bitstream + footer

def stream_single(block: bytes):
    return block + b"\xff"

def bitstream_region(size: int, ib: int | None, fill: int = 0x00):
    """Zeros/fill except last-byte top5 = ib. ib None => empty (size must be 0)."""
    if size == 0:
        return b""
    assert ib is not None and 0 <= ib <= 31
    b = bytearray([fill] * size)
    if fill == 0x00:
        b[-1] = (ib << 3) & 0xF8
    else:
        # keep fill low3? For 0xFF confound: set top5=ib, low3=1s
        b[-1] = ((ib << 3) | 0x07) & 0xFF
    return bytes(b)

# base params
DS = 100
BORE = bytes([0x41, 0x07, 0x5A])
FLAGS0, TC1, LC1, LITC1, DC0 = 0x0000, 1, 1, 1, 0

def v1_cell(region_size, ib, fill=0x00, ds=DS, tc=TC1, foff_override=None):
    boregion = BORE
    if foff_override is None:
        bs = bitstream_region(region_size, ib, fill)
        blk = build_compressed(ds, boregion, bs, FLAGS0, tc, LC1, LITC1, DC0)
        return stream_single(blk), blk
    else:
        # foff_override: expand bitstream to hit target foff
        boff = 9 + len(boregion)
        need = foff_override - boff
        assert need >= 0
        bs = bitstream_region(need, ib, fill)
        # build manually with overridden foff
        hdr = struct.pack("<BIHH", 0x01, ds & 0xFFFFFFFF, boff & 0xFFFF, foff_override & 0xFFFF)
        footer = struct.pack("<HHHHH", FLAGS0, tc, LC1, LITC1, DC0)
        blk = hdr + boregion + bs + footer
        return stream_single(blk), blk
