# GAPLOG-u17 — u16 multi-block verifier (M18 62881 rework)

Owner: enc-u17. Scope: `lzmesh_enc.c` u16 multi-block region ONLY
(appended u16 section) + this log. No other files. No commits.
Sources read: SPECFINAL-v2.md (S1-S7 + App A-E), AMENDLOG.md,
APPENDIX-E-AMEND2.md, APPENDIX-F-ADJUD.md (S4.2 T/R-pin + S3.12 dedup),
`portrepo/include/lzmesh.h`, `portrepo/DECISIONS.md` (MERGE-M1..M18),
`implenc/lzmesh_enc.c` (full, 1968 lines), GAPLOG-u16.md.
No search. No port src. No impldec. No evidence.

## Task 1 — reads + v2 rules (FLUSHED)

- Target: M18 = u16 53B 2-block emission LIVE but 62881 ROUNDTRIP
  NOT — self + oracle both fail-closed rc=10 0B (M18 legs 1+2),
  leg3 port-dec-oracle79 byte-exact (defect pinned u16 emit-side),
  leg4 62880 single 27B exact (frozen, do not touch).
- M18 merge: enc 1781->1916 (u16 4 hunks) ->1968 (u15 3 hunks,
  mid-window); dec untouched (u6k FINAL); gates green (unit 318/0,
  smoke PASS); M17 refusal grounds REPRODUCED on merged binary.
- u16 shape (GAPLOG-u16 + code 1804-1921): L0 runs
  n in (62880,65535] -> k=ceil(n/62880) even-split, each block
  u10-identical (litc=ds_i REPEAT, tok 0xC0, extra=ds_i-4,
  footer 1/lenB/ds_i/0, modes 0x09, bo==fo==16, 26B/blk) + END.
  62881 -> 31441+31440, 53B. Assumes per-block first-byte
  pre-emit on later blocks (S4.1 block-entry).
- v2 rules: S2.1 tags; S2.3 header ds u32LE@1 bo u16LE@5 fo u16LE@7
  len fo+10 + C2-C6 (fo<ds strict, bo<=fo, bo>=9); S2.5 footer
  5xu16 modes/tok/len/lit/dist + Q2 pack + C8-C12 (tok!=0,
  tok/len/lit<=ds, dist<=tok); S2.6 count0-RAW; S2.8 walk
  sum==n END-exact single-END; S3.10/Q5 escape + lit_run +
  total=(first?1:0)+sum lit_run+sum ml==ds; S3.9/Q6/Q17 tok;
  S4.1/Q18 first-byte pre-emit + first-block litc!=0; S4.3/Q14
  C18 consumed==litc (underuse rejects); S4.4 match-trunc;
  S4.2 R<=62880 per-block + multiblock >64K OK; S5.3 TIER-1
  D>fo per-block + TIER-2 outpos<=n; F-ADJUD R-D-B7 T/R-pin.
- Hypothesis: later-block pre-emit REFUTED (M17/M18 legs).
  S4.1/Q18 + S3.10 first?1:0 read as stream-first-block-only:
  first block 1+lit_run+ml (extra=ds-4), later blocks
  0+lit_run+ml (extra=ds-3). u16 later extra=ds-4 underuses
  litc by 1 -> C18 reject both sides. Oracle later shape
  (extra=ds-3) decodes (leg3). Fix in u16 emit only.
- Byte-freeze: u9/u10/u11/u12/u15 paths untouched; single-block
  n<=62880 frozen; n>65535 RAW frozen; new branch fires only
  L0 n>62880 (M12-doomed bytes).

## Task 2 — byte-verify 62881 vs v2 grammar (FLUSHED)

- Probe (stdin src, binary tmp/u17probe, zero warnings):
  L0 zeros-62881 e00 -> 53B 2-block COMP, ds 31441+31440 sum
  62881, single END exact, no trailing. Block splits even
  (31441+31440), footers 1/5/ds_i/0 modes 0x09, tok 0xC0,
  extra 5B each (31437/31436), bo==fo==16, 26B/blk.
- v2 framing PASS per-block: S2.1 tags 01/01/FF; S2.3 C2-C6
  (ds!=0, <=MAX, bo16>=9, bo<=fo, fo16<ds); S2.5 C8-C12
  (tok1, len5<=ds, lit=ds, dist0<=tok); S2.6 dist0-RAW;
  S2.8 sum==n END-exact; S5.3 TIER-1 ds>fo + TIER-2 52<=62881;
  S4.1/Q18 first litc!=0; S4.2 litc<=62880 per-block.
