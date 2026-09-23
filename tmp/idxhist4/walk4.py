# walk4.py — own block walker, container only. Bound loops.
import struct, sys, os
def walk(data, path="?"):
    pos = 0
    n = len(data)
    total = 0
    nblocks = 0
    # bound: at most n+1 iterations
    guard = 0
    while True:
        guard += 1
        if guard > n + 2: return (False, "guard", total, nblocks)
        if pos >= n: return (False, "no-term", total, nblocks)
        tag = data[pos]
        if tag == 0xFF:
            if pos != n - 1: return (False, "trailing", total, nblocks)
            return (True, "clean", total, nblocks)
        elif tag == 0x00:
            if pos + 5 > n: return (False, "trunc-raw-hdr", total, nblocks)
            rs = struct.unpack_from("<I", data, pos+1)[0]
            if rs == 0: return (False, "raw-zero", total, nblocks)
            pos += 5 + rs
            total += rs
            nblocks += 1
            if pos > n: return (False, "raw-over", total, nblocks)
        elif tag == 0x01:
            if pos + 9 > n: return (False, "trunc-comp-hdr", total, nblocks)
            ds = struct.unpack_from("<I", data, pos+1)[0]
            # bitstream_off = u16 at +5, footer_off = u16 at +7
            fo = struct.unpack_from("<H", data, pos+7)[0]
            if ds == 0: return (False, "comp-zero", total, nblocks)
            pos += fo + 10
            total += ds
            nblocks += 1
            if pos > n: return (False, "comp-over", total, nblocks)
        else:
            return (False, f"badtag-{tag:02x}@{pos}", total, nblocks)

def main():
    # args: enc_dir manifest? simple: walk each file listed, need orig size check via paired orig?
    # usage: walk4.py <encfile> [origsize]
    ok = True
    for arg in sys.argv[1:]:
        if "=" in arg: continue
        p = arg
        if os.path.isdir(p):
            continue
        with open(p, "rb") as f: d = f.read()
        clean, why, total, nb = walk(d, p)
        print(f"{p} clean={1 if clean else 0} why={why} total={total} nblocks={nb} enclen={len(d)}")
        if not clean: ok = False
    sys.exit(0 if ok else 1)
if __name__ == "__main__":
    main()
