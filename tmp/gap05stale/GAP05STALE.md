# GAP05STALE — symbol-stale exact-pattern survey (P2 GAP-05 FIRST, closes CR-099)
Style: terse fragments. Wall: KICKOFF + 03-full + 02(1-1001) + 10§10.2-one-window + GAPTABLE + own files. No other reads. No commits.
Provenance: macOS 27.0 26A428, Apple libcompression via dlopen (no /usr/lib file; dyld-cache-served, dlopen-ok). Tools: own ctypes harness + own S2/S3 parser + own Huffman replay + own LZ77 replay. All under tmp/gap05stale/.
Pre-commit: PREDICTIONS.md 23:02:23 < first probe output RUN001.log 23:03:49. Harness fixes after (index-overread→S3.3.f source-loads; peek zero-fill; replay ds-clamp) via pre-committed H4 discriminator. Verdict criteria applied as pre-written.

## VERDICT: DETERMINISTIC-FUNCTION (STALE-RULE, exact pattern + port MUST below)
- H0 ZERO-RULE (S5.6.b pads-zero): REFUTED. 665 nonzero-pad lanes / 1128 (main 64 cells).
- H1 ROLLBACK-RESIDUE (S5.5.b): REFUTED as correlate. 568/665 events in no-footprint blocks. No S5.5-pattern residue anywhere.
- H4 parser-artifact: DEAD two independent ways. (1) own LZ77 replay MATCHES input 64/64 (clamped at ds). Any bit-count error derails symbols → mismatch; none. (2) oracle forge: 30/30 pad-1→0 + 19/19 multibit-zeroed → Apple decodes byte-IDENTICAL; 12/12 data-bit flips → DIFF (positive control); 12/12 zero-pad 0→1 → IDENTICAL (decoder ignores pads).
- Pre-committed rule (§4: ≥1 event + no-footprint presence → DETERMINISTIC-FUNCTION): FIRES. 665 events, 568 no-footprint.

## RULE-PAD1 (R*-core): first pad bit. 4538/4538 lanes, zero violations.
- Defs: lane byte-len L (S3.3 index), consumed bits C (own validated replay), k = 8L−C, m = C mod 8 = 8−k. bitC = pad bit 0 = file bit m of lane final byte.
- RULE: k = 0 → no pad (133 main lanes, vacuous). k > 0 → bitC = 1 ⟺ lane assigned ≥1 suffix symbol ⟺ (distc ≥ 8) ∨ (lane < distc). distc = footer distance_count.
- Coverage: main 995/995 + micro 973/973 (fresh corpora/sizes) + l00big 1343/1343 + hunt 1227/1227. distc ∈ {0,1,2,3,4,5,6,9,11,12,>12}, all levels L00/L01/L05/L09, 7 corpora. Boundary distc=1: lane0 =1 (49 lanes), lanes1-7 =0 (54 lanes). distc=0: 646+1343+1227 lanes all 0.
- Mechanism: OPEN (opinion: suffix-writer flush emits stop-1 on symbol-assigned lanes; symbol-writer zero-pads). Rule exact regardless.

## RULE-PADHI (R*-B): remaining pad bits. L00-only. Value table 77/77 exact.
- Non-L00: hi bits (pad>>1) ALWAYS 0 (1968 lanes). L00 bitC ALWAYS 0 (R* with distc=0 ✓).
- L00 B ⟺ (lastL = 7 ∧ k ≥ 6) ∨ (lastL ∈ {9,10} ∧ k ≥ 4). lastL = last Huffman code length on lane. lastL=8 EXCLUDED (7/7 clean at k≥4). lastL≤6 clean (all k). k≤3 clean (all lastL). Zero mixed (lastL,k) cells. Unfilled-predicted-clean: (6,1),(6,5),(8,2).
- VALUE (pad, exact): (7,6)→32; (7,7)→96; (9,4/5/6)→8; (9,7)→72; (10,4/5)→8; (10,6/7)→40. Equivalently final byte = data | (P≪m), P ∈ {8,32,40,72,96}, no overflow. 58 l00big + 19 main, 19/19 main vs pre-fit table.
- Samples: 77 B-lanes (19 main + 58 l00big + 0 hunt-new; hunt 13 target cells all CLEAN per trigger ✓). B by (corp,N): TEXT×14, MIX×44+19main. R8/BIN/P8 L00: zero B (short codes, lastL≤6 ✓ consistent).
- Gate ambiguity (OPEN U3): B-hi observed L00-only; non-L00 distc=0 unobserved anywhere (distc=0 ⟺ L00 in 4000+ lanes). Gate = L00-path XOR distc=0 unresolved. Discriminator design in U3.

