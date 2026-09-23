# REFRESH3-NOTES.md — OPEN-FIXES refresh3 (M15/M16 + R3/PERFMUST-R2/COMP-R3)

Date: 2026-09-17. Folds: GAPLOG-u6k (FINAL) + GAPLOG-u6l (FINAL) +
GAPLOG-u12 (SHAPE-P) + GAPLOG-u15 Task-1 (no code) headers,
FUZZDEC-R3.md (FAIL-narrow), COMP-VERIFY-R3.md (M16-final),
PERFMUST-R2.md (M15 build), DECISIONS M15/M16, AUDIT.md baseline.
No .c read. No commits.

## Source-by-source delta

- u6k (dec EXP-CAP/REV): FINAL Flush 4. 3 replay-region cap/underflow
  guards (zero valid-path change) + loop-top `wblk==ds -> FAIL` C21
  stop-at-fill (reject-only, S4.5 precedence kept). Compile clean;
  7/7 probes (giant-ds cap-prefix at small cap, C21 reject w/
  discriminator proof vs C21-neutralized copy, V1 byte-exact, S2.8/
  end-check/cap-prefix preserved). KEY FINDING: replay provably
  returns <=cap (written+=got<=room inductive), so R3 plen>cap needs
  caller cap>=ds — caller-side fix REQUIRED in port_cli
  (cap=min(walk,DECODE_SIZE), merge/port_cli lane owns it). REV: C21
  is one S4.3 mechanism; R4 decides all-16 coverage. Gaplog flushed
  post-M16-close (M16 notes it absent all round) — merge pending.
- u6l (dec ZA-fetch): Final Flush 3. fo==bo accepted iff no-Huffman;
  unused-nonempty parse+ignore; FETCH2 superseded. Compile clean;
  5/5 probes (sb0-only accept byte-exact, sb>0 fail-closed, V1
  no-regress). MERGED M16. Root pin confirmed on Apple bytes (oracle
  emits fo==bo dist>0 sb0-only). Fuzz closure count needs R4 rerun.
- u12 (enc SHAPE-P): SHAPE-P live (p-periodic 2..8 non-run single-token
  new-dist no-H COMP, L1/L5/L9). 85/85 self-proven, byte-freeze held.
  MERGED M16. COMP-R3: 51/51 periodic COMP cells byte-identical to
  Apple incl thresholds (p2 RAW@22/COMP@23, p7 RAW@28/COMP@29) + N35
  `7f`+`00` pin both sides. E-B2-general narrows to seq/text.
- u15 (enc next-shape): Task-1-only, 44 lines, NO code at read time
  (ends "then shape plan"). Target = next smallest no-H COMP class
  after SHAPE-P. u16: per brief never flushed (not read, outside
  allow). Storm watch: u15 code may land concurrently — no claim
  until a code flush exists.
- FUZZDEC-R3: FAIL (narrow), 107,520 execs, 0 crash/timeout/nondet.
  DUT = M15 build 06:05 (pre-u6k/u6l). Valid-DIFF 61->0, mut-DIFF
  620->5 (residual = expansion-5 byte-identical incl 49B->1.5GB
  stable 3x); ZA 131+1475 and REV 16 SET-identical R2->R3 (0/0
  added/removed); both-refused row-unchanged. DIFF61 scorecard 5/5.
  MTF fix PROVEN; u6j/u14 merge deltas zero-observable on 109,760
  pairs. Gates: P0 expansion-5 (R3R1 + 4 sibs), P1 asym (R3R3/R3R4)
  + reverse (R3R5).
- COMP-VERIFY-R3: M16-final binary. Port COMP 64->117 (R2-subset +2:
  altAB/period7 flips). Self-roundtrip 116/117 (sole miss = M12
  fail-closed both sides). enc ident 159/165 (6 non-ident explained:
  seq/text open, g4neg/p2-n100-e00 legal-RAW both-legs-PASS,
  run62880/1 block-split style). oracle-dec-port 160/165, port-dec-
  oracle 161/165 (misses = 4x n=0 artifact ONLY — R2 Huffman refuses
  CLOSED). Decoder refuses NOTHING above n=0.
- PERFMUST-R2: M15 build. MUST (a) FAIL 90/288 UNCHANGED by-fam
  (random 48 + zeros 42; SHAPE-P not in matrix, L0-cutoff persists);
  MUST (b) FAIL 105/288 -> PASS 288/288 (ALL fams 48/48 — Huffman
  M13 + MTF M15); (c) PASS both; 0 NONDET; xAP 288/288. §3 perf
  gaps reconfirmed (zeros-run dec 3-35x, worst tail deeper 0.008x;
  raw dec 25-40%; raw enc VACUOUS pre-parity). Rig noisy (shared);
  A2 still 1 skewed (noise); R1 transient dips confirmed gone.