- Replay vs S3.10/S4.3/Q14: lit_run=extra+3. Blk0 extra31437
  lit_run31440 litc31441: 1+lit_run==litc (pre-emit PASS),
  0+lit_run!=litc (no-pre-emit FAIL). Blk1 extra31436
  lit_run31439 litc31440: 1+lit_run==litc (PASS iff pre-emit),
  0+lit_run=31439<31440 underuse-1 (FAIL iff no pre-emit).
- Verdict: bytes v2-clean ONLY under per-block pre-emit.
  Under stream-first-only (S4.1 Entry singular + Q18
  first-block-only gate + S3.10 first?1:0), blk1 C18
  underuse-1 -> encoder-side deviation, explains M18 legs
  1+2 (both reject) + leg3 (oracle later extra=ds-3 passes).
  Fix: later blocks extra=ds-3 (0+ds+2 trunc2).

## Task 3 — fix encoder-side (FLUSHED)

- Root: u16 later-block extra=ds-4 assumes per-block pre-emit.
  v2 reads stream-first-only: S4.1 Entry singular, Q18
  first-block-only lit0 gate (later lit0 legal => no later
  pre-emit), S3.10 total=(first?1:0)+... (+1 once, not per
  block). Later consumed=lit_run=ds-1 < litc=ds -> Q14 C18
  underuse reject both sides. Matches M18 legs exactly.
- Fix (u16 section only, 5 edits): header comment re-pinned;
  new lzmesh_u16_l0_later_layout (u10 mirror, rest=bs-3);
  want + validate + write branch i==0->u10 (rest bs-4) else
  later (rest bs-3). First-block bytes unchanged; later lenb
  +1 (62881 blk1 FF CC->CD, 31436->31437); sizes/fo/modes/
  END unchanged (53B).
- Proof post-fix (probe): blk0 ds31441 extra31437 cons31441
  C18=1 trunc2; blk1 ds31440 extra31437 cons31440 C18=1
  trunc2; sum62881 END-exact; C2-C6/C8-C12/TIER-1+2/Q18/S4.2
  all PASS. Lane self-consistent per v2 grammar.
- Clauses: S4.1/Q18 (first-only pre-emit), S3.10/Q5
  (lit_run=extra+3, first?1:0), S4.3/Q14 (C18 exact),
  S4.4 (match trunc2), S2.3/S2.5/S2.8/S5.3 (framing kept).

## Task 4 — byte-freeze check (FLUSHED)

- Code: u9/u10/u11/u12/u15 bytes untouched (5 edits confined
  to u16 section; want/emit arms already dispatch L0 n>LITMAX
  to u16; later_layout new, u10 verbatim for i==0).
- Bytes (freeze probe 22/22 PASS): enc0 1B ff; enc1 7B;
  e00-run22 23B 0xC0; e05-run22 23B 0x07; run21 RAW 27B;
  altAB35 e05 25B 0x7f; L0-258 23B / L0-259 27B / e05-265
  27B escape steps; L0-62880 single 27B END-exact (frozen);
  L0-62881 53B; L0-65535 53B; L0-65536 RAW 65542B; bare0 0;
  e02 0; e05-62881 single 27B (litc=1 unaffected).
- Changed bytes ONLY: L0 (62880,65535] later-block lenb +1
  (M12-doomed, rejected both sides pre-fix). 65535 C18
  1/1 both blocks (32768+32767, ex32764 both, trunc2).
  Determinism + NULL==explicit + cap52->0/cap53->53 PASS.

## Task 5 — compile-check (FLUSHED)

- `cc -std=c11 -Wall -Wextra -fsyntax-only` PASS zero
  warnings. `-c -o` PASS zero warnings. 3 probe link builds
  zero warnings. Scratch removed (3 probes + .o). No commits.

## VERDICT

- ENCODER-SIDE FIX LANDED: u16 later-block extra ds-4 -> ds-3
  (S4.1 stream-first-only pre-emit; Q18/S3.10/Q14/Q5).
- 62881 now v2-clean lane self-consistent: 53B 2-block,
  C18 1/1, trunc2/2, sum==n, END-exact, all gates PASS.
- Expects merge compverify: port-dec-port53 + oracle-dec-port53
  flip rc10 -> rc0 byte-exact (M18 legs 1+2); leg3 stays PASS.
  Byte-identity vs oracle 79B NOT expected (2-blk vs 3-blk
  split schedule, G8 open). No decoder change needed.
