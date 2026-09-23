# GAPLOG-u7 — P0-R7R1-FIX: u6x over-fire on 51B e00 battery shapes (IN PROGRESS)

Base: impldec/lzmesh_dec.c (M36 u6x-final, 1879 lines) == u6y_work/dec_m36.c (diff IDENTICAL).
P0: 29 DEC_A e00 rows, oracle 51B COMP valid n=50..100, port rc=10 refuse (DIVERGENCE-R7 §D).
Plan: (1) REPRO 29/29 on lane + M36-freeze; (2) TRACE gate over-fire (Q1/B1/C16/C19?);
(3) narrowest FIX honoring S3.10/oracle-accepts (Q12 CC accept; Q8/Q13 frozen/floors refuse);
(4) PROOF R7R1-29 + R10-47 + REV-8 + Q8-census-30 + CC-vectors + PINSET-124 + m24 + freeze-diff + compile.
c19 FROZEN. No commits. Storm guard: flush after EVERY task.

## FLUSH1 — reads batch-1 (R7 + u6x + Q1/B1 text)
- R7 READ: DIVERGENCE-R7 + RUN-R7 + dec_triage.log (29 rows, per-sel e00-only, sizes 50..100,
  kinds edge5/random7/runs7/zeros10, ALL olen EXACTLY 51 tag01, redrive 29/29 CONFIRM).
- Boundary census (R7 §D): 470 e00-51B oracle streams; port refuses 29 / accepts 441
  (89 RAW-51B tag00 + 352 COMP-51B tag01). Same-12B-header pairs split accept/refuse
  (s00-n56-runs-v1 ACC vs s10-n56-random-v1 REF) => discriminator deeper than byte 12.
  Zero 59B/75B rows: F9c 59/75 ctx-arm holds. All 29 also ENC_DIFF (E1 overlap).
- GAPLOG-u6x READ (full F1..F10b + VERDICT LIVE): HUNK-A 51B keyed N-only repair
  (in-key: led09/L0[4]=02/L0[6]=00/L0[8]=02/L0[5] in {00,04,08}, refuse iff tag11/N!=1);
  59/75 ctx-arm triples (04,02,00)/(12,00,00); HUNK-B B1 tc==1 narrow.
  Carried gap (3): keyed-context sets exact-observed n=small -> revisit on new N-evidence.
  ==> R7R1 is EXACTLY that carried gap firing (or a NEW 51B context outside the key).
- Q1/B1 TEXT captured (dec.c L490-822): Q1 shape-gate dc0+huf+10/2B(=51B); F7-pre-gate +
  F10a8 keyed N-only (L555-602); F9 59/75 arms (L614-633); exactly-N want=1/2 (L634-656);
  51B L0 A2-A6 legs (L671-732). B1 first-block + bo==fo + no-Huf + dc0 + all-RAW modes +
  tc==1 + tok C0-set + L-range (L747-822).
- FREEZE-CHECK: lane dec.c vs M36 dec_m36.c => IDENTICAL (diff -q). Lane==freeze baseline.
- Next: (a) SPECFINAL-v2 §§1.6,3.10,4.4,5.13 + S4.4/S3.12; (b) build lane+M36 redrive
  harnesses; (c) extract 29 oracle blobs via dec_triage.py recipe; (d) REPRO redrive.
## FLUSH2 — TASK1 REPRO GREEN 29/29 x4 (spec + harness + redrive)
- SPEC READ (allow-list): S1.6 (NULL-scratch equiv/determinism), S3.10 (length codec,
  C16 runs before copy), S3.12 (recents init/MTF/carry), S4.4 (copy/clamp/overlap).
  NOTE: S5.13 does NOT exist in SPECFINAL-v2 (S5 ends S5.9); Q8->S2.4/Q12->S2.5/Q13->S4.3
  line-pointers noted from grep only (sections NOT read, outside allow). Fix constraint
  Q12-CC-accept / Q8-Q13-refuse honored via proof vectors, not spec text.
