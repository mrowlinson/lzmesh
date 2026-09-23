# Q20-REQUEST — ib=8 j3 re-file + maxlen legs + L5/L9 VIS bytes (u35-gate)

Wall: sibling ONLY (U34-HUFTABLE-PARSE + U34-DEFS + Q19-ANSWERS + MAILBOX
tail + q19 runner recipe). No LZMESH/ contact. No commits. Rig: oq.py
dlopen Apple libcompression, black-box; parse_comp + verdict + rerun-ident
per vector. KEY RULE (kept ex Q19): every leg files INPUT bytes alongside
OUTPUT (full hex in res_q20_{j,m,v}.json; recipe-notation in-text for
inputs; full out_hex in-text for vecs <=750B, head/tail above; full
lane_hex in-text for lanes <=100B, head/tail otherwise, full in JSON;
lane_hex+ib+idx on EVERY HUF vec).

## Needs (ex HUFTABLE-PARSE + DEFS)

- DEF-2 discriminator still OPEN: B-j4 enc-mirror lastLs all <=6 (zero
  listed hits under any optimal Huffman, 300/300 sweep). Closer needs a
  listed-hit input: ib=8 j3 re-file or other lastL>=7 coverage (DEFS
  DEF-2; budget 0 in Q19). j3 = shuf(runs([(1,7,80),(8,0x2C,40)]),7),
  n=2040, u=44, E01, m=2100?, ib=8? (Q19-REQUEST j-ladder; DEFS ib
  ladder 2040->8). NOTE honest: same 2:1 skew as B-j4 may replay to the
  same maxlen-6/zero-hit shape — bytes decide parent-side.
- Oracle maxlen upper bound UNPROVEN (filed: >=6 Kraft; enc-mirror =6;
  budgets fit len-7 lights). Black-box cannot prove <=6 (needs G-table
  true table-bit parse); this lane delivers skew-stress bytes so the
  parent table-parse attempt has material beyond 2:1 skew.
- u35-gate (DEFS G2): j1/i1-class L5/L9 bytes untouched; h1 P=328
  dense-VIS pin + VIS/predicate cert ride parent-side. h1@E05/E09 =
  filed Q19 (byte-identical x2); this lane re-proves h1@L5/L9 AND files
  first j1-class@L5/L9 bytes.

## Skew-leg rationale (leg m)

Optimal-Huffman rare-symbol length grows with class skew. Filed 2:1
skew -> maxlen 6. Leg m files 20:1 (sk1), ~40:1 3-heavy (sk2),
single-dominant (sk3) at u=44, E01, dc=0 expected: oracle out-sizes +
filed lanes bound oracle code behavior; parent-side table parse can
attempt a maxlen read on each. If oracle emits longer codes, listed
(lastL,k) lanes may appear -> DEF-2 discriminator inputs.

## Legs (8 vecs x2 = 16 encodes + 2 smoke = 18)

- Leg j (ib=8 re-file, 1): J-j3 runs2040-shuf7 @E01.
- Leg m (maxlen skew, 3): M-sk1 runs([(1,7,200),(8,0x2C,10)]) n=1770
  @E01; M-sk2 runs([(1,3,400),(4,0x2C,10)]) n=1610 @E01; M-sk3
  runs([(1,1,800),(2,0x2C,10)]) n=1230 @E01. All shuf7, u=44.
- Leg v (L5/L9 VIS, 4): V-h1e05 SHUF(C,7)@E05 (re-proof vs Q19 H-h1);
  V-h1e09 @E09 (re-proof); V-j1e05 J1@E05 (NEW j1-class); V-j1e09
  J1@E09 (NEW j1-class).

## Per-vector filing (every HUF vec)

out_hex full in-text (<=750B) + JSON; lane_hex = out[bo:fo] + ib +
idx_size from parse_comp; verdict rt-ok; rerun-ident; sha256.
DEF-2/maxlen/u35-gate decodes ride parent-side from filed bytes.