- M15: dec-u6i MTF + dec-u6j D-B7 + enc-u14 E-B4 merged, byte-ident,
  gates green (unit 127/0/4, smoke PASS), MTF V1/V2 byte-exact.
- M16: enc-u12 SHAPE-P + dec-u6l ZA-fetch merged, byte-ident, gates
  green (127/0/4, smoke PASS, MTF V1/V2 intact). One-sided window
  seen + closed in-round (115/12/4 -> 127/0/4 via u6l). Oracle-cell
  proofs ident (altAB35 25B, p7-n100 31B).
- AUDIT: baseline unchanged; MTF/E-B4/D-B7/SHAPE-P/ZA items now
  landed+merged vs audit rev. No new audit findings folded.

## Counts

- Closed this refresh3: 10 (DEC-MTF merged+proven, D-B7-IMPL merged,
  E-B4 merged, SHAPE-P-periodic merged+ident, EXP-decoder lane-landed,
  REV-C21 lane-landed, ZA-fetch merged, DIFF61 proven 5/5, R2-Huffman-
  2cell, PORT-DEC-APPLE).
- New this refresh3: 1 (EXP-CAP-CALLER port_cli cap, split from EXP-CAP
  per u6k root-cause proof) + R4-bundle rollover (replaces R3-bundle).
- Open: 14 (was 14, composition rotated): E-B2-general(seq/text) +
  ENC-PARITY tracker, L0-62881, EXP-CALLER, R4-bundle, models
  (R-002/R-100/Q26 + U9-beyond), batch of 7 (D-B6, D-B10, PERF-§3,
  E-B6, E-B5, E-B11, DOCS).
- All F-ADJUD ruled actions remain landed; MTF/D-B7 now merged+proven.

## Ranking rationale (battery impact)

Emission coverage still tops (E-B2 seq/text = biggest ident gap,
u15 codeless). Safety stays P0 but moves caller-side (decoder proven
cap-clean; port_cli cap fix + u6k merge + R4). Boundary over-emit
(L0-62881, reconfirmed M16) third. Proof bundle R4 fourth (decides
EXP-5 gone, REV-16, ZA count, PERFMUST-R3 tails). Models fifth
(unchanged set). Perf/docs batch last (tail worse but ratio-only).

## Reruns owed (verify lanes, not triage)

1. Merge u6k (EXP guards + C21) + port_cli caller-cap fix; re-green
   unit/smoke (watch M6-class one-sided windows).
2. FUZZDEC-R4 full sweep (same pools + decfuzz_r3.py, stable seeds,
   frozen pair, oracle pinned): decides expansion-5 gone, REV-16
   coverage, ZA 131+1475 closure count.
3. PERFMUST-R3 on post-M16 binary ((a) expect still 90/288 — periodic
   not in matrix; §3 tails; M16 no-regress).
4. COMP-verify touch on post-u6k binary (reject-only + cap guards;
   expect no corpus delta; MTF V1/V2 + N35 re-pin).
5. A2 quiet-rig rerun + Linux LSan/ASan on u6h malloc paths (owed).
6. 64K-run unit case (M12 boundary; max vector still 4096).
7. Q26 collision cell + F §2 MTF confirmatory vector vs Apple (owed).
8. R3R1 49B->1.5GB as EXP regression cell post-caller-fix.

## Staleness traps avoided

- R3 DUT (06:05 M15) = pre-u6k/u6l: its EXP-5/ZA-131+1475/REV-16 do
  NOT contradict u6k/u6l (all flushed/merged after freeze).
- PERFMUST-R2 DUT = M15 (pre-SHAPE-P/u6l): (a) 90/288 says nothing
  about periodic COMP; (b) 288/288 predates u6l (u6l only widens).
- COMP-R3 DUT = M16-final (post-u6l, pre-u6k): zero-refuses-n>0 does
  not cover C21 reject-only delta — post-u6k touch owed (item 4).
- M16 "u6k gaplog absent" = timing (u6k flushed post-close), not a
  missing lane — u6k FINAL read this refresh.
- u15 "E-B2 work" = Task-1 reads only (44 lines); no code, no claim.
- (a) 90/288 by-fam identical R1->R2 is matrix shape (no periodic
  cells), not evidence against SHAPE-P (COMP-R3 proves periodic).
- R1 transient dips (64K-L9 text-dec both sides, text-64K-L5 port-enc)
  confirmed gone in R2 — not regressions, not signals.
