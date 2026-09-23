# GAPLOG-u18 — encoder E-B2-next (post SHAPE-P / SHAPE-P-LONG)

Owner: enc-u18. Scope: `lzmesh_enc.c` u18 section + want_comp/seam
dispatch + this log. No other files. No commits.
Sources: SPECFINAL-v2.md, AMENDLOG.md, `portrepo/include/lzmesh.h`,
`portrepo/DECISIONS.md` (M19), `implenc/lzmesh_enc.c`,
GAPLOG-u9/u10/u11/u12/u14/u15/u16/u17, triage OPEN-FIXES.md +
REFRESH3-NOTES.md, PERFMUST-R2.md.
No search. No port src. No evidence.
u9/u10/u11/u12/u14/u15/u16/u17 landed work kept byte-frozen.

## Task 1 — reads + v2 rules (IN PROGRESS, flushed early vs storm)

- Target: E-B2-general remainder = seq/text still RAW (u12 closed
  altAB/period7 M16 ident; u15 SHAPE-P-LONG G4-long landed lane-side)
  + PERFMUST-R2 (a) 90/288 unchanged (random48+zeros42; periodic not
  in matrix) + §3 perf gaps (zeros-run dec 3-35x, raw dec 25-40%,
  raw-enc VACUOUS). OPEN-FIXES rank-1: needs scheduler + R-100
  general fo + R-002 F5 + Huffman lane/bit packer. Full scheduler out
  of scope; u18 target = NEXT smallest no-H COMP shape class after
  SHAPE-P/SHAPE-P-LONG that lifts COMP rate without breaking prior.
- v2 grammar (S3.9/S3.10/S3.11): token=(lit<<6)|(sel<<3)|len; rep sel
  0..2 (never 3), new-dist len_short 0..31 in bits 4:0 (sel 5/6/7 =
  len-hi, Q17); rep short 0..6 direct / 7 esc; new 0..30 / 31 esc;
  mc->ml=mc+2 (mc0 legal, Q16); lit esc 3; 255->5B (ff+u32LE);
  lit_run=lit-1; total=(first?1:0)+sum lit_run+sum ml==ds (Q5/Q35);
  d=(8<<sb)+low+8*suf-7, suffix pass iff d>=9 (Q7); recents
  {1,1,1,1} MTF-dedup (R-E-B8).
- v2 gates (S5.3): TIER-1 D>fo (D==fo RAW); TIER-2 pre-ff outpos<=n
  keep; no size compare; Q18 first-block litc!=0; Q1 header
  tag+ds+bo+fo, len fo+10, C2/C4/C5/C6; Q2 footer modes+counts,
  count0->RAW (S2.6).
- v2 modes (S5.5): 0->RAW; all-equal->REPEAT; 8n<=n+73 (n<=10)->RAW;
  else HUF candidate + rollback iff bits>=8n.
- Byte-freeze rule: u9/u10/u11/u12/u14/u15/u16/u17 paths untouched;
  u18 branch fires only where want_comp currently returns 0.

Next: finish lane reads (enc.c + u9/u11/u14/u16/u17 gaplogs + SPEC S5
+ AMENDLOG + lzmesh.h + DECISIONS M19 + REFRESH3-NOTES), then shape plan.

## Task 1b — lane reads complete (FLUSHED)

- Read: enc.c FULL 1-2017 (u1/u2/u3/u4/want_comp/seam/u7/u9/u10/u12/
  u16/u15), GAPLOG-u9/u10/u11/u12/u14/u15/u16/u17, SPEC-v2 FULL
  (S1-S7 + App A-E), AMENDLOG + APPENDIX-E-AMEND2 + APPENDIX-F-ADJUD,
  lzmesh.h, DECISIONS M1-M19, OPEN-FIXES + REFRESH3-NOTES, PERFMUST-R2.
- Seam: want_comp !is_run -> u12 then u15; run L0 -> u10/u16; run
  L1/5/9 -> u9. Encode: L0 arm, run arm, else u12_emit (u15 same
  bytes). u18 insert: fwd decls + !is_run arm (u12/u15/u18) + encode
  else route (u12-shape?u12_emit:u18_emit) + append u18 section.
- In-lane reuse: u4_dist_split (Q32/S3.11 sb/low/suf inverse),
  u3_sb_of, u4_pad0_one + u4_btab + u4_lane_final (S5.6 pads),
  u3_take_floor_ok + u3_long_take, u4_mode_trivial/modes_pack/
  comp_gates_ok, u7_token_new/len_escape_write/comp_keep/header.
- E-B2 remainder (OPEN-FIXES R3 + M19): seq/text general COMP open
  (scheduler+R-100+R-002+packer); P9/10 suffix lanes open (S3.3/
  S6.1 packer absent); L0-periodic needs Huffman lit; short-G4 stays
  RAW by design; U15-G4LONG 1B style delta; G8 split-schedule.