## PORT MUST (byte-identity; decoder ignores pads so decode-conformance unaffected)
- PM-A: after lane data (C bits, L = ⌈C/8⌉ bytes): if k > 0, set file bit m=C mod 8 of final byte = 1 iff lane suffix-assigned ((distc≥8) ∨ (lane<distc)), else 0.
- PM-B: on L00 (literal-only) path: set remaining pad bits per B-TAB(lastL,k) above (lastL = last code length written to that lane); default 0. (If gate resolves to distc=0, condition on distc=0 instead.)
- PM-C: zero every other pad bit. Never emit k∉0..7 (no whole-stale bytes observed; max |k| = 7 over 4538+ lanes).
- PM-D (replay): clamp per-block output at ds (tokens over-sum by exactly 0 or 2; 86/159 blocks +2 = terminating match-2 per S5.3.a; Apple output length proves discard/clamp).
- SPEC AMENDMENTS (propose): S5.6.b "padding bits zero" → RULE-PAD1 + RULE-PADHI. S4.x add: decoder MUST ignore pad region (forge-proven 61/61). S4.3/C17 add: block output clamped at ds (86/159 +2 measured).

## PRED=MEAS SCORECARD (deck §2–§5)
- P-MOK-ALL 64/64: MEAS 64/64 ✓ (Apple decode-identical + re-encode-identical + walk-exact; transcript RUN005.log, SUMMARY.csv).
- P-BLOCKS-RUN (1 blk): L00 3 blks (MISS — L00 budget-cuts RUN), L01/05/09 27B 1-blk ok-empty ✓ (S3.13-shape; logs/cell-06{1-4}.json).
- P-BLOCKS-TEXT/R8/MIX/BIN counts: MEAS 3/3/3(2c+1r)/3-2 ✓ (one MISS: P8-L00 3 blks vs 1-2 pred; L00 cuts more).
- P-PAD-ALL (0 events): MEAS 665 ✗ → H0 REFUTED (EVENTS.json).
- P-K-DIST (uniform): MEAS {0:133,1:142,2:147,3:126,4:128,5:136,6:201,7:115} PARTIAL (k=6 excess unexplained, U5).
- P-FOOTPRINT (<10% blks, 0 ev): footprint EXISTS (e.g. cell-002 bi0 [F,F,T,T]) but events footprint-INDEPENDENT (568/665 no-fp) → H1 REFUTED.
- P-REPRO: MEAS 64/64 in-proc + 8/8 cross-proc identical (XPROC-A/B.json) ✓.
- PM-1 zero-sufficient: REFUTED (zeroing breaks 665+ lanes). PM-2 no-k≥8: HELD ✓. PM-3 rollback-unobservable: HELD ✓. PM-4 i%8+lane0-header: data-sufficient (replay 64/64 ✓) but byte-identity-INsufficient (pads need R*/B-TAB) PARTIAL.

