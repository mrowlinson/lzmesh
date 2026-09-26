# ANSWER-t-merge4-1 (M2TAIL, 2026-09-25). NEITHER heals. NO interaction. Pad-bound (takes IDENT, mechanisms have no locus).

BASE: merged f006f4ef (built tmp/wt-m2tail-merge4/build/port_cli, 0 warnings) vs base 2563d62b vs oracle_probe. WALL: enc-only + takedec3. BEDS: tmp/hint-m2tail/m2tail_merge.py.

## 1. s00-n4096-alphabet twins (e05 + e09): still-div, merged == base byte-exact

- e05: o_sha c30ba6ba1b5d6e5d / b_sha = m_sha 4066851a65e8db29. divs [1911, 3306, 3771] nd3 (L3/L6/L7 lane tails per A-t-s06veto-2). takes o/b/m = 4/4/4 IDENT, firstdiv NONE.
- e09: IDENTICAL (same shas, same 3 divs, 4/4/4 takes IDENT). o_len = p_len = m_len = 3792 both.
- Recut (e05, heals s14/s15 per 19e45cc6) x tlen-cap (e09, heals 4 per f614ae92): NEITHER fires here (no take change at all: b==m True) => co-fire untestable AND moot: takes-side heals cannot move pad bytes. No shifted div, no EVO (nd identical).

## 2. union intact (mechanism-owner cells heal on merged)

- s15-n16384 e09 (tlencap owner): merged IDENT (7b24ef9c2425cdb0), base DIV (46ba76cfb62aaf68).
- s06-n60 e01 (veto owner): merged IDENT (06630a5dd97c4ded), base DIV (19807b6c1af10e60).
- Merge report eca5a344 (FIXED7 exact union, EVO4 lane-SAME, 0 conflicts) CORROBORATED on all 4 probed cells.

## 3. verdict

- s00 e05: still-div (pads). s00 e09: still-div (pads). Interaction: NONE (both inert; locus = pad-builder, cf F1-2(c) class). Pads lane owns (bit-replay vs V1/V1-sim per A-t-s06veto-2 sec3).

<<ANSWER-t-merge4-1-M2TAIL-NOHEAL-NOINTERACT>>