- PERFMUST-R2 remainder: (a) 90/288 (random48+zeros42; periodic not
  in matrix); (b) PASS; §3 perf gaps (zeros-run dec 3-35x tail
  0.008x, raw dec 25-40%, raw-enc VACUOUS). u18 moves (a)-adjacent
  periodic cells only (same class as u12/u15, outside R2 matrix).

## Task 2a — u18 shape plan SHAPE-P-SUF (FLUSHED)

- Shape: p-periodic non-run, p in 9..32, levels 1/5/9. Single-token
  new-dist COMP: lit = first p bytes c-p RAW (forced, S5.9.a);
  tok = token_new(V1=p-1 esc, mc=n-p-2 [esc iff >30]) c1 REPEAT;
  len = [lit-extra p-4 1B] + [len-extra 0/1/5B] c-lc (lc 1/2/6)
  REPEAT iff all-equal else RAW; dist = [(sb<<3)|low] c1 REPEAT
  (sb/low/suf via u4_dist_split, Q32/S3.11); lanes: lane0 = 1B
  (suf sb-bits LSB-first + PAD1 bit + B-TAB hi via u4 helpers),
  lanes1-7 empty; index 4B ib=1 (01 00 00 08); fo=bo+5.
- bo=9+p+1+lenB+1; fo=bo+5; footer (1,lc,p,1) + END.
  S3.3 (payload+index-at-END, ib range, starts<=payload), S3.6
  (suffix via lanes iff d>=9), S6.1 (all-RAW blocks route suffix),
  S5.6 (PAD1 exact, PADHI via B-TAB), S2.5/Q2 + C8-C12, S2.6.
- Gates mirror u12+u15: level 1/5/9; period 9..32; floors
  (L1 fresh6 nominal Q34, L5/L9 fresh3); G4 iff short (ml<=38),
  skip iff long (R-026, u15 precedent); slots_clean (u12-exact
  per-table agreement, p-range 9..32, L1 h1-only + G6 n>=p+7,
  dual-hb U12-HB); layout; comp_keep(D=n,fo,fo+10,n,n,bo,p,1).
- Parse inherits u12 bundle (same single-take-at-p dynamics; dist
  magnitude enters only via sb_diff=0/bitlen): backext none (base
  0); long takes; L5-short dl=-1 takes; L9-short falls to cost;
  +1hash cost stays. L0 excluded (TIER-2 veto, u12 arg). maxD
  (S6.7) trivially passes (p<=32 << cap).
- Minimal fire p=9: lc=1 lenB=1 bo=21 fo=26, fo+10=36<=n -> n>=36
  (mc=25<=30, no len esc). suf coverage: p9-16 suf0 sb1; p17-24
  suf1 sb1; p25-32 suf0 sb2 (low varies). 1 lane byte always.
- PMAX=32: sb<=2, suf<=1 here (<=3 mech), bounded lit-RAW bloat
  vs oracle-Huffman; p33+ same mechanics deferred (U18-PMAX).
- Gaps: U18-HUF (oracle Huffman lits for large p, expect G8-class
  non-ident); U18-PADHI (B-hi gate R-058/U3 open; decoders ignore
  pads); U18-PMAX; inherit U12-P0/U12-L1VIS/U12-HB/R-002/L9-low-
  alpha/U15-G4LONG/U12-COST + L1 floor Q34. S5.9.a posture.
- Byte-freeze: u9/u10/u11/u12/u14/u15/u16/u17 funcs untouched;
  u18 fires ONLY where want_comp==0 (p9+ currently RAW); encode
  route preserves u12/u15 bytes verbatim.
- Next: CODE hunk-by-hunk (decls, want arm, seam route, u18
  section), flush per hunk.

## Task 2b — hunks 1-3 seam wiring (FLUSHED)

- Hunk1: u18_want/u18_emit fwd decls after u15 decl. No other lines.
- Hunk2: want_comp !is_run arm now u12 -> u15 -> u18 (was u12 ->
  u15-or-0). u12/u15 arms verbatim, order frozen.
- Hunk3: encode else route: (u12||u15) ? u12_emit : u18_emit (was
  blanket u12_emit). u12/u15 inputs route identically (frozen
  bytes); only want==u18-only inputs reach u18_emit.
- Seam doc comments updated (want_comp LIVE list + encode seam
  note). No behavior in comments.
- Compile pending (u18_want/u18_emit undefined until hunk4).
- Next: hunk4 append u18 section.

## Task 2c — hunk4 u18 section (FLUSHED)

- Appended u18 SHAPE-P-SUF section (~230 lines): period 9..32,
  LE load + h1/h2/h3 statics (u2-dup consts), slots_clean (u12
  verbatim, p-range 9..32), layout (len extras + modes + bo/fo
  with lane1B+index4B), want (p<=8 guard + floors + G4-iff-short
  + slots + layout + comp_keep), emit (header + lit/tok/len/dsym
  + lane0 + index + footer + END, invariant-checked).