## EVIDENCE LINES (claim :: pred=meas + bytes + transcript)
- E1 MOK-64 :: 64/64 :: enc lens SUMMARY.csv :: RUN005.log + logs/cell-{001..064}.json.
- E2 decode-ok-141 :: 141/141 nonempty-bs blocks :: lanes ib/L/C/k per block :: same + EVENTS.json.
- E3 replay-64 :: 64/64 byte-match (clamped) :: overshoot {0:73blks, 2:86blks} :: RUN004/005.log + overshoot in cell JSONs.
- E4 R*-4538 :: 4538/4538 bitC=assigned, 0 viol :: boundary distc=1 (49×1 / 54×0) :: VERIFYR.log + MICRO007.log + L00BIG008.log + HUNT012.log.
- E5 B-TAB-77 :: 77/77 value-exact; trigger exact, 0 mixed cells :: P∈{8,32,40,72,96}; (8,k≥4) 7/7 clean; (7,4) 10/10 clean :: L00B.json + BTAB010.log + BMAT011.log + HUNT012.log.
- E6 forge-pads :: F1 30/30 + F2 19/19 IDENTICAL :: e.g. TEXT-S1-L01 bi0 lane0 k4 1→0 IDENTICAL; MIX-S1-L00 bi1 lane6 k7 pad72→0 IDENTICAL :: FORGE006.log.
- E7 forge-controls :: F3 12/12 DIFF (ret60000 silent-corrupt, pre≈16377-16384/49145-49150); F4 12/12 IDENTICAL :: FORGE006.log.
- E8 xproc-8 :: 8/8 event-bytes identical fresh procs (5 B-cells + 3 A-cells) :: XPROC-A/B.json.
- E9 k-range :: all k ∈ 0..7 (4538+ lanes); k=0 → 133+ lanes clean-vacuous :: EVENTS.json + cell JSONs.
- E10 gate-open :: non-L00 distc=0 = 0 samples (main 141: distc0 = 42 L00 only; gate.py pure-period → ok-empty) :: GATE013.log + census in HUNT012 session.

## UNRESOLVED (all else closed)
- U1 R* mechanism (why suffix-assigned → stop-1). Rule exact; cause open. Next: lldb watch lane buffers during Apple encode (needs encoder-side tracing; beyond dlopen+parser tools; owner-lane).
- U2 lastL=8 exclusion mechanism (7/7 clean k≥4 vs B at 7/9/10). Opinion: 8-bit-code whole-byte fast path. Next: more (8,6/7) samples (3 now) + writer trace.
- U3 B gate: L00-path vs distc=0. Next: craft non-L00 distc=0-with-lanes (multi-block recents-reuse: block2+ matching only inherited recents; or L01 small-random hunt) → check hi + bitC.
- U4 B cells (6,1),(6,5),(8,2): unfilled, predicted CLEAN.
- U5 k=6 lane excess (201 vs ~130): unexplained; no verdict impact.
- U6 clamp mechanism (discard vs terminate-early at ds): behaviorally proven (MOK lengths), mechanism open.
- U7 CR-099: recommend CLOSE as DETERMINISTIC-FUNCTION (this survey supersedes 13+2 with 665+77 exact-pattern census + port MUST).
- U8 single-build validation (host 27.0 26A428 only). Second-build (sim/ramdisk) → GAP-03 row material.

## ARTIFACTS (all in tmp/gap05stale/)
PREDICTIONS.md (pre-committed deck) · probe.py (harness+parser+replay) · forge.py microsweep.py l00big.py xproc.py hunt.py gate.py verifyR.py forensic.py fit.py fit2.py dump14.py btest.py btab.py bmat.py · RUN001-005.log FORENSIC005.log FIT005.log FIT2005.log DUMP14.log FORGE006.log MICRO007.log L00BIG008.log BTEST009.log BTAB010.log BMAT011.log HUNT012.log GATE013.log VERIFYR.log XPROC-A/B.log · SUMMARY.csv EVENTS.json (665) MICROB.json L00B.json (58) XPROC-A/B.json · logs/cell-{001..064}.json.
Wall log: inputs = KICKOFF + 03 + 02(1-1001, one window) + 10§10.2 (ONE window 133/166) + GAPTABLE + own files. Zero forbidden contacts. No decompiler output. No commits.
