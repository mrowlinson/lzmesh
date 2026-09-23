# GAPLOG-u12 — next-shape COMP extender (multi-token no-H match streams)

Owner: enc-u12. Scope: `lzmesh_enc.c` u12 section + want_comp/seam
dispatch + this log. No other files. No commits.
Sources read: SPECFINAL-v2.md (S1-S5), AMENDLOG.md,
`portrepo/include/lzmesh.h`, `portrepo/DECISIONS.md` (MERGE-M1..M14),
`implenc/lzmesh_enc.c` (full, 1503 lines), GAPLOG-u9/u10/u11,
triage OPEN-FIXES.md (refreshed E-B2-general), PERFMUST.md.
No search. No port src. No evidence.
Prior u12 attempts died pre-flush; fresh start. u9/u10/u11 landed
work kept byte-frozen.

## Task 1 — reads + v2 rules (FLUSHED)

- Target: E-B2-general remainder = 4 non-run cells (seq/text/altAB/
  period7 port-RAW vs oracle-COMP; R2) + PERFMUST (a) 90/288
  (random 48 + zeros 42 pass; 6 zeros L0-cutoff misses; else 0).
  OPEN-FIXES rank-2: needs scheduler + R-100 general fo + R-002
  F5 + Huffman lane/bit packer. Full scheduler out of scope;
  u12 target = smallest multi-token no-H COMP shape class that
  lifts COMP rate without breaking run paths.
- v2 grammar (S3.9/S3.10/S3.11): token=(lit<<6)|(sel<<3)|len;
  rep sel 0..2 (never 3), new-dist len_short 0..31 in bits 4:0
  (sel 5/6/7 = len-hi, Q17); rep short 0..6 direct / 7 esc;
  new 0..30 / 31 esc; mc->ml=mc+2 (mc0 legal, Q16); lit esc 3;
  255->5B (ff+u32LE); lit_run=lit-1; total=(first?1:0)+sum
  lit_run+sum ml==ds (Q5/Q35); d=(8<<sb)+low+8*suf-7, suffix
  pass iff d>=9 (Q7); recents {1,1,1,1} MTF-dedup.
- v2 gates (S5.3): TIER-1 D>fo (D==fo RAW); TIER-2 pre-ff
  outpos<=n keep; no size compare; Q18 first-block litc!=0;
  Q1 header tag+ds+bo+fo, len fo+10, C2/C4/C5/C6; Q2 footer
  modes+tok/len/lit/dist counts, count0->RAW (S2.6).
- v2 modes (S5.5): 0->RAW; all-equal->REPEAT; 8n<=n+73
  (n<=10)->RAW; else HUF candidate + rollback iff bits>=8n.
  Multi-token no-H shapes with small counts stay RAW/REPEAT
  per stream via mode_trivial — same no-H layout as u9/u10
  (bo==fo, payload in [9,bo) fetch order lit,tok,len,dist).
- v2 parse (S5.7c/S5.8): L0 no finding (tc1/dc0); L1 rep0-2B +
  single-hash, no lazy, VIS-gated; L5/L9 3rep+3hash + lazy.
  R-002 F5 stub + R-100 general fo block byte-identity claims
  on general cells; u12 follows u9 precedent: measure-then-
  gate (D=ds single-block U9-R3, outpos=fo+10) + S5.9.a
  non-parity posture, oracle cells at merge decide.
- PERFMUST fail classes: (a) enc parity FAIL 90/288 (text/
  runs/mixed/edge 0 outside random/zeros); (b) port-dec-apple
  STALE pre-M13 (R3 rerun owns); §3 perf gaps (zeros-run
  dec 3-35x PM-D6 bytewise fill suspect; raw dec 25-40%
  framing; raw-enc 50-770x VACUOUS pre-parity). u12 moves
  (a) only, on periodic/small-alpha no-H shapes.
