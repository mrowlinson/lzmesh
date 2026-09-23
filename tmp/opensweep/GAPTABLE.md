# GAP TABLE — opensweep verdict (LZMESH-cleanroom FINDINGS.md coverage sweep)

Style: terse fragments. Each gap: severity + exact probe/writer design + priority.
Severity: BLOCKER (nothing shippable without) / MAJOR (spec/port correctness or auditability
at risk) / MINOR (narrow slice, polish, record-only). No BLOCKERs found: D3 pass criterion
met (CR-342 76-AGREE/0-DIVERGE + CR-478 ENC-029 closed); core S1-S7 evidenced.

Priority: P0 first → P3 last. Overall order:
P0: GAP-01 + GAP-13-F4. P1: GAP-03 + GAP-04 + GAP-13-F1/F2.
P2: GAP-06 + GAP-07 + GAP-08 + GAP-13-F3 + GAP-05-stale-survey.
P3: GAP-05 + GAP-09 + GAP-10 + GAP-12 + GAP-13-F5 + GAP-02.

## GAP-01 — CR ID collisions (39 IDs, 83 rows) + AMB-1..6 — MAJOR — P0
Scope: C-01..C-39 (see OPENSWEEP.md §(c)). Breaks citation integrity for writers/port-lane.
Design (writer task, coordinator-owned; opensweep lane WRITE-ALLOW forbids FINDINGS edits):
1. Renumber 2nd/3rd uses into fresh block CR-991+ in FINDINGS order:
   DROPE→991..1001 (11), HUFFM→1002..1007 (6), TABSP→1008..1013 (6), HASHM-382/383→1014/1015,
   CHAIN→1016..1022 (7), HUF2-463/464→1023/1024, AM3C→1025..1032 (8), CHNEL→1033..1037 (5).
2. Footnote at each 1st-use row: "ID reused; 2nd sense now CR-xxxx".
3. Rewrite AMB-1 (CR-482/484/485i "CR-417" → "CR-417ii CHAIN"), AMB-3 (CR-496 "CR-488" →
   "CR-489iii/CR-488iii CHNEL"), keep AMB-2/AMB-4 explicit tags. Machine-grep FINDINGS for
   `CR-34[7-9]`, `CR-35[0-9]`, `CR-36[0-3]`, `CR-37[6-9]`, `CR-38[0-3]`, `CR-41[1-7]`,
   `CR-463`, `CR-464`, `CR-48[5-9]` to catch any further inbound numeric refs.
4. Re-run collision audit (expect zero).

## GAP-02 — D2 DERIVATION.md + track-end close-out — MINOR/process — P3
Scope: zero CRs mention DERIVATION.md; W1 clean + tmp/re delete + wall audit pending.
Design (owner/coordinator, track end): draft DERIVATION.md from CR Part-A-verdict chains
(one entry per S-clause, CR ids as evidence); verify tmp/ contains only allowed scratch;
delete tmp/re decompiler output; record 0-forbidden-contacts attestation (CR-341 pattern).

## GAP-03 — M5/R3.41 second-build breadth (~60 single-build residuals) — MAJOR — P1
Scope: CR-315/357ii/405/410-U6/417ii/442/450/456/464ii/471/477/478-U4/484/489i-iii/497/
504-U-HW4-R/512/519-U-build2/536/541/547/569-U9/575-U4/594-U6/605-U11/606/627-U3/642-U5/
653/654/660-U3/669/675-U3/691/695/703/712/736/744/750/757/762/769/775/786/800-U7/881-U2/
887-U6/895-U6-U8/906-U7/912-U11/918/941/948-U11/953/963-U-05/969/982/990 + CR-080/174/205/
254/270 caveats. Signal good where tested (XBLD 68/68, XBLD2 36/36, XB3E 11/11, PARITY
25/25+100/100, PALPARITY 23/23).
Probe design (XBLD3 matrix runner, one probe, parallelizable per row):
- Harness: verdict-cell replay on 3 legs (host27, sim27-B270, Pal26.5-sim) + byte-compare
  + holds-on-both tag per CR. Reuse tmp/xbuild + tmp/xbuild2 + tmp/xb3e runners.
- Row priority: (1) CR-948-U11 TERMINAL-OPEN (Q1F5E hash consts cross-build — byte-identity
  foundation); (2) T1SRCE/C9SBE rules (CR-990/982: TEST2/+9/INIT/RECOMP/CUTHEAD/end-gate);
  (3) MINLENE gates (CR-929..934) + SW3QE-C13 (CR-949..953); (4) COPYB-U6 (CR-469 caveat);
  (5) SUFLANE/BOTHE/CEILS/APIFM matrices; (6) MAXSZ edges; (7) E01BE slice; (8) long tail
  (ENC29-scope, COMPL-lattice, REP3S-sites, BUDC-consts, LANEP, XBLD2-U inputs, XB3E Hold-List).
