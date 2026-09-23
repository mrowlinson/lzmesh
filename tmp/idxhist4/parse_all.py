# parse_all.py — dump all blocks per stream. Bound, own.
import struct, glob, os, sys
def main():
    files = []
    for a in sys.argv[1:]:
        files.extend(sorted(glob.glob(a)))
    if len(files) > 60: files = files[:60]
    for p in files:
        d = open(p, "rb").read()
        pos = 0; nb = 0; tot_tc = 0
        out = [os.path.basename(p)]
        guard = 0
        while True:
            guard += 1
            if guard > len(d) + 2 or pos >= len(d): break
            tag = d[pos]
            if tag == 0xFF: break
            elif tag == 0x00:
                rs = struct.unpack_from("<I", d, pos+1)[0]
                pos += 5 + rs; nb += 1
                out.append("raw%d" % rs)
            elif tag == 0x01:
                ds = struct.unpack_from("<I", d, pos+1)[0]
                fo = struct.unpack_from("<H", d, pos+7)[0]
                flags, tc, lc, lic, dc = struct.unpack_from("<HHHHH", d, pos+fo)
                pos += fo + 10; nb += 1; tot_tc += tc
                out.append("c(ds=%d,tc=%d,dc=%d)" % (ds, tc, dc))
            else:
                out.append("BAD"); break
        out.append("nblocks=%d_tottc=%d" % (nb, tot_tc))
        print(" ".join(out))
if __name__ == "__main__":
    main()
