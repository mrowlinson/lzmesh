"""dump_u4diag — one T3 per diagonal, full dumps."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw5")
import c5lib as C
cells = [(1982,47),(1990,45),(1994,47),(1996,51),(2006,47),(2010,49)]
for P,S in cells:
    buf = C.base_input(P,S)
    r = C.encode(buf, 0xE05, tag="diag")
    pc = C.summarize_comp(r["lz"])
    print(f"P{P} S{S} sum{P+S} enc{r['enc']} fo={pc['fo']} bo={pc['bo']} flags={pc['flags']:#x} t={pc['t']} l={pc['l']} L={pc['L']} d={pc['d']} sha8={r['sha8']}")
    print(f"  toks={C.fmt_hex(pc['subs']['tok'])} lens={C.fmt_hex(pc['subs']['len'])} dist={C.fmt_hex(pc['subs']['dist'])} bs={C.fmt_hex(pc['bitstream'])}")
    print(f"  replay={pc.get('replay')}")
