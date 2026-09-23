# Q21-REQUEST — DEF-2 closer hunt (steep-skew dc=0) + i1-class L5/L9 (u35-cert)

Wall: sibling ONLY (U34-Q20-APPLY §5 + U34-DEFS + Q20-ANSWERS + MAILBOX
tail + q20/q11 runner recipes + U34-Q19-APPLY §G2-context). No LZMESH/
contact. No commits. Rig: oq.py dlopen Apple libcompression,
black-box; parse_comp + verdict + rerun-ident per vector. KEY RULE
(kept ex Q20): every leg files INPUT bytes alongside OUTPUT (full hex
in res_q21_{s,t,v}.json; recipe-notation in-text for inputs; full
out_hex in-text for vecs <=750B, head/tail above; full lane_hex
in-text for lanes <=100B, head/tail otherwise, full in JSON;
lane_hex+ib+idx on EVERY HUF vec).

## Needs (ex Q20-APPLY §5 G1/G2)

- G1 DEF-2 closer: listed-hit dc=0 input. Q20 refuted J-j3/M-sk1/V
  as discriminator inputs (48/48 decoded lanes unlisted); sk1 lane0
  (lastL=7,k=5) is a listed NEAR-MISS (needs k>=6) and TRUE maxlen
  is 8. Hunt: (a) sk1 (7,5) neighborhood — same-multiset seed
  sweep (different order, same codebook, new (lastL,k) deal) +
  steeper 25:1/30:1 7-heavy variants; (b) sk2/sk3-class WITHOUT
  matches — Q20 shuf7 fell to dc=33/56 at 40:1+/dominant; new
  recipe leg uses stride-spread (deterministic anti-run interleave,
  same multiset) + one seed variant to chase dc=0 under steep skew.
- G2 u35-gate cert: i1-class L5/L9 bytes owed (j1 half DONE Q20;
  V-leg). I1 = shuf(runs([(1,0x2C,11)]),7), n=484, u=44 (run_q11.py
  verbatim; narrow-predicate passer per Q19-APPLY: no-triple +
  no-rep-anywhere). h1 P=328 dense-VIS pin rides parent-side (needs
  VIS model, not bytes; h1@L5/L9 already x4-identical) — NO new h1
  vector this round.

## Legs (9 vecs x2 = 18 encodes + 2 smoke = 20)

- Leg s (sk1 neighborhood, 4 @E01): S-sk1b sk1-runs shuf99;
  S-sk1c sk1-runs shuf1234; S-sk1d runs([(1,7,250),(8,0x2C,10)])
  shuf7 25:1 n=2120; S-sk1e runs([(1,7,300),(8,0x2C,10)]) shuf7
  30:1 n=2470. All u=44.
- Leg t (steep-skew dc=0 recipe, 3 @E01): T-sk2s
  stride(sk2-runs,37) n=1610; T-sk3s stride(sk3-runs,37) n=1230;
  T-sk2b sk2-runs shuf99. All u=44 (permutations of Q20 multisets).
- Leg v (i1 L5/L9, 2): V-i1e05 I1@E05 (NEW i1-class); V-i1e09
  I1@E09 (NEW i1-class).

## Per-vector filing (every HUF vec)

out_hex full in-text (<=750B) + JSON; lane_hex = out[bo:fo] + ib +
idx_size from parse_comp; verdict rt-ok; rerun-ident; sha256.
Listed-or-not decodes ride parent-side from filed lanes; this lane
claims NO row selection.
