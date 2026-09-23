# parse_footer.py — own footer parser for trigger correlation. Bound.
import struct, glob, os, sys
def parse_comp(data, pos):
    ds = struct.unpack_from("<I", data, pos+1)[0]
    bo = struct.unpack_from("<H", data, pos+5)[0]
    fo = struct.unpack_from("<H", data, pos+7)[0]
    fp = pos + fo
    flags, tc, lc, lic, dc = struct.unpack_from("<HHHHH", data, fp)
    return ds, bo, fo, flags, tc, lc, lic, dc
def main():
    files = []
    for a in sys.argv[1:]:
        files.extend(sorted(glob.glob(a)))
    if len(files) > 200: files = files[:200]
    print("file nblocks ds0 bo fo flags tc lc lic dc")
    for p in files:
        d = open(p, "rb").read()
        pos = 0; nb = 0; first = None
        guard = 0
        while True:
            guard += 1
            if guard > len(d) + 2 or pos >= len(d): break
            tag = d[pos]
            if tag == 0xFF: break
            elif tag == 0x00:
                rs = struct.unpack_from("<I", d, pos+1)[0]
                pos += 5 + rs; nb += 1
                if first is None: first = ("raw", rs)
            elif tag == 0x01:
                ds, bo, fo, flags, tc, lc, lic, dc = parse_comp(d, pos)
                pos += fo + 10; nb += 1
                if first is None: first = ("comp", ds, bo, fo, flags, tc, lc, lic, dc)
            else: break
        b = os.path.basename(p)
        if first is None: print(b, "empty"); continue
        if first[0] == "raw": print("%s %d raw ds=%d" % (b, nb, first[1])); continue
        _, ds, bo, fo, flags, tc, lc, lic, dc = first
        print("%s %d comp ds=%d bo=%d fo=%d flags=%04x tc=%d lc=%d lic=%d dc=%d" % (
            b, nb, ds, bo, fo, flags, tc, lc, lic, dc))
if __name__ == "__main__":
    main()