- Special rows: b270-cache-bytes (CR-594-U1/669-U2: acquire + shasum, no execution needed);
  E01-not-probed (CR-669-U4: run selector spot on all 3 legs); ramdisk-never-acquired
  (CR-913/918-U4: attempt ipsw ramdisk route; if absent, record + close as unacquirable);
  270sim-never-acquired (CR-621: same); Pal-26.5-API (CR-786/881-U2: APIFM + REP3S-site rerun).
Writer design: per-clause holds-on-both tags in 02 transcription (holds-host/sim/Pal or
single-leg with reason); TERMINAL-OPEN items stay open with owner-lane assignment.

## GAP-04 — HUFFMAN-mode enforcement + suffix-lane edges — MAJOR — P1
Scope: CR-442 (intra-block-2nd-HUFF, suffix-bits, REPEAT-after-HUFF, reserved modes/flags,
selectors, errcodes); CR-547 (HUFFMAN-mode order, multi-token both-esc, exhaustion precedence,
rep1-3 both-esc, sb>8 lanes); CR-255/257 (HUFFMAN-leftover §7.2); CR-536 (multi-dist wrap 9+,
sb0-HUFFMAN, ib tails); CR-541 (lane>0 i≥1, even-d); CR-519 (U-sb3 ACCEPT, U-CHNEM, U-U4L16);
CR-383i (E-decode, sum16/24-omit, F-lane7, tolerance-forge, framing-32); CR-750-U1/U4
(count-crossing L, suffix sb>0); CR-719 (CEILS-U1..U4: 0xb7/0x11, Pal-65407, signed-vs-hs,
misaligned-scratch); CR-906-U1/U3 (multi-token C15, C13 bounds); CR-464-U-H2-3/4 (suffix≠0,
tok/suffix interplay); CR-399-U1 (lengths/distances degenerate); CR-205-cause (dist/tok
preserving-reject → C13/C14/C19 mapping).
Probe design (forged-HUFFMAN-header harness; one harness, many batteries):
- H1 hand-crafted headers (closes CR-471-U): degenerate lengths/distances single-value→
  HUFFMAN-forced; intra-block 2nd-HUFFMAN same substream; REPEAT-after-HUFFMAN; sb>8 lanes
  (dc 9..46 lane wrap incl dc≥9 all-RAW wrap per CR-536); sb0-HUFFMAN; i≥1 lane starts
  (multi-dist, hold lanes fixed per CR-201 method); U-sb3 ACCEPT cell; E-decode paths;
  sum16/24-omit; F-lane7; framing-32 sweep; count-crossing-L; even-d + odd-d label cells.
- H2 order/precedence battery: lit-first vs tok-first (BOTHE order under HUFFMAN modes);
  cursor-exhaustion precedence (length-vs-distance-vs-literal); multi-token C13/C15/C16
  firing order; C18/C19/C20 leftover under HUFFMAN modes (closes CR-255/257); rep1-3
  both-escape; dc0-rep0 (CR-750-U2).
- H3 CEILS-site battery: 0xb7/0x11 compare sites (lldb break + forge around); Pal-65407
  boundary rerun on Pal leg (also GAP-03 row); signed-vs-hs; misaligned-scratch; dc0-rep0.
- H4 selector/errcode sweep: H1/H2 cells under E00/E01/E09 + return-code census (0-only?).
Writer design: S3.6/S4.3 order+precedence clauses with forge evidence; S3.11.d lane-wrap rule.

