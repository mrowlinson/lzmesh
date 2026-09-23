# GAPLOG-u6y — B2-OVERLONG-REFUSE adjudication + fix attempt (IN PROGRESS)

Base: impldec/lzmesh_dec.c (u6x-LIVE, 1879 lines / 68842 B) + GAPLOG-u6x
(F10b VERDICT LIVE). R20 defect: B2-OVERLONG-REFUSE — 0/9 replicas +
4/29 twin-diverges on M36 vs R19 6/6+13/13 on M35. Brief suspects HUNK-A
keyed-ctx N-refusal (UNPROVEN). Wall: SPEC-v2 + lane + R20-round + ANSWERS
only; Q8 ABSENT (q8/ ENOENT — Q8-owed); redrive of own-rig artifacts OK.
Write-allow: u6y region + HUNK-A/B1 regions ONLY; NEVER c19; no commits.

## FLUSH1 — task-1 reads + static mechanism analysis (UNPROVEN, trace owed)

- R20 READ: forge = rebuild_with_len(comp, FF+u32le(u)+ln[1:]), counts
  FROZEN (FLIP forge: 35B tag01 ds31 bo=fo=24 modes0 counts 3/3/5/0).
  Twin-control (1B rebuild) ACCEPTS byte-exact. M35-accept SECOND-HAND
  (R19 record; first-hand M35 replay wall-blocked). M36-T5 has NO B2 leg.
- DECISIONS READ: M35 = lane+c19(16 lines+wire)+M23, wholesale cp;
  M36 = lane+u6x+M23, wholesale cp, diff EXACTLY H1+HUNK-A+F9c+H2+HUNK-B
  +M23 (118 lines). Port-M36 (1879/68842B) == lane file (1879/68842B):
  port-M36 BEHAVIORALLY IDENTICAL to lane (1 comment line residual).
  M35-T5 c19: 5 forges + 5 twins + 2 floors, port+oracle 12/12 ACCEPT.
- CODE READ (dec.c Q1@490-734, B1@747-822, fetch@1127-1274, c19@1294-1362,
  replay@1489-1641, comp_block@1646-1688, end_checks@276-297):
  call order = B1-gate (pre-fetch) -> fetch [Q1-gate iff fo!=bo|huf] ->
  replay [c19 wire inside decode_len 5B path] -> C17-C21 end checks.
  c19 predicate always-accept (u6q u<=254 FAIL leg dead). C19 end check
  is len_used==len_count EXACT (no over-long tolerance anywhere).
- STATIC PREDICTION (to be trace-proven, NOT assumed): on R20 forges
  (bo==fo, modes0, cnt0=3): B1 SKIPs (HUNK-B tc!=1); fetch takes the
  any_huf==0 && fo==bo early-return (Q1 UNREACHED); replay hits the 5B
  path needing 5 len bytes with ss[1].n=lenc=3 -> ss_byte bounds FAIL
  (C16) + C19-exact can never pass (5+rest != lenc, off by 4 ALWAYS).
  Gates CANNOT discriminate native-vs-forge (gate inputs identical:
  lanes/bo-fo-equality/modes/counts/tok-bytes all same; only len-lane
  bytes + bo/fo +4 differ). If trace confirms: brief's HUNK-A premise
  is WRONG; refusal is pre-existing C16/C19-structural, IDENTICAL on
  M35 (same fetch/replay) -> R20 "REFUTE" = forge-method drift
  (frozen counts), NOT a u6x regression. R19/c19b/M35-T5 accepts were
  count-consistent forges (else C19-math forbids them on ANY tree).
- Next: build lane CLI + mint natives (frozen enc, input-only) + forge
  exact-R20 battery + gate-trace + M35-recon (strip-u6x COPY) A/B +
  count-consistent (lenc+=4) forges. VERDICT iff proof complete.
## FLUSH2 — task-1/2 MECHANISM PROVEN (brief premise REFUTED, no fix applicable)
- Harness: u6y_work/redrive_y(.c) + dec_m36.c (COPY of live file) builds
  C11 -Wall -Wextra CLEAN. Natives minted via frozen M36 enc (input-only;
  enc byte-frozen = M35-identical; NO port-dec contact except 2 vectors
  for cap-artifact check, run-only). 83-vector exact-R20 battery
  (transcribed b2_durable.py): natives 12/12 ACCEPT byte-exact on lane.
- REPRO: lane reproduces R20 port-side VERBATIM at ds-cap: replicas 0/9
  + twins 25/29 with diverges EXACTLY u=2,3,4,18 (at cap=70000: 26/29,
  u=18 agrees-refuse). u=18 1B-twin is a CAP ARTIFACT: lane@cap31
  ACCEPTS 31B BYTE-IDENTICAL to port output (out/port_v057.out); at
  cap70000 full decode fails end checks. Port output != raw (prefix
  accept). R20's u=18 diverge rides port_cli's ds-cap, not code.
  port-dec IDENTICAL to lane-dec on both probed twins -> port-M36 ==
  lane behaviorally (supports merge record: residual = 1 comment).
- GATE-TRACE (instrumented COPY, all 9 replicas): B1 v=OK(SKIP) x9
  (cnt0=3/4/2, HUNK-B skip); FETCH-PATH NOLANES x9 (Q1 UNREACHED: zero
  Q1-ENTRY/Q1-KEY lines — HUNK-A NEVER RUNS); LEN5B-BOUNDS (n=3/4/2,
  used=1) x9; REPLAY FAIL x9. Refusal = ss_byte bounds in decode_len
  5B path (C16-class, u6b/u3 fetch-replay, pre-existing). NO u6x hunk
  fires. Brief's HUNK-A premise REFUTED by trace. Both suggested fixes
  INAPPLICABLE: c19-first reorder / HUNK-A over-long guard are no-ops
  (no gate refusal exists to reorder/guard; gates can only add
  refusals, never convert the downstream structural refuse to accept).
