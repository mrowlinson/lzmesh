# GAPLOG-u9 — COMP enabler (run-shape no-H COMP + want_comp flip)

Owner: enc-u9. Scope: `lzmesh_enc.c` sel-fix + u9 run-COMP section +
`want_comp`/encode-seam rewire + this log. No other files.
Sources read: SPECFINAL-v2.md (S1-S7 + App A-E), AMENDLOG.md,
`portrepo/include/lzmesh.h`, `portrepo/DECISIONS.md`,
`implenc/lzmesh_enc.c` (full), GAPLOG-u1/u2/u3/u4/u4b/u4d/u5/u6/u6b/u7.
No search. No port src. No evidence. No commits.

## Task 1 — reads + v2 rules (FLUSHED)

- S5.3: TIER-1 COMP iff D>fo (D==fo->RAW); TIER-2 keep iff pre-ff
  outpos<=n; no size compare. Terminator single-final-block: none
  (S3.13 tc1 shape has none).
- S5.5: 0->RAW; all-equal->REPEAT; 8n<=n+73 (n<=10)->RAW; HUF
  rollback iff bits>=8n. Count-1 streams trivially all-equal->REPEAT.
- Q1 (S2.3): tag(1)+ds u32LE@1+bo u16LE@5+fo u16LE@7; len fo+10;
  C2 ds0 / C4 bo<9 / C5 bo<=fo / C6 fo<ds strict.
- Q2 (S2.5): modes lit|tok<<3|len<<6|dist<<9; counts tok,len,lit,dist.
- Q17 (S3.9): new-dist len_short 0..31 in token bits 4:0 (bit5 new
  flag, 4:3 len-hi); sel3 accept/never-emit. Rep: short 0..6/7-esc.
- Q18 (S4.1): first-block litc==0 rejects; first byte = literals[0].
- Q20 (S1.3): entry full-form only; interior bare post-strip.
- S3.3: no-H bitstream legal (S3.2); empty case bo==fo==16 (S3.13).
- S3.10 (Q5/Q6): escape rest<=254->1B else ff+u32LE; rep 7-esc.
- S3.13+S3.3 numbers lock no-H layout jointly: 9 hdr + 7 payload
  (lit1R->1B + tok1R->1B + len5RAW->5B + dist0->0B) + 10 foot = 26
  + END = 27B; bo==fo==16. Order in [9,bo) = fetch order (lit,tok,
  len,dist) per Q2/S3.6 — INFERENCE U9-R1, single-flip site, merge
  confirms with 1 oracle cell.
- Run-n shape (derived, all-equal byte B, n>=22): lit[B]/c1/R,
  tok[0x47]/c1/R, len[rest=n-10]/c1/R (n<=264) or 5B/c5/RAW
  (n>=265), dist/c0/RAW. Total = 1+0+(n-1) = n. Replay traced
  clean under E1 order (C13 d=1<=w=1; C17/C18/C19-20 exact).
- L0 excluded (parse row: no match finding); L1/L5/L9 share one
  run parse (S5.9.a non-parity; L1-VIS pos-1 nuance -> U9 gap).

## Task 2 — merge items resolved (FLUSHED)

- M1 entry-strip/interior-bare: VERIFIED conformant, no code change.
  encode checks level_ok(full) -> strip -> bare; want_comp takes
  bare via level_parse_ok (dead-safe on full-form). Entry-agnostic
  below strip: works whether coordinator keeps lane full-only or
  merge M1 dual-accept. lzmesh.h bare docs = coordinator O3/O4
  (outside WRITE-ALLOW).
- M2 sel mapping: FIXED. u7_token_rep/new lit mask &7->&3 (2-bit
  grammar; old mask overflowed/dropped bit8 for lit>=4).
  u4_token already &3. u4_sel(new)=4 documented partial (short<8
  only); new-dist short>=8 must use u7_new_sel/u7_token_new.
  Behavior-preserving on legal lit 0..3.
- M3 keep-gate design: comp_keep takes measured (D,fo,outpos) from
  u9 run layout (measure-then-gate; R-100 sidestep for runs):
  D=ds single-block (U9-R3), outpos=fo+10 pre-ff, litc=1 first=1.
  No size compare (S5.3).

## Task 3 — want_comp wiring + run emitter (FLUSHED)

- want_comp rewired: bare {1,5,9} only (L0 excluded, S5.7c) ->
  NULL/n<=1/>MAX reject -> is_run scan -> run_layout -> comp_keep.
  Non-run/small/large all fail-safe 0 -> RAW fallthrough.
- encode seam restructured: want_comp!=0 -> u9_run_emit (cap-checked,
  0 iff short, never partial); ==0 -> u1 RAW untouched.
- u9 section appended: is_run (early-exit scan), run_layout
  (lenB/modes/bo/fo via mode_trivial+modes_pack), run_emit (Q1
  header + fetch-order payload [U9-R1 flip site] + Q2 footer + END).
  Fwd decls before seam (C11). Scratch-free, alias-safe, no statics.

## Task 4 — self-check COMP bytes + roundtrip (FLUSHED)

- Throwaway probe via stdin (no .c written), binary repo tmp/,
  deleted after: 293/293 ALL-PASS, probe build zero warnings.
- COMP-byte proof: run22 'A' E05 -> 23B tag 01, ds22 bo12 fo12,
  payload 41 47 0C, footer modes 0x49 counts 1,1,1,0, END exact.
  run300 -> 27B modes 0x09 len ff 22 01 00 00. run5000/265/100/
  zero64 all COMP + replay-roundtrip clean.
- Roundtrip = probe-local minimal no-H replay (same spec reading;
  coherence, NOT independent oracle — oracle contact forbidden).
- Gates hold: run21/10/15/9 RAW (TIER-2/shape); L0 RAW; non-run
  RAW; enc0/enc1/Q20/Q21/scratch vectors intact; sel 128+96 cross
  identical; cap22->0 cap23->23; determinism + NULL==explicit.
- No scratch left, no commits.

## Task 5 — compile (FLUSHED)

- `cc -std=c11 -Wall -Wextra -fsyntax-only` + `-c -o /dev/null`:
  both PASS exit 0 zero warnings. Probe link build also clean.

## Remaining gaps + merge notes

- U9-R1 payload order lit,tok,len INFERRED (fetch order, Q2/S3.6);
  single-flip site marked in run_emit. 1 oracle cell decides
  (oracle-decode run22-COMP; on reject try tok,len,lit,dist etc).
- U9-R2 footer LE assumed (G-FOOTEND; Q25 convention backs).
- U9-R3 TIER-1 D-def: D=ds single-block assumed (R-100 sub-case).
- U9-L1VIS: pos-1 rep0 take assumed for L1 (S=0 chain nuance);
  shared L1/L5/L9 run parse is S5.9.a posture, not byte-identity.
- L0 run-COMP (Apple literal shape tok 0xC0) NOT implemented; L0
  stays RAW (valid non-parity).
- General COMP still blocked: scheduler, R-100 general fo, R-002
  F5, Huffman lane/bit packer. Non-run inputs unchanged (RAW).
- MERGE WARNING: port decoder is COMP fail-closed (MERGE-M4); landing
  run-COMP flips run cells from ENC_DIFF to port-roundtrip-0 until
  decode lane lands. Coordinator gates merge timing.
- VERDICT: run-shape COMP emission LIVE + wired + self-proven.
  Byte-identity NOT claimed (U9-R1/R2/R3 + rows above).