## GAP-05 — entropy/table-geometry static-dynamic bridge — MINOR — P3 (stale-survey P2)
Scope: TABSP OPEN-1..5 (CR-380/381: slack, maxlen<10, build-order, lifetime, suffix-footprint;
also CR-168 OPEN-2/3/4); CR-361ii-U2 placement; CR-363ii-U3 stale-carryover; CR-399-U1..U5;
CR-464-U-H2-2/5 (UNCraftABLE-arithmetic, heads); CR-203-=10 boundary; CR-099 symbol-stale
13+2; CR-126 per-case; CR-419 WHY-16; CR-117-D2/D3; CR-283 Msh-clz-51; CR-284 spill-feed;
CR-286-U2 guard; CR-297 base/w10; CR-621 Q-DC2-1/2 + no-AMX-assembler; CR-324..334 EQUIVDIFF
U1-U12 (lane-init, flush-sum, tail/clamp, T-use/T1-map, C3A/C6A/C4/C8, CLIT-target, extras,
V1/V2/V3, x4-pack/w5, orr-PCs, mem-compare, overlap-UB→GAP-06); CR-300..305 GHIDRADEC ground
(ret→mode, x1-clamp, x2-x5, F1-x2, A1-x3); CR-575-U1/U3/U5 (PADDING-trigger, static-routine,
ib/maxlen/batch); CR-594-U3 reject-attribution; CR-880/881 watchpoint-mech + WHY-3-checks;
CR-948-9x-u32-trace; CR-242-O1 fast-16-values; CR-242-O3 encoder-write; CR-090/S5.5.b
rollback-residue; CR-969-S5.5-test-4+rollback; CR-504-U-HW1-R/U-HW2-R (trigger, 8M-uptick);
CR-775-scalar-MshFilter; CR-963-micro-path-toks; CR-982-addrs/dead-0x100.
Probe designs:
- P2 FIRST — symbol-stale exact-pattern survey (byte-identity impact): sweep corpora × seeds
  × levels, record every nonzero symbol-pad lane (offset, value, k, substream, counts);
  fit rule (rollback-residue vs deterministic function); port MUST reproduce. Closes CR-099.
- =10 2-level Kraft forge (meta(10)≠0 preserving meta-Kraft + lengths incl 10 preserving
  main-Kraft); degenerate lengths/distances HUFFMAN-forced forges (CR-399-U1).
- lldb trace battery (one session each): x23/T1-T3 index hists (CR-117-D1/D2); dead-4B trio
  watchpoints (D3); Msh-clz-51 call-site values; spill-slot producer/consumer (CR-284);
  guard-page bytes cache-resolved (CR-286-U2); 9x-u32 init-code trace (CR-948); fast-16
  store-value bps ×8 (CR-242-O1, d6-pattern); reject-PC attribution per check (CR-594-U3);
  PADDING-trigger + static-routine + ib/maxlen/batch (CR-575); watchpoint-silence mechanism
  + host-L0-region (CR-880/881); rbit base/w10 sampling full-22 (CR-297); orr-PCs sim
  (CR-332-U4); A1-x3 mem-compare; V1/V2/V3 consumer watchpoints (CR-331).
- S5.5-test-4 + rollback probe (CR-969): speculative-write detection via pad/stale residue
  + rollback-restore byte-compare; S5.5.b clause wording.
- Q-DC2-1 asymmetry (391-vs-446): tree/enclen differential input search; F-DC2-2: owner-lane
  spec-query answer.
Writer design: impl-ground appendix (no Part A clauses except pad-rule + rollback + =10 if
accepted); WHY-16 / WHY-3-checks / guard / trigger recorded as OPINION/OPEN with rationale.

## GAP-06 — decoder-conformance edges (replay/ordering/ceilings) — MINOR — P2
Scope: LEN32 lit-side (CR-417ii/517-U-LEN33); rep1-3-bothesc (CR-547); multi-token ordering
(CR-906-U1, CR-953: w-accumulation, C13-vs-C15/C16); REPEAT/HUFFMAN-lit ceiling (CR-627/660/
675-U1); big-cap (CR-497/627/660/675-U2); R65535+ multi-block (CR-627-U5/656-U5); ret0-code
(CR-627/660/675-U6); layout-alt (CR-626/627/660/675-U4); CR-484 raw-restore + strict-index
(reserved done CR-050); CR-489i dist>8 + HUFFMAN-general + 3-chain; CR-471 L2/L3-edge +
small-L-C6; CR-410-U8 encoder-direction; CR-405 slice-exterior; CR-353ii-R1-mech + CR-357ii-
U1/U2/U3 (entry-gate mechanism, raw pos-advance, boundary-exact RAW; U4 closed CR-263);
CR-256 suffix>0-C19 explicit; CR-703 dist-HUFFMAN-isolated; CR-709 L2/L3-C6-craft; CR-712
ghost/term-clamp/L0; CR-906-U2/U4/U5 (first-token leniency, upper match-len, >1MB); CR-963
suffix/u32-paths; CR-775-OVER-clamp; CR-253 capacity-lt-prefix; CR-329/296 overlap-UB +
callee-diff (memcpy-vs-memmove) + in-place.
Probe designs:
- R1 multi-token forge battery: C13/C15/C16 firing order; exhaustion precedence; w
  accumulation across tokens; stop-and-reject vs clamp boundaries; L2/L3 C6-ok crafts
  (0x110-shape); ghost-input (D8-first-L12) retest; term-clamp; L0 token.