- Byte-freeze rule: u9 (L1/L5/L9 runs) + u10 (L0 runs) + u11
  (0x07 lit) paths untouched; u12 branch fires only where
  want_comp currently returns 0 (non-run inputs).

## Task 1b — resume reads (FLUSHED)

- Resuming cleanroom-u12: predecessor GAPLOG flush = Task 1 only
  (plan NOT flushed before kill). Reconstructed from lane files.
- Re-read: lzmesh_enc.c full (1505 lines, u1-u11), GAPLOG-u9
  (run precedent), GAPLOG-u11 (0x07), OPEN-FIXES refreshed
  (E-B2-general rank-2, 4 non-run R2 cells), PERFMUST (a) 90/288.
- u9/u10 shape precedent: single-block no-H COMP, bo==fo, fetch
  order lit,tok,len,dist in [9,bo), footer + END, measure-then-
  gate via comp_keep (TIER-1 D=ds>fo, TIER-2 fo+10<=n, Q18).
- u12 target class: all-equal-period / small-alpha periodic inputs
  (altAB, period7) as multi-token no-H COMP: rep-chain tokens with
  small counts (REPEAT/RAW modes), same fetch-order layout.
- Next: read SPEC-v2 S3/S4 token grammar, then CODE.

## Task 2a — u12 shape plan (FLUSHED)

- SHAPE-P (only u12 class): p-periodic non-run input, p in 2..8
  (smallest such p), levels 1/5/9. Single-token new-dist no-H
  COMP: lit = first p bytes c-p RAW; tok = token_new(V1=p-1,
  mc=n-p-2, esc as needed) c1 REPEAT; len = [lit-extra?]+
  [len-extra?] c-lc RAW/REPEAT; dist = [p-1] (sb0, d=p) c1
  REPEAT. bo=11+p+lenB, fo=bo, footer(1,lc,p,1), END.
- SPEC PIN: S3.10 N35 `7f`+`00` (mc31 ml33) = token_new(1,31)
  = period-2 n=35 EXACTLY (mc=35-2-2=31, V1=1). Oracle emits
  this class. N34 `74` (len20) confirms token_new bytes.
- Accounting (forced by M10/M11 pins): first token consumes
  V+1 lits (u9: 0+1=1; u10: n-1+1=n); total=p+(n-p)=n exact;
  C13 d=p<=w=p pass; C18 consumed p==litc exact.
- Parse proof (single take at p): backext none (base 0); long
  takes; L5-short dl=-1 takes; L9-short falls to cost; +1hash
  cost ALWAYS stays (Dlen=-1,extralit=-4,Δbitlen<=+3 -> <=-5);
  +1/+2rep0 KILLED by gate G4 (2B-head dead at p,p+1,p+2);
  floors via u3_take_floor_ok (L1 fresh6 nominal Q34, L5/L9 3).
- Finder determinism (Q26/Q31 EXACT, no guessing): per-table
  slot check — every insert (i,H) aliasing a live query slot
  must have i==0 (q=0 -> d=p; head-verify passes by period).
  Any i>=1 alias -> RAW fallback. Dual-hb (n, n-p, U12-HB).
  L1 needs h1 live (n>=p+7); L5/L9 h3 live (floor-implied).
- L0 excluded (litonly non-run always TIER-2-vetoes: fo+10 =
  n+20+lenB > n). seq/text cells need Huffman (still open).
- Gates: comp_keep(D=n,fo,fo+10,n,n,bo,p,first=1). Minimal
  fire p=2: n>=23 (fo=13). L1-VIS S=0 (+1 conv) assumed pass.
- GAPS carried: U12-P0 (pos0 inserted), U12-L1VIS, U12-HB
  (dual-checked), R-002 F5 (assumed none), L9 low-alpha
  splits, L1 floor nominal-6 (Q34 envelope (3,7]).
- Byte-freeze: want_comp is_run-true path + L0 path + emit
  call sites untouched; u12 fires ONLY on !is_run (old
  return-0 site) and encode 3-way keeps run/L0 arms first.

