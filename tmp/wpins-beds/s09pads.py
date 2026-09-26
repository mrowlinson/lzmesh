#!/usr/bin/env python3
"""w-pins: s09-n262144 e09 takes-IDENT div -> diff block internals (modes/streams/sufs)."""
import struct, subprocess, sys, hashlib
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/port/tests/battery"); sys.path.insert(0, R + "/tmp/m1")
from battery import corpus_for_seed
from takedec_m1 import decode_takes2
ORACLE = [R + "/tmp/portrepo/oracle_probe"]; PORT = [R + "/tmp/wt-w-pins/port/port_cli"]
def enc(cli, d, e):
    p = subprocess.run(cli + ["enc", e], input=d, capture_output=True, timeout=300)
    assert p.returncode == 0; return p.stdout
def blks(b):
    out = []; offs = []; p = 0
    while p < len(b):
        if b[p] == 0xFF: break
        if b[p] == 0x00:
            ds = struct.unpack_from("<I", b, p + 1)[0]
            out.append(("RAW", ds)); offs.append((p, 5 + ds)); p += 5 + ds
        elif b[p] == 0x01:
            ds, bo, fo = struct.unpack_from("<IHH", b, p + 1)
            out.append(("COMP", ds, bo, fo)); offs.append((p, fo + 10)); p += fo + 10
        else: break
    return out, offs
def get(seed, want):
    for iid, b in corpus_for_seed(seed, "full"):
        if want in iid: return bytes(b), iid
    raise AssertionError(want)
d, iid = get(9, "n262144-alphabet")
o = enc(ORACLE, d, "e09"); p = enc(PORT, d, "e09")
print(iid, "olen", len(o), "plen", len(p))
fd = next((i for i in range(min(len(o), len(p))) if o[i] != p[i]), None)
print("firstdiv", fd, "obytes", o[fd:fd+16].hex(), "pbytes", p[fd:fd+16].hex())
ot, oo = blks(o); pt, po = blks(p)
for bi, ((otyp, *orest), (op0, ol0)) in enumerate(zip(ot, oo)):
    (ptyp, *prest), (pp0, pl0) = pt[bi], po[bi]
    same = "SAME" if o[op0:op0+ol0] == p[pp0:pp0+pl0] else "DIV"
    print("blk%d %s/%s ds=%d/%d off=%d/%d len=%d/%d %s" % (
        bi, otyp, ptyp, orest[0], prest[0], op0, pp0, ol0, pl0, same))
    if same == "DIV" and otyp == "COMP":
        od = decode_takes2(o[op0:op0+ol0+1]); pd = decode_takes2(p[pp0:pp0+pl0+1])
        print("  modes o", od["modes"], "p", pd["modes"])
        print("  counts o", od["counts"], "p", pd["counts"])
        print("  ntakes o%d p%d takes-ident=%s" % (len(od["takes"]), len(pd["takes"]), od["takes"] == pd["takes"]))
        for s in ("lit", "tok", "len", "dist"):
            a, b = od["streams"][s], pd["streams"][s]
            if a is None or b is None:
                print("  stream %s oNone=%s pNone=%s" % (s, a is None, b is None))
            elif bytes(a) != bytes(b):
                ab, bb = bytes(a), bytes(b)
                f = next((i for i in range(min(len(ab), len(bb))) if ab[i] != bb[i]), None)
                print("  stream %s DIV len %d/%d firstdiv %s o[%s]=%s p[%s]=%s" % (
                    s, len(ab), len(bb), f,
                    f, ab[f:f+8].hex() if f is not None else "-",
                    f, bb[f:f+8].hex() if f is not None else "-"))
            else:
                print("  stream %s IDENT (%dB)" % (s, len(bytes(a))))
        if od["sufs"] != pd["sufs"]:
            f = next((i for i in range(min(len(od["sufs"]), len(pd["sufs"]))) if od["sufs"][i] != pd["sufs"][i]), None)
            print("  sufs DIV n %d/%d firstdiv %s o=%s p=%s" % (len(od["sufs"]), len(pd["sufs"]), f, od["sufs"][f:f+4] if f is not None else "-", pd["sufs"][f:f+4] if f is not None else "-"))
        else:
            print("  sufs IDENT (%d)" % len(od["sufs"]))