- R2 ceiling battery: REPEAT/HUFFMAN-lit R-ceiling forges (R→65534/65535/62816-shape);
  R65535+ multi-block forges; big-capacity runs (dst≫ds); ret0-code path census.
- R3 entry-gate battery: R1-mechanism discriminator (footer-corruption C7-vs-1B-lookahead
  per CR-353ii-U1 design); raw pos-advance exactness; boundary-exact RAW; strict-index
  u32-overread page-guard probe; capacity-lt-prefix + later-bad-tag.
- R4 encoder-behavior probes: raw-restore B/Bp upgrade (multi-match layout with real
  choice — CR-085 design + AM3C/LAZY2 traps); encoder-direction survey (does Apple emit
  COPYB-edge shapes? U8); dist-HUFFMAN-isolated HUFFMAN-mode dist forges; OVER-clamp.
- R5 ABI-overlap probe: overlapping src/dst + in-place on raw path (memcpy-UB?); bl-target
  confirm memcpy-vs-memmove (CR-296/329); CLIT bl-target log.
Writer design: S4.3 check-order clause; S4.4 clamp/overlap refinements; leniency + ceiling
clauses with forge evidence; memcpy-UB warning in port API notes.

## GAP-07 — budget/split predictors + E01-slice — MINOR — P2
Scope: lattice origin + m(P) (CR-873 + P2958/B1-m/P5000-m/replay-overrun/TOTAL-32K/64K);
prefix(P) dense-map + onset + C(P)-seeds (CR-819/829); boundary-41 + S-mod-10 + take-rate +
general-gate (CR-807/808); E00-thresh (CR-819/829/873); P7000-pre17 + P+prefix-ln7 (CR-829);
fallback-exact-compare (CR-829 + CR-183-OPEN-2); overshoot predictor + origin + content +
trigger (CR-866-U2, CR-475/478-U2, CR-446/450-U1/U2, CR-887-U5); window-END (CR-857/866-U1);
tokdump tooling (CR-846-U1); T3-2B-divergence (CR-866-U3 → GAP-13 note); tot65186 (CR-857/
866); term-2-mech (CR-846/857/866); non-final-neg (CR-857/866); tail-COMPRAW (CR-866-U8);
T2TE-U1..U8 (CR-972/974/975: cap-reachability, trail-(61,70], U3-puzzle, T1-n~9456/9-rule,
hash-steps, B-chains, text-corpus); T1TE-U (CR-958: T-formula, spend±30, RUN/PER8-loc,
U256-bound, S256-skew/text-cuts); C9SBE-U4 (CR-982 rem>39 AND max≥0x4000 dynamic);
T1SRCE-U1/U2/U5 (CR-990 caps-FAIL, 39-rationale, Pal/Msh-deltas); B1DER-U (CR-895 token-caps-
U1, 40-gate-taken-U2, ov2-census, host-census, newdist-cost-U5, dyn-trace, consts,
hits-scaling); BUDC-U (CR-887 stop-eq-litpos, 0xd0-init, 26.5-consts); CR-372 step4-absolute
probe (design in-CR: crafted +1..+4B); COMP-chain residuals (gate-form, RAW-attempt-size,
island-search CR-556, S-neg-4 CR-185-OPEN-1, R+C+R-+1 OPEN-5, 4-block OPEN-3); CR-799 49-vs-38
bookkeeping; CR-106 tail-merge-generality; CR-165 raw-split-sweep; E01-slice (CR-941 multi-H-
decode-tooling, E01-caps, E01-1M-text, hash-step-sizes, estimator-formula, fresh-22-gate,
S5.5-test3-vs-4, E01-vs-E05/09, >1M; CR-275-U1/U3; CR-594-U4 E00-106B; CR-922/923 SM66E-U4..U8/
N1; CR-899/900 E00-186; CR-984? no; CR-963-e00-site; CR-478-U3/U5 0xE00/16-inputs).
Probe designs (highest value first):
- B1 token-caps fail-side hunt (CR-895-U1): craft 0x4000-token/length blocks (noisy inputs
  at scale; E00/E01 tight-budget carriers per CR-277/278); observe stop/recompute/fail-side
  behavior; S5.4c clause.
- B2 HUFFMAN-lane tokdump tooling (CR-846-U1): dump tok/len/dist/counts from HUFFMAN lanes
  (reuse Q1F5E 250/250 verifier + E00HUFFE replay); unlocks HUFFMAN-undumped cells everywhere.
