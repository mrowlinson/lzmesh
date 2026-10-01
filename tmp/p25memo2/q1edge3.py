#!/usr/bin/env python3
"""q1edge3: verify clobber/J4 signatures (NOPEEK wins + base slot tags)."""
import os
import tempfile

import sweep
import drill

CASES = {
    # tag: (m_base_win_or_flip, show_window)
    "s32-n1025-alphabet-e09": (147, (144, 150)),
    "s09-n16384-alphabet-e09": (9976, (9974, 9979)),
    "s26-n32768-alphabet-e09": (31850, (31848, 31853)),
    "s23-n129-alphabet-e09": (60, (58, 63)),
    "s57-n65536-sparse-e09": (31471, (31469, 31474)),
    "s76-n58-alphabet-e09": (5, (3, 40)),
}


def run(tag, extra):
    data, sel = drill.cell_input(tag)
    d = tempfile.mkdtemp(prefix="q1e3-")
    prv = os.path.join(d, "p.tsv")
    env = dict(extra)
    env["LZMESH_PROV"] = prv
    sb, ob = sweep.run([sweep.PROBE, "enc", sel], data, env=env,
                       timeout=300)
    assert sb == "ok", tag
    wins, _ = drill.parse_wins(prv)
    return ob, wins


def main():
    sweep.build_aux()
    for tag, (m, (lo, hi)) in CASES.items():
        ob, wb = run(tag, {})
        on, wn = run(tag, {"LZMESH_P25_NOPEEK": "1"})
        print(f"== {tag} bytes={'IDENT' if ob == on else 'DIV'}")
        print(f"  base W[{lo}..{hi}]:")
        for k in sorted(wb):
            if lo <= k <= hi:
                for w in wb[k]:
                    print(f"    m={k} leg={w[0]} cls={w[1]} q={w[2]} "
                          f"len={w[3]} dist={w[4]} relax={w[5]}")
        print(f"  nopeek W[{lo}..{hi}]:")
        for k in sorted(wn):
            if lo <= k <= hi:
                for w in wn[k]:
                    print(f"    m={k} leg={w[0]} cls={w[1]} q={w[2]} "
                          f"len={w[3]} dist={w[4]} relax={w[5]}")


if __name__ == "__main__":
    main()
