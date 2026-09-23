"""diff_neighbors — byte-for-byte diffs for flip pairs + C-C smooth."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw3")
from c3lib import *
import struct
def load(sz, pos=2000, algo="e05"):
    data = island_input(sz, pos, "A")
    tag = f"a_P{pos}_S{sz}"
    # .lz from run_a (tag) — run_a used tag a_P2000_Ssz, logs/a_P2000_Ssz.lz
    # re-encode to be safe (deterministic)
    r = run_enc(data, algo, f"diff_P{pos}_S{sz}")
    return r["enc"], data

pairs = [(38,39),(40,41),(41,42),(46,47),(47,48),(39,40),(42,43)]
for a,b in pairs:
    enca, dataa = load(a)
    encb, datab = load(b)
    wa = walk(enca); wb = walk(encb)
    ta = wa["blocks"][0]["tag"]; tb = wb["blocks"][0]["tag"]
    print(f"=== {a}|{b} tag {ta:02x}|{tb:02x} enc {len(enca)}|{len(encb)} sha {sha8(enca)}|{sha8(encb)} ===")
    if ta==0x00 and tb==0x01:
        # RAW vs COMP: show RAW head, COMP footer/toks/lens
        pc = parse_comp(encb, wb["blocks"][0])
        print(f" RAW head16={hexs(enca,16)}")
        print(f" COMP head16={hexs(encb,16)} fo={wb['blocks'][0]['fo']} L={pc['litc']} toks={pc['parts']['toks'].hex(' ')} lens={pc['parts']['lens'].hex(' ')}")
    elif ta==0x01 and tb==0x00:
        pc = parse_comp(enca, wa["blocks"][0])
        print(f" COMP head16={hexs(enca,16)} fo={wa['blocks'][0]['fo']} L={pc['litc']} toks={pc['parts']['toks'].hex(' ')} lens={pc['parts']['lens'].hex(' ')}")
        print(f" RAW head16={hexs(encb,16)}")
    elif ta==0x01 and tb==0x01:
        pa = parse_comp(enca, wa["blocks"][0]); pb = parse_comp(encb, wb["blocks"][0])
        print(f" A fo={wa['blocks'][0]['fo']} L={pa['litc']} lens={pa['parts']['lens'].hex(' ')}")
        print(f" B fo={wb['blocks'][0]['fo']} L={pb['litc']} lens={pb['parts']['lens'].hex(' ')}")
        # lens byte diff
        la = pa["parts"]["lens"]; lb = pb["parts"]["lens"]
        diffs = [(i,la[i],lb[i]) for i in range(len(la)) if la[i]!=lb[i]]
        print(f" lens diffs (idx,a,b): {diffs}")
        # lits: first differing offset?
        xa = pa["parts"]["lits"]; xb = pb["parts"]["lits"]
        # lits lengths differ by 1, compare prefix
        n = min(len(xa),len(xb))
        fd = next((i for i in range(n) if xa[i]!=xb[i]), None)
        print(f" lits len {len(xa)}|{len(xb)} first_diff={fd}")
    else:
        # R|R: input diff (island size + suffix shift)
        # find first differing input byte
        n = min(len(dataa),len(datab))
        fd = next((i for i in range(n) if dataa[i]!=datab[i]), None)
        print(f" R|R input first_diff={fd} (island end shift)")
print("DONE_DIFF")
