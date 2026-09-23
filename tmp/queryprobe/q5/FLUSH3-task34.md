# Q5 FLUSH3 — Task-3 B1/B2/B3 + Task-4 N-regime/discriminant DONE

Cumulative oracle decodes: 3652 (mint 217+81+324+91_RT + subleg 750+1046
+ b1edge 494 + s01ctx 118+512 + t1cell 19; per-process counters summed).
0 crash, 0 nondet, 0 timeouts — every verdict deterministic.

## (b) B1-RANGE edges — ANSWERED (2 shapes bisected + misfire mechanism)

07-run single-token (true L-extra @11, token 07=rep0+len-esc):
- n=33 (Lnat=23): accept=[23,0xFE] SAME-clamp; floor knife-edge (22 REF);
  cap NONE in u8 (0xFE ok); 0xFF REF (u32-chain overrun).
- n=65 (Lnat=55): accept=[55,0xFE] SAME; floor knife-edge (54 REF); same cap.
- Rule: floor=exact-native (no undershoot ever), overshoot clamped to ds
  (S4.4 term-clamp); 0xFF refuses (extension overruns 1B lens stream).
C0-multitok (sp3A-n512-35B, b10=c4, bo==fo, dc0, noHuf):
- Native @11=0x41=65 ACCEPTS though P1-range=[508,540] => a fixed-offset
  @11-as-L B1 arm MUST refuse this valid (parse-proof + 1 confirm).
- @11 8/8 values ok DIFF => @11 is pure DATA here, not an L-field.
- MISFIRE MECHANISM (oracle-side): B1's fixed-offset L-read parses a data
  byte as L on multi-token RAW shapes => bogus out-of-range => refuse.
  Predicts R10's 21 B1-valids are multi-token (tc>1) shapes. u6x fix: arm
  B1 ONLY on single-token (tc==1) + tok-pattern + L-form shapes.

## (c) B2/B3 EXCLUSION — ANSWERED (both excluded as valid-refuse paths)

- B2 (data-value refuse): NO. Rep-byte@9 5/5 DIFF-ok (run + multitok);
  multitok @12 5/5 DIFF-ok; S1 L1-tail DIFF-ok; S1 L0[9] 4/4 ok (FREE);
  S1 L0[1] 4/4 REF = EXACT-structural (P1 A6 re-confirmed, correctly strict).
  Data bytes decode through; no valid routes a B2 refuse.
- B3 (index refuse): NO on B1-side (bo==fo => zero index bytes exist;
  parse-proof, nothing to validate/skip). YES-live on Q1-side: S1 index
  flips 5/5 REF, idx-zero REF, ib-low3-clear ok SAME (P1 B3 re-confirmed:
  sum-validated, pads/low3 ignored). Valids carry good indexes => no route.

## (d) N-REGIME confirmation — ANSWERED (confirm + 4 corrections)

- CONFIRM: 09/low2/N=1/{01,10} (S1, s01ctx-n100) + T=0-loose-L0[8] + T-gated
  L0[4] reproduce P1/Q3 s01-cell; 0214-structured class (S7 positional).
- CORRECT (same-led multi-regime; led alone never keys N):
  41-led: N=3 (S3 51B + S9 75B IDENTICAL maps; length-independent) vs Q3 N=4.
  91-led: dual (01x1,11x1) (S2) vs Q3 N=3-pinned.
  02-led: count-type EXISTS (S8 dual non-00x6+11x4) vs Q3 structured-only.
  09-led: L0-sets split by L0[6] (00=>A2 popcount-2/A3 {2,4,a,c};
  one-hot=>P1 sets) inside the SAME N-regime.
- Verdict: R10's 26 span MANY cells; (led,N) combos absent from Q3
  (41/3, 91/2, 0222/count) sit OUTSIDE Q3-QA cells; same-cell ones
  (09/low2/1) sit outside P1's L0 sets. Port's s01-gate over-fires both ways.

## (e) Discriminant — ANSWERED (keyed table YES, universal byte NO)

- REV-analogs on s01ctx-n100: N-kill->00 REF (s01/s04/s09/s15/s07sp class);
  L0[8]->00 REF (s02 class). Legs live; 8/8 P1 rows re-explained in-ctx.
- No SINGLE byte separates (proof: s02 passes N/fails L0[8]; N-kills pass
  L0/fail N; same-led pairs share bytes across regimes).
- Minimal = keyed conjunction: [L0[0..9] matches KNOWN-regime key] AND
  [that regime's (count/positional + L0[4]-set + L0[8]-set) rule FAILS]
  => refuse. s01-ctx bytes: heads(7) + L0[4]+L0[8] + L0[6]nonzero +
  L0[1,2,3,5,7]=00 + L0[0]=09 (~13 bytes); L0[9] excluded (FREE, n=256
  re-confirmed); other ctxs per Task-2 tables. Unknown ctx => SKIP (no gate).
- A5 CORRECTION: L0[6] FULL n=255 = NONZERO (not one-hot-8) in s01ctx-n100
  (active@H1/all-00-inactives ctx) — P1 one-hot is ctx-narrower. u6x must
  gate L0[6] as nonzero-only, never one-hot.

Files: probe_b1edge.py/res_b1edge.txt, hunt_s01ctx.py, probe_s01ctx.py/
res_s01ctx.txt, probe_s01full.py/res_s01full.txt, probe_t1cell.py.
NEXT: Q5-ANSWERS.md + verdict (task 5).