- B3 lattice-origin + m(P) map (CR-870/872/873): P-dense sweep × TOTAL × seed; fit m(P);
  P2958-glitch + B1-m + P5000-m cells; replay-overrun guard; TOTAL-32K/64K extension.
- B4 prefix(P) dense-map + C(P)-seeds + onset P0..10 (CR-816/819/829); RAW-attempt-size
  probe (force RAW-attempt measurement via dstladder? or margin-forensics); boundary-41
  scope; S-mod-10 full map; take-rate; E00-COMP threshold; P7000-pre17 growth; P+prefix-ln7.
- B5 T2/T1/C9 predictors: trail-threshold single-byte bisection (61,70]; U3 avg-match puzzle
  (match-stat census at T2 boundary); cap-reachability; T-formula sparse-fit + spend±30
  tighten; RUN/PER8 T1-loc; U256-bound; S256-skew/text-cuts; C9SBE-U4 dynamic (rem>39 AND
  max≥0x4000); token-tail-rejoin; T1SRCE caps-FAIL side + 39-rationale + L9-dynamic (→GAP-13).
- B6 overshoot suite: origin forensics (src-tail3/c0/n-4 + 9B variants per CR-475-U2);
  content + trigger sweep (CR-446/450); predictor fit (CR-866-U2); E00-only +2..59 census.
- B7 fallback exactness: with-matches near-boundary builds (CR-183/829); S-neg-4 marginal
  craft (CR-185-OPEN-1); R+C+R-+1 search (OPEN-5); 4-block threshold (OPEN-3); step4-absolute
  +1..+4B craft (CR-372 design); 49-vs-38 bookkeeping audit (CR-799).
- B8 E01-slice: multi-H symbol decode implementation (CR-935 tooling); E01 tok/len caps;
  E01 1M-text; hash-step sizes; estimator formula; fresh-22 gate; S5.5-test3-vs-4 boundary;
  E01-vs-E05/09 byte-diff census; >1M inputs; E00-106B (CR-594-U4); E00-186 (CR-899/900);
  SM66E fringe (rem≤39 cap, final≠full, HUFFMAN-contents, step4-site, N1 lane-padding);
  window-END bounds (67/109/158 → exact); tot65186-gap; term-2 mechanics; non-final
  negative; tail-COMPRAW threshold; tail-merge generality; raw-split sweep completion.
- B9 chaos-from-finder predictor (new, enabled by CR-942/943): port the known finder
  (6B/4B/3B + insert-at-visited + skip-parity) and predict COMPRAW takes/lattice from
  finder-state; converts CR-742 CHAOS verdict into byte-identity tooling.
Writer design: S5.4/S5.3 predictor clauses (caps, thresholds, lattice, overshoot, fallback
exactness); E01-slice appendix; B9 as port-lane tooling note.

## GAP-08 — distance-representation edges — MINOR — P2
Scope: lane>0 i≥1 (CR-541); sb24..31 / d>64M decoder (CR-775; overlaps GAP-09 encoder side);
multi-dist lane wrap (CR-536; shared with GAP-04-H1); sb0-HUFFMAN (CR-536); U-sb3 (CR-519).
Probe designs:
- L1 lane>0 + wrap battery (share GAP-04-H1 harness): dc 2..46 with sb>0 at lanes 1..7;
  dc≥9 all-RAW wrap; sb0-HUFFMAN; U-sb3 ACCEPT cell; even-d sweep (CR-541).
- L2 sb24..31 decoder forges: crafted sym 0xC0..0xFF + suffix values at C13-legal
  boundaries (dst-sized crafts to 2G per CR-108 method); ACCEPT/REJECT census to k28
  (k29+ always-C13-reject per CR-109-U3 — confirm + record as arithmetic, not behavior).
Writer design: S3.11 range + lane-assignment edge clauses; k29+ arithmetic note.

## GAP-09 — boundary values (OF-04 behavioral, OF-05 encoder, MAX mechanics) — MINOR — P3
Scope: OF-04 23/24 behavioral isolation (CR-198/201: 24-31 REJECT-consistent but lane-mismatch
confound; static 1..23 enforced CR-617); OF-05 encoder cutoff shape (CR-107 horizon 40-44M;
CR-773 sb18..23 @64M; CR-757 1G-to-max); MAX guard mechanism (CR-217-U1 explicit-vs-signed-vs-
bittest); per-block-vs-total + raw-huge (CR-219/642-U2/U4); forged-ds caps (CR-642-U2);
multi-block giants (CR-642-U4); MAX+1 non-zeros (CR-642-U1). NOTE decoder-side OF-05 effectively
CLOSED by CR-108 (C13-relative to MAX-SIZE-5, no absolute cap); k29+ correctly-open arithmetic.
Probe designs:
- V1 ib23/24 isolation forges: hold lane bytes fixed, vary ib 22/23/24 on same-partition
  blocks (needs all-zero-lane control per CR-201 note; use ib1/ib2 tiny carriers + Huffman
  base pair); ACCEPT/REJECT census → S3.3.a behavioral boundary clause (or record static-only).
