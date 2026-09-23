#!/usr/bin/env python3
# Q8 twin probes: FLIP-pos0 u in {2,3,4,18}, twin(u) vs ol(u), oracle verdicts. e05 base (+e01/e09 spot).
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from probe_rep import enc, odec, parse1, forge_ol, forge_twin, hx, DECS, Q
FLIP = b"A"*14 + b"X"*2 + b"B"*14 + b"Y"
out = {}
for sel in ["e05", "e01", "e09"]:
    nat = enc(FLIP, sel)
    P = parse1(nat)
    assert P["ln"][0] == 0x04 and len(nat) == 31
    out[sel] = dict(nat_hex=hx(nat))
    for u in [2, 3, 4, 18]:
        tw = forge_twin(nat, 0, u)
        ol = forge_ol(nat, 0, u)
        rct, outt = odec(tw, len(FLIP) + 1024)
        rco, outo = odec(ol, len(FLIP) + 1024)
        ent = dict(twin_hex=hx(tw), twin_rc=rct,
                   twin_exact=(rct == 0 and outt == FLIP),
                   twin_outlen=len(outt) if rct == 0 else 0,
                   ol_hex=hx(ol), ol_rc=rco,
                   ol_exact=(rco == 0 and outo == FLIP),
                   ol_outlen=len(outo) if rco == 0 else 0)
        if rct == 0 and outt != FLIP:
            ent["twin_out_hex"] = hx(outt[:64])
        if rco == 0 and outo != FLIP:
            ent["ol_out_hex"] = hx(outo[:64])
        out[sel][f"u{u}"] = ent
        agree = "AGREE" if (rct == 10) == (rco == 10) else "DIVERGE"
        print(f"{sel} u={u:3d}: twin={'ACC' if rct==0 else 'REF'}(exact={ent['twin_exact']},len={ent['twin_outlen']}) "
              f"ol={'ACC' if rco==0 else 'REF'}(exact={ent['ol_exact']},len={ent['ol_outlen']}) {agree}")
out["oracle_decodes_this_script"] = DECS[0]
with open(os.path.join(Q, "twins.json"), "w") as f:
    json.dump(out, f, indent=1)
print("decodes:", DECS[0])