- HARNESS: u7_work/ redrive_lane (../lzmesh_dec.c) + redrive_m36 (../u6y_work/dec_m36.c),
  cc -std=c11 -Wall -Wextra, both CLEAN zero warnings. redrive.c + lzmesh.h shim copied
  from u6x_redrive/ (allowed u6x record). Zero portrepo contact.
- VECTORS: run/vectors/*.bin are RAW inputs (n bytes), NOT oracle blobs (s37 vector 50B
  vs repro 51B DIFFER). 29 oracle blobs extracted from oraclecache/e00.zip via
  dec_triage.py recipe ({iid}.e00.bin) -> u7_work/r7r1/. Repro bin == extracted s37 blob
  (MATCH). All 29 blobs len 51 tag 01 asserted.
- REPRO (repro_r7r1.py, CLI-only oracle/port): oracle rc0:len-n 29/29, bin-port rc10:0
  29/29, lane ret0 29/29, m36 ret0 29/29. Byte-exact oracle side per dec_triage.log EXACT.
- TASK1 DONE. Next: TASK2 TRACE (gate-trace over-fire on lane).
## FLUSH3 — TASK2 TRACE COMPLETE (Q1-sole-refuser + L0[8] discriminant)
- GATE-ID (C ground truth, scratch copies): q1off => 29/29 ACCEPT exact (ret==n);
  b1off => 0/29 change (still refuse). Q1 SOLE refuser. B1 uninvolved (bo=11!=fo=40
  shape-SKIP on all 29). C16/C19/replay uninvolved (downstream decodes 29/29 clean
  once Q1 lifted). Sim (trace_r7r1.py, mirror of L495-822) matches C on all 29:
  legs N-tag11 x9 / N-0-want1 x10 / N-2-want1 x9 / A-zero x1 (s16 b7=0x80).
- ALL 29 carry s01-SIG L0[4..6] (F7 pre-gate ARMS) + uniform frame ds=n/bo=11/fo=40/
  modes=0x4a/cnt=[1,1,n,0]/huf/51B-shape (frame fields do NOT discriminate; same frame
  on accepted + REV-8 + R10-valids). F7 assumption "sig <=> s01-context" REFUTED:
  oracle accepts sig-L0 with N in {0,1,2} + tag11 + A-violations.
- WHY 441/470 ACCEPT: 89 RAW-51B tag00 (no COMP/Q1 path) + 352 COMP-51B: 288 non-sig
  outofkey-SKIP + 30 keyed N=1-OK + 34 sig full-path-OK (all N=1 + A-pass). Lane redrive
  ACC51 352/352 accept (sim validated). R10-47 47/47 accept. REV-8 8/8 refuse (legs
  match u6x record: 3 sig-path N/N/A6 + 3 keyed N-kill + 2 ctx 59/75).
- DISCRIMINANT = L0[8] (Q3 "L0[8] dominant" confirmed): R7R1-29 b8 in
  {00,06,07,08,18,38,48,50,58,68,80,86,b0,c0,d0,e4,f0} (never 02); REV8-sig b8 in
  {02,00,02}; accepted-sig-34 b8 = 02 x28 (all N=1) + other x6 (all N=1); accepted-sig
  b8=00 x0. Near-miss pairs: s12n100/s22-vs-REV8-s01 + s36-vs-REV8-s04 differ ONLY at
  b8 (06 vs 02). Same-12B pair: s00-n56-ACC non-sig (L0[4]=00) SKIP vs s10-n56-REF sig
  (L0[4]=10, b8=48, N=2) N-FAIL. H4 contradictions in ACC51: ZERO.
- H4 RULE (evidence-forced, narrowest): sig-L0: b8==02 -> full path UNCHANGED (28 acc
  OK + s01/s04 N-FAIL kept); b8==00 + N==1 + no-tag11 -> FAIL (s02-m31 A6 kept; 0 acc
  affected; non-sig b8=00/N=1 acc x1 proves A6 is sig-only); else SKIP (29 R7R1 + 6
  acc-sig-other -> downstream accept). Non-sig branches UNTOUCHED (keyed 3 REV8 + 30
  acc intact). 59/75/B1/c19 UNTOUCHED.
- TASK2 DONE. Next: TASK3 FIX (cut H4 hunk in lzmesh_dec.c Q1 gate).
## FLUSH4 — TASK3 FIX CUT + SMOKE GREEN (H4 live in lane)
- HUNK: lzmesh_dec.c lz_u6v_q1_gate is51 sig-branch (post-edit ~L602-652): b8==02 ->
  fall through full path UNCHANGED; b8==00 + N==1 + no-tag11 -> FAIL (A6, verdict-ident
  to full-path A-b8z); else SKIP. Pure-gated insertion (full path below byte-untouched);
  verdict-monotonic (every post-fix FAIL fails pre-fix too). Non-sig/59/75/B1/c19 untouched.
- COMPILE: -fsyntax-only + full link, -std=c11 -Wall -Wextra => CLEAN zero warnings.
- SMOKE (redrive_fixed): R7R1-29 29/29 ACCEPT exact + REV-8 8/8 REFUSE + R10-47 47/47
  ACCEPT exact. Zero REV-8 reopen.
- TASK3 DONE. Next: TASK4 PROOF (full sets + freeze-diff + verdict).
## FLUSH5 — TASK4 PROOF GREEN (FIX-LIVE)
- R7R1-29: 29/29 ACCEPT, byte-exact vs oracle CLI outputs (proof_b.py).
- R10-47: 47/47 accept, pre/post ret+bytes IDENTICAL 47/47.
- REV-8: 8/8 REFUSE (u6y vec-rev8; zero reopen). Legs: 2x N (b8=02) + 1x A6 (b8=00/N=1)
  + 3x keyed N-kill + 2x 59/75 ctx — all keep-classes intact.
- Q8-census-30: 18 pins / 30 oracle refuse legs REFUSE (PINSET B1 within 90/90).
  Q12-CC-accept / Q8-Q13-refuse honored: no fail-open (CC identical, census refuse).
- CC-vectors: u6y vec-cc 64/64 pre/post ret+bytes IDENTICAL (12 accepts, incl 6
  replicas byte-exact; twin-agreement property unchanged).
- PINSET-124: score_fixed.py (LIVE=fixed, RECON=untouched, own out12/) 90/90 OK,
  0 FAIL, exit 0 — matches frozen baseline exactly.
- ACC51-352: 352/352 accept, pre/post ret+bytes IDENTICAL (6 acc-sig-other flip
  path OK->SKIP, bytes unchanged).
- m24: GAP — needs port repo (out of wall; PINSET-R12's own gap note). No lane
  substitute exists in-wall (impldec has no unit harness). All other proofs green.
- FREEZE-DIFF (dec-only): vs M36 (u6y_work/dec_m36.c, sha be43628b == PINSET freeze):
  EXACTLY 1 hunk @@ -599,6 +599,55 @@ (+49/-0). c19 region + lz_c19_len_overlong_accept
  fn byte-IDENTICAL (shifted +49). Non-Q1-51B code untouched by construction.
- COMPILE: -std=c11 -Wall -Wextra -fsyntax-only + -O2 -c + 4 links => CLEAN zero warnings.
- Proof kept: u7_work/{repro_r7r1,trace_r7r1,trace2_acc_rev_r10,trace3_full,trace4_census,
  proof_b,score_fixed}.py + redrive*.c/h + r7r1/29 + acc51/352 + out12/score_full.txt.
  Frozen testlane binaries untouched (redrive_live/recon not rebuilt). No commits.
## VERDICT — FIX-LIVE (P0-R7R1 closed)
- 29/29 R7R1 ACCEPT-exact + REV-8 8/8 refused + R10-47 + ACC51-352 + CC-64 byte-frozen
  + PINSET-124 90/90 + freeze-diff 1-hunk + c19-identical + compile clean. Gaps carried:
  (1) m24 out-of-wall (port repo); (2) b8-key sets exact-observed n=small (same caveat
  class as u6x gap 3: b8=02/00 refuse-evidence vs 17 accept-b8 values) -> revisit on new
  N-evidence; (3) 62880B scratch-ceiling vector still absent (u6x gap 1, untouched).