- V2 64M–2G encoder sweep (L9): sb24+ emergence search; cutoff-shape fit (hard vs lottery-decay
  vs search-horizon); 1G-to-max extension (CR-757); E01<E05-gap cells (CR-642-U3 → GAP-13 note).
- V3 MAX-mechanics: lldb break on MAX compare (guard-mechanism kind); per-block-vs-total
  forged-ds ladder; raw-huge encode/decode; MAX+1 non-zero census; multi-block giant
  (multi-2G-stream) behavior.
Writer design: S3.3.a boundary wording (static + behavioral if V1 isolates); S3.11.c range note
(C13-relative rule primary, field-max arithmetic); S2.4-C3/S1.6 MAX mechanics note.

## GAP-10 — OF-08 hash_bits residual (wording + sub-16K observability) — MINOR — P3
Scope: CR-323-U5 wrong-vs-nil + U4 growth-mechanism (+16384 cause CR-322); CR-975-U5 / CR-958-U8
/ CR-846-U4 / CR-857-U4 hash-steps-not-hit; CR-195 L1/L5-steps-below-16K; clamp-21 upside.
NOTE behavior pinned: E05 no-dependence (CR-104/106), L9 steps at 16383/32767/65535 + sizes
2^18/2^21 + formula SUPPORTED (CR-195/196), hb consts VERIFIED (CR-942).
Probe designs:
- W1 sub-16K L1/L5 step observability: force multi-block below 16K (incompressible-prefix +
  compressible-tail per CR-106 tail-merge method); sweep totals across hb 16/17/18 steps
  (2047/4095/8191); byte-compare → step-visible or single-block-trivially-unobservable verdict.
- W2 clamp-21 upside: L9 totals 2M..8M sweep (hb 21→22 clamped); confirm flat (no step);
  L9-vs-L5 divergence census at scale (extends CR-322).
- W3 +16384-cause: lldb lazy-state probe at L9/L5 split (CR-322 design: lazy-chooser state
  capture); growth-mechanism verdict (CR-323-U4).
Writer design: S5.7.d wording (formula + clamp + level-scope + unobservable-below-16K note);
OF-08 row update (behavior-pinned, wording-residual).

## GAP-11 — M3 F1/F2/F3 gates + positive controls — CLOSED/VOID — —
Closed on re-read: CR-007 (F1 PASS both), CR-008 (F2 PASS both), CR-010 (F3 PASS),
CR-059 (F3 host), CR-032 (F1/F2 a64e) + positive controls CR-009/060/524. No action.
(Entry kept to preserve numbering.)

## GAP-12 — API/ABI contract cluster — MINOR — P3
Scope: NULL-matrix record (CR-129 → CR-782 NULL/zero-arg codes + errno-untouched); ds0-
ambiguity FUNDAMENTAL-unobservable (CR-779 — spec-NOTE only, correctly open); tag00-trigger
+ staged-write (CR-783); A3-isolation + A4-order + empty-src-row (CR-778); beyond-ds-untouched
(CR-780); encode-NULL rule (CR-784); Pal-26.5-API (CR-786); thread-safety (CR-132/786);
SIGBUS-x86 (CR-132, unscoped-platform note); far-overlap (CR-132); garbage>100 (CR-132);
tiny-threshold-16-64K (CR-132); R-4101-residue (CR-132); ENCNULL mechanisms (CR-309 crash-prob,
CR-310 clobber-anatomy + write-seq, CR-312 byte-layout, CR-313 NULL-alloc, CR-314 heap-damage
+ overflow-seq, CR-315 zeroing-mech, CR-234 mechanism); ENC29-U1 NULL-paradox (CR-477/478);
C26P-U4 NULL-ptr-rules (CR-450); HUFF2-errcodes (CR-442); HUFFN-U4 0-only-codes (CR-399);
CR-254 explicit-scratch; E00HUFFE-U7/E01BE scope → GAP-03. NOTE unsafe-undersize already
established (CR-308); NULL≡explicit established (CR-307).
Probe designs (lldb/guard-ABI battery; no Part A counterpart — port-API notes):
- A1 crash/zeroing census: E09-onebyte ×N with ASLR/heap-shape variation (crash-probability
  mechanism); zeroing-mech store-trace (watchpoint on src); clobber-anatomy dumps + write-seq
  order; NULL-alloc path trace; heap-damage extent past 8KB guard; overflow-seq order;
  NULL-paradox resolution (ENC29-U1: crash iff cap≥needed — mechanism trace).