## Task 2b — implement SHAPE-P (FLUSHED)

- Fwd decls: u12_want + u12_emit (u9 block). want_comp: !is_run
  arm now returns u12_want (was 0). Encode seam 3-way (L0 arm,
  run arm, u12 arm). Seam comment updated. No other lines.
- Appended u12 section (~270 lines): period, rep2_live, LE
  load, h1/h2/h3 (u2-dup consts), slots_clean (dual-hb exact
  per-table slot agreement, L1 h1-only + G6 n>=p+7),
  layout (len extras [lit?]+[len?], mode_trivial, bo=11+p+
  lenB, fo=bo), want (level/floor/G4/slots/layout/comp_keep),
  emit (header + lit RAW + tok + len + dist sym + footer
  (1,lc,p,1) + END, invariant-checked).
- Compile: -fsyntax-only PASS + -c PASS, zero warnings
  (-std=c11 -Wall -Wextra). No scratch left.
- Next: probe (byte-freeze runs + SHAPE-P COMP + E1 replay).

## Task 3 — byte-freeze check on run corpus (FLUSHED)

- Throwaway probe via stdin (no .c written), binary repo tmp/,
  deleted after. Probe-local E1 replay (coherence only, same
  spec reading; C7 caveat stands, oracle cells at merge).
- run22/e05 -> 23B EXACT u11 bytes (memcmp incl 0x07). run300
  e05 27B tok 0x07. run22/run300 e00 tok 0xC0. run21 RAW 27B.
  run64 COMP all 4 levels. enc1 7B RAW. seq22 RAW 28B.
- VERDICT: u9/u10/u11 paths byte-frozen (code + bytes).

## Task 4 — self-check COMP rate up (FLUSHED)

- altAB n=22 RAW (TIER-2 veto, all 3 levels); n=23..1000 COMP
  + E1-replay exact, levels e01/e05/e09, zero fallbacks.
- N35 pin HOLDS: altAB35/e05 tok @off11 = 0x7f, lenextra
  @off12 = 0x00 (S3.10 `7f`+`00` mc31 ml33 exact).
- period7 n=28 RAW (TIER-2); n>=29 COMP + replay exact.
- p=3/4/5/6/8 n=100 COMP + replay exact. L0 periodic RAW.
  G4 negative: "AABA"100 RAW (rep2-live kill confirmed).
- Determinism + caps (23->0, 24->24 on altAB23) hold.
- COMP-rate /10n (run,altAB,p7,seq,text): L0 10,0,0,0,0;
  L1/L5/L9 10,9,7,0,0. Periodic delta: 0->16 COMP cells per
  level (altAB 9 + p7 7); runs unchanged; seq/text still RAW
  (need Huffman/scheduler, out of no-H scope).
- 85 checks, 0 fails.

## Task 5 — compile-check (FLUSHED)

- `cc -std=c11 -Wall -Wextra -fsyntax-only` PASS + `-c`
  PASS, zero warnings. Probe link build: 1 unused-var
  warning in THROWAWAY probe only (deleted); deliverable
  file warning-free. No scratch left. No commits.

## Remaining gaps + merge notes

- SHAPE-P LIVE: p-periodic (2..8) non-run COMP at 1/5/9.
- Still open (not mine): seq/text general COMP (Huffman lane/
  bit packer + scheduler + R-100 general fo); L0-62881 cap
  (rank-4); DEC-MTF (rank-1); M1-REVERT (rank-3); R-002 F5
  (assumed none here); U12-P0/U12-L1VIS/U12-HB/L9-low-alpha
  (noted in section comment); L1 floor nominal-6 (Q34).
- Merge: COMP-VERIFY re-run decides byte-identity on altAB/
  period7 cells (expect flips RAW->COMP, ident iff oracle
  shape matches SHAPE-P fetch-order/modes/counts).
- VERDICT: SHAPE-P emission LIVE + wired + self-proven (85/85).
  Byte-identity NOT claimed (S5.9.a; gaps above).
