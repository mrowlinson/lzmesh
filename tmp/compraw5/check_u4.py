"""check_u4 — validate P1994 S47 T3 baseline + e01."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw5")
import c5lib as C

for algo in (0xE05, 0xE01):
    buf = C.base_input(1994, 47)
    r = C.encode(buf, algo, tag="u4base")
    v = C.verdict(r["enc"])
    print(f"algo=0x{algo:X} v={v} enc={r['enc']} sha8={r['sha8']} match={r['match']}")
    pc = C.summarize_comp(r["lz"]) if v == "C" else {}
    if v == "C":
        print(f"  fo={pc.get('fo')} bo={pc.get('bo')} bslen={len(pc.get('bitstream',b''))} flags={pc.get('flags'):#x} modes={pc.get('modes')} t={pc.get('t')} l={pc.get('l')} L={pc.get('L')} d={pc.get('d')}")
        print(f"  toks={C.fmt_hex(pc['subs'].get('tok'))} lens={C.fmt_hex(pc['subs'].get('len'))} dist={C.fmt_hex(pc['subs'].get('dist'))} bs={C.fmt_hex(pc.get('bitstream'))}")
        print(f"  replay={pc.get('replay')} l0={pc.get('l0')} m0={pc.get('m0')} len_used={pc.get('len_used')}")
        print(f"  br_used={pc.get('br_used')} br_size={pc.get('br_size')}")
print("expect e05: C8192 L8147 t3 sha5b85358452262f90 toks c7 e1 c0 l16 d1 bs5 62 01 00 00 08")