- A2 contract forges: A3-vs-pre-replay isolation; A4-C3-vs-C17 order; empty-src row;
  beyond-ds-untouched sweep; tag00-trigger sweep; staged-write contract; encode-NULL rule;
  errno capture (untouched?); thread-hammer (safety); far-overlap; garbage>100 census;
  tiny-threshold bisection 16K..64K; R-4101 residue bytes; errcode census (0-only?).
- A3 ds0-ambiguity: NO probe (fundamental: dst[0] write unisolable) → spec NOTE that
  dst[0]-on-error is unobservable; ports MUST treat ret-0 dst as garbage (already CR-132).
Writer design: port-API safety appendix (NULL rules, overlap rules, dst-on-0 garbage,
scratch-unsafe-undersize, thread/errno notes); ds0 NOTE.

## GAP-13 — S5.8 lazy-parse constants + finder micromodel + context ladder — MAJOR — P0/P1/P2
Scope: the S5.2.a "hardest property" residual. Groups:
- F4 (P0): U6-short +8/cost MUST port-guess (CR-948 — the ONLY explicit DIVERGENCE-RISK in
  FINDINGS) + cost-formula uniqueness (CR-189/190/744-U).
- F1 (P1): lazy-constant boundaries — backext-7 (CR-134/340/790-U2); 39-threshold (CR-135/
  790-U2); +4/+8 rep-vs-new (CR-188/790-U2); step5-rep0@+1 (CR-190/191); step7-p+2 (CR-190/
  191/788-U9); step5-vs-6-ORDER (CR-339); first-match picks (CR-492-U2); short-path range
  (CR-492-U4); L9-full-search (CR-194/340); E01-beats-1B cause (CR-443/450-U5); gap50 geometry
  (CR-192/196/898); s1025 triple (CR-193/196); plus1-winning-q (CR-196); tie-break-beyond-
  periodic (CR-601/605-U4); masked-p+1/p+2/backext/Q1-identity (CR-565-U2/U3/U4/U10); lazy-
  consts (CR-561/568-U1/800-U2/U3/U9/U10/U4/U5/U6/U12); L5-sub-+3 sweep (CR-319); p-len2 hunt
  (CR-318); s3-proof census (CR-321); L1/L9 ladders (CR-511); T3-2B-divergence (CR-866-U3);
  E01-slot (CR-594-U5/918); C0FFEE-vs-silent + gate-+3B-form + upstream-+3B-dumps (CR-744-
  U2/U3/U4); min9-scope (CR-733/744-U5).
- F2 (P1): context-ladder unification — 3-mid vs 7-isolated vs 14-text vs min7-vs-min9
  (CR-146/179/267 + CR-267 construction-diff + CR-605-U? + CR-267-moot-part excluded).
- F3 (P2): finder micromodel — head-miss mech + lottery odds exact + short-query≤16 + N>64 +
  dist-values (CR-386/388/389/391-U1/U2/U3/U5/U6); Q1-skip exact rule (CR-491/605); Q1F cap-
  model/band-formula (CR-599/603/605-U2/U3); Q1F-U6/U7/U10 (CR-605); guard-3-edge site
  (CR-650); T4-rare + B-trigger + index-derivation + D-A-site-dists + U5-strict + Num3
  (CR-652/654/833/834/836/423); L8-anomaly (CR-678); d64-gap1 + smooth-cost (CR-679);
  finder-selection (CR-680/691); FRSF-U2/U5/U6/U7 (CR-456/691: L>10-lazy-thresh, gap2+cost,
  E00/E01-grid, multi-block); FRSF4 (CR-762: marginal-cost, L6-high, P-variant); DSYML edges
  55/63/71 + Huff-widths + levels (CR-768/769); BNDPO L3/L4-freshfrac2 (CR-775; OVER-clamp→
  GAP-06, sym>64M→GAP-09); H1@L8 (CR-755); L3-economics (CR-756/757); E01-hash/parse bodies +
  state+0x30 + E00-0xC0 (CR-148-E01/969); L5-take/decoy (CR-898/899-U1); mod-pattern (CR-900-
  U7); eviction stochastic model (CR-148); levels-in-HUFFMAN + tie-full-rule (CR-703);
  L9-scan-T4 (CR-982-U6); lazy-internals + L9-dynamic (CR-990-U3/U4); U4-otherP-lldb +
  D00-residual (CR-948); Q1E-OPEN octet-cells/(6,5)-exactness/q2q1split (CR-907/912, mostly
  superseded CR-942/943); Q1a/Q1b/Q2/COLD grids (CR-335..338: Kstar, plus2-rep, gate-form,
  LIST>2000, hot-extent, O0-grid); multi-candidate-takes + take-trigger + short-hash-selection
  (CR-736-U1/U4, CR-739); CONSISTENCY heads (CR-512/492-U9 — coordinator cross-check task).