- M35-RECON A/B (COPY minus 5 u6x hunks, builds clean): R20 battery
  83/83 ret+bytes IDENTICAL to M36-lane (0/9, 26/29, same diverges).
  ZERO M35->M36 delta on B2 shapes. Recon VALIDATED as true pre-u6x:
  R10-47 recon 0/47 on recon vs 47/47 on lane (P0 over-fire restored
  by strip). u6x changes behavior ONLY where gates arm (R10-class).
- ROOT CAUSE: R20 forges are count/form-MISMATCHED (5B form needs 5 len
  bytes, lenc declares 3/4/2; C19-exact off-by-4 ALWAYS) — a shape class
  NEVER accepted on ANY tree (C19-math forbids on M35 too). R20's
  equation R19-accept => must-accept is broken: R19's 3 over-long
  accepts + c19b V-c19/G_OVL + M35-T5 12/12 (incl oracle) CANNOT have
  been frozen-count forges. B2-OVERLONG-REFUSE = R20 forge-method drift
  (missing lenc+=4), NOT a u6x regression. Oracle verdict on
  frozen-count forges is wall-blocked (Q8-owed): if oracle refuses ->
  M36 CORRECT, zero defect; if oracle accepts -> real gap in BOTH
  trees needing fetch/C19 tolerance (OUTSIDE u6y write-allow, and
  still not a u6x regression).
## FLUSH3 — task-3/4 proofs + freeze + compile (VERDICT inputs)
- C19-THROUGH LIVE (T6, count-consistent lenc+=4 forges, M35-T5-style):
  CC-replicas 6/6 ACCEPT byte-exact @70000 (FLIP+L2R5 x e01/e05/e09;
  u19n24 REPEAT-len + T0 lenc=0 structurally excluded); CC-twins 29/29
  agree BOTH caps (3 accept-pairs @70000, 4 @ds-cap) with 1B-out ==
  OL-out BYTE-IDENTICAL every pair. Trace: LEN5B u=4 n=7 used=5,
  END lenu=7/lenn=7 exact, ACCEPT. S3.10 decode-through HONORED on
  grammar-legal forms. u6x gates SKIP all of it (B1 SKIP, Q1 unreached).
- R10-47: 47/47 ret==rawlen bad=0 vs added_r10.log (same method as
  F10b/M36-T5; output bytes kept for audit; byte-compare rides recon
  fence as in F10b). REV-8: round9 .bins CLEANED (.metas only) ->
  reconstructed 8/8 via pool stream_b64 + decfuzz_r9 recipe, sha16
  stream+mut VERIFIED vs .metas, lane 8/8 REFUSED first-hand.
  L0cap: traced 3 sig-path (s01/s02/s04, full A1-A6) + 3 keyed-path
  (s07-m39/s09-m31/s15-m38, Q1-KEY nn=0 FAIL) + 2 ctx-arm (59B/75B) =
  F10b's ARM cover EXACT; A2-A6 code untouched (zero edits). o79: 6/6
  IDENTICAL to F10b (all refuse 0/0). MUT-SPOT: 43/43 accept (not
  required, recorded). m24 pins: R20 §1 first-hand 19/0 GREEN on M36
  port + CC-accepts functional-equivalent (port tests out-of-wall).
- FREEZE: ZERO edits to lzmesh_dec.c (cmp COPY vs live silent; 68842B,
  mtime 12:54) -> c19 region + H1/H2/F9c/HUNK-A/HUNK-B byte-identical.
  COMPILE: cc -std=c11 -Wall -Wextra -fsyntax-only on LIVE file CLEAN.
- Proof kept: u6y_work/{*.py,redrive_y.c,MANIFEST*.txt,vec,vec-cc,
  vec-rev8,out/*.txt,dec_*.c} (1.7M). Scratch binaries kept for
  re-proof (redrive_y/_m35/_trace). No commits.
## VERDICT — HONEST PARTIAL (u6y-B2FIX NOT LIVE; no code change — none applicable)
- Mechanism PROVEN (trace + A/B): R20 replicas refuse at C16 ss_byte
  bounds / C19-exact (count/form mismatch), ZERO gate involvement,
  IDENTICAL on M35-recon. NOT a u6x defect. Forcing 9/9 ACCEPT would
  require fetch/replay/C19 surgery (write-FORBIDDEN: not u6y/HUNK-A/B1
  regions) AND would fail-open structural refuses (P0-reopen risk) on
  shapes the oracle likely refuses (Q8 must arbitrate). NO fix cut.
- Exact rows: R20-frozen 0/9 replicas + 25/29 twins (div u=2,3,4,18)
  @ds-cap [R20-exact] / 26/29 @70000; CC-legal 6/6 + 29/29 agree
  (byte-ident pairs); R10-47 47/47; REV-8 8/8 (recon sha-verified);
  o79 6/6 =F10b; L0cap ARM 3+3+2 traced; mut-spot 43/43; m24 19/0
  (R20 §1 first-hand); compile clean; freeze proven.
- Owed: Q8 oracle arbitration on frozen-count over-long (predict
  refuse); R11 over-long battery MUST use count-consistent forges
  (R20-method bakes a structural-refuse into the test); T5-FROZEN
  replay (carries REV-8 recon method); u19n24-class REPEAT-len
  over-long is inexpressible (no 5B form fits a 1-fill lane).