- Reuse (untouched): u12_period/rep2_live, u3 floors/long/sb,
  u4 dist_split/pads/modes/gates, u7 token/escape/keep/header.
- New gaps noted in code: U18-HARM (harmonic kill via slots +
  explicit p<=8 guard), U18-PADHI, U18-PMAX.

## Task 5 — compile-check (FLUSHED)

- `cc -std=c11 -Wall -Wextra -fsyntax-only` PASS + `-c -o
  /dev/null` PASS, zero warnings. No scratch left.
- Next: Task 3 byte-freeze probe, Task 4 COMP-rate probe.

## Task 3 — byte-freeze check (FLUSHED)

- Throwaway probe via stdin (no .c written), binary repo tmp/,
  deleted after. Probe build zero warnings. 38 checks, 0 fails.
- run22/e05 23B EXACT + run22/e00 23B EXACT (memcmp); run300
  e05/e00 27B tok 07/C0; run21 RAW; run64 COMP all 4; enc0/enc1;
  seq22 RAW; altAB22 RAW / altAB23 COMP x3 / N35 7f00 pin;
  p7n28 RAW / p7n29 COMP; p3/4/5/6/8 n100 COMP; p2n100e00 RAW;
  altAB100 still u12 shape (fo==bo); AABA40 RAW / AABA100 28B x3 /
  AABA100e00 RAW / AABA400 32B; L0-62880 27B / L0-62881 53B (blk1
  ff cd pin) / L0-65535 53B / L0-65536 RAW; bare0/e02 reject 0.
- VERDICT: u9/u10/u11/u12/u14/u15/u16/u17 paths byte-frozen
  (code untouched + bytes ident). u18 seam route preserves all.

## Task 4 — self-check COMP rate up (FLUSHED)

- Throwaway probe via stdin (no .c written), binary repo tmp/,
  deleted after. 914 checks, 0 fails. Probe build: 2 unused-var
  warnings in THROWAWAY only (deleted); deliverable warning-free.
- Sweep p9..32 x n100 x e01/e05/e09 (72 cells): 70 COMP + E1-replay
  exact (header/C2-C6/TIER-1+2, lit/tok/len/dsym bytes, suf->d==p
  resolve, lane0 suf+PAD1, index 01 00 00 08, footer 1/lc/p/1,
  END, bytewise-forward replay memcmp). Was 0/72 COMP (all RAW).
- 2 RAW = slots-dirty conservative fallback (fail-closed, safe):
  p27 e05 + p27 e09 (3-hash alias; e01 COMP). No bug: only slots
  can reject here (floors/long/G4/TIER all pass at n100).
- Boundaries: p9 n35 RAW / n36 COMP; p32 n58 RAW / n59 COMP.
  Len-esc: p12n200 41B (lc2) + p9n400 42B (lc6) COMP + replay.
  L0 p9n100 RAW; seq100/text100 still RAW (open, Huffman).
- G4: p9-short (AABCDEFGA n40, ml31) RAW; p9-long (n100) COMP.
- Harmonic guard: p2/p4/p6 n100 stay u12 shape (fo==bo); p12
  n100 u18 shape (fo==bo+5). p<=8 class never reaches u18_emit.
- Determinism + NULL==explicit + cap(need-1)->0 + cap(need)->need.
- COMP-rate delta: p-periodic 9..32 (n100, 1/5/9) 0->70/72 COMP;
  all prior COMP/RAW cells unchanged; seq/text unchanged (open).
- C7 caveat stands: probe = same-reading E1 coherence (incl lane/
  suffix/index parse), not oracle identity. Merge COMP-VERIFY
  decides byte-identity (expect G8-class non-ident, U18-HUF).

## Remaining gaps + merge notes

- SHAPE-P-SUF LIVE: p-periodic 9..32 non-run single-token new-dist
  + suffix lanes COMP at 1/5/9.
- Still open (not mine): seq/text general COMP (Huffman lane/bit
  packer + scheduler + R-100 + R-002); L0-periodic (Huffman lit);
  short-G4 (stays RAW by design); p33+ (U18-PMAX, same mechanics);
  R-002 F5 (assumed none); U12-P0/U12-L1VIS/U12-HB/L9-low-alpha
  (inherited); U15-G4LONG 1B delta (prior shape); U18-HUF (oracle
  Huffman lits, expect non-ident); U18-PADHI (B-hi R-058/U3 open,
  pads decode-ignored); U18-COST (inherited +1hash-stays arg);
  L1 floor nominal-6 (Q34).
- Merge: COMP-VERIFY re-run decides byte-identity on p9..32 cells
  (expect flips RAW->COMP, ident iff oracle shape matches P-SUF
  fetch-order/modes/counts/lanes; Huffman/lit-RAW style delta
  likely for large p).
- VERDICT: SHAPE-P-SUF emission LIVE + wired + self-proven
  (914/914 + 38/38 freeze). Byte-identity NOT claimed (S5.9.a;
  gaps above). No commits.