- F5 (P3): rep-tie impossibility proof-via-port (CR-177/271) — port known finder + recents,
  bounded-model-check small inputs for equal-length rep-tie construction; proves or finds.
Probe designs:
- F4 battery (FIRST): held-out big-gap flips Δsb13+ to 1-2MB (CR-190 design); short-match
  +8/cost discriminating traps (CR-948-U6 cells); port-guess validation vs Apple byte-exact.
- F1 trap-matrix battery: reuse LAZY2/DISTCOST/TIEBREAK/LEVELPARSE harnesses; per-constant
  boundary bisection (backext 0..8/take-Y-N; long 35..45 take-all; rep-vs-new +4/+8 edges;
  masked p+1/p+2 grids; ORDER fresh-only-vs-rep-only; L9+1 full-vs-probe isolation via
  probe-shaped inputs; E01-1B minimal pair; gap50 sweep; s1025 rebuild; winning-q search;
  tie-break non-periodic; L5-sub-+3; p-len2 targeted hunt; s3 multi-instance census;
  ladder completion L1/L9; T3-2B minimal pair; E01-slot matrix; +3B-dump upstream battery).
- F2 ladder battery: carrier↔text context-richness gradient (interpolation sweep: synthetic
  → text-fragment → full-text); min-take vs context fit; cost-model joint fit; closes
  CR-146/179/267 with one curve.
- F3 census+trace battery: head-miss census × seeds (mechanism fit to insert-at-visited);
  lottery-odds exact (large-N); short-query≤16 sweep; N>64; dist-values; Q1-skip exact-rule
  traps; cap-model/band-formula fits; guard-3 lldb site-hunt (S5.8.3); T4-rare census;
  B-trigger mechanism traps; index-derivation fit; D-A-site collection; L8-anomaly retest;
  d64-gap1 fit; selection-mechanism traps; FRSF/FRSF4 threshold grids; DSYML 55/63/71 direct
  cells + Huff-widths + level matrix; BNDPO L3/L4 needle probes; H1@L8 confirmation;
  L3-economics needle; E01 parse-body lldb (state+0x30, E00-0xC0); L5-take/decoy traps;
  mod-pattern sweep; eviction model fit (gap-vs-table); HUFFMAN-mode level matrix;
  tie-full-rule traps; L9-scan-T4; lazy-internals lldb; L9-dynamic; U4-otherP lldb;
  D00 probe; octet-cell MD backfill (CR-907/912: write the missing probe MD or void);
  Q1a/Q1b/Q2/COLD grids (Kstar floor, plus2-rep, gate closed-form, LIST>2000, hot-extent,
  O0-insert-grid); take-trigger + multi-candidate + selection traps.
Writer design: S5.8 clause-per-constant transcription (each with evidence line per S5.8.a);
S5.7.c hash/finder clauses; F2 as context-dependence clause; F5 as proof-or-construction note.

## Priority-ordered close plan (probe/writer sequence)
1. P0: GAP-01 renumber (writer, hours) ∥ GAP-13-F4 U6-short battery (probe, days).
2. P1: GAP-03 XBLD3 rows 1-4 (Q1F5E-U11, T1SRCE/C9SBE, MINLENE/SW3QE, COPYB-U6) ∥ GAP-04 H1/H2
   forge batteries ∥ GAP-13-F1 trap matrix + F2 ladder.
3. P2: GAP-03 rows 5-8 ∥ GAP-04 H3/H4 ∥ GAP-06 R1-R5 ∥ GAP-07 B1-B4 (caps, tokdump, lattice,
   prefix) ∥ GAP-08 L1/L2 ∥ GAP-13-F3 census/trace ∥ GAP-05 stale-survey.
4. P3: GAP-07 B5-B9 ∥ GAP-05 bridge battery ∥ GAP-09 V1-V3 ∥ GAP-10 W1-W3 ∥ GAP-12 A1-A3 ∥
   GAP-13-F5 proof ∥ GAP-02 track-end.

