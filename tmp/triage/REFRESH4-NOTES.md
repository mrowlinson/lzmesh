# REFRESH4-NOTES.md — OPEN-FIXES refresh4 (M17/M18/M19 + R4/COMP-R4/CLAIMS-AUDIT)

Date: 2026-09-17. Folds: GAPLOG-u6m (NO-OP) + GAPLOG-u15/u16/u17
headers, FUZZDEC-R4.md (FAIL-regression), COMP-VERIFY-R4.md
(M18-final), CLAIMS-AUDIT.md (26 PROVEN / 18 LANE-ONLY / 7 CONTRA),
DECISIONS M17/M18/M19. u6n: no file (not landed). No .c read.
No commits.

## Source-by-source delta

- u6m (dec multi-block closer): NO-OP FINAL. 7/7 probes: P3 forged
  53B 2-block valid-OptB decodes 62881B exact; P4 u16-identical
  walk-62881 + decode-0 (M18 leg1 reproduced); P5 3-block 79B
  exact. Root pinned enc-side (later litc off-by-one, C18
  underuse). Zero dec bytes touched. Verdict: BYTES MALFORMED,
  decoder correct — confirmed by u17+M19.
- u15 (enc SHAPE-P-LONG): LIVE + MERGED M18. Gate diff vs u12:
  skip G4 iff long-take (ml>38); reuses u12_emit (no new emit).
  33/33 byte-freeze + self-check (AABA100 e05 28B COMP, AABA400
  32B vs oracle 33B). Merge proof: 45 diffs ALL RAW->COMP zero
  reverse. COMP-R4: 8/8 flips self-exact + oracle-accepts.
- u16 (enc M12 multi-block): LIVE + MERGED M18 but ROUNDTRIP
  REFUTED (M17 4-leg + M18 reproduction): self AND oracle
  fail-closed on 53B. Assumed per-block pre-emit (wrong).
  Audit #48 CONTRA [open] -> resolved by u17 this refresh.
  E1 37/37 VOID as roundtrip evidence (C7 precedent).
- u17 (enc later-block fix): LIVE + MERGED M19. Later blocks
  extra=ds-3 (rest=bs-3, OptA); first block frozen. M19 3-leg
  proof POSITIVE (self + oracle-dec-port + port-dec-oracle all
  rc=0 exact). M12 CLOSED as roundtrip; G8 ident open.
- FUZZDEC-R4: FAIL-REGRESSION, 107,520 execs, 0 crash/timeout/
  nondet, 0 valid-row findings. DUT = 95aeac3f (M17 dec+cli;
  oracle pinned bit-identical R2->R4). Targets closed: exp-5
  GONE 5/5, valid-ZA GONE 131/131, REV 8/16 closed (non-e00).
  Regressions (pure M17): TRUNC-1024 2,698 (1024B-prefix rc=0
  vs oracle full; 0->1024 fallback sig) + REV-1968 1,968 new
  (231 full-accept + 1,736 plen-1024 + 1 raw-1). ZA-mut
  1,475->417 strict subset. 6 repros R4R1-R4R6.
- COMP-VERIFY-R4: M18-final binary (95aeac3f, same sha as R4
  DUT — dec/cli identical, enc M18). 179 cells (165 verbatim +
  14 new). Port COMP 117->130, self 128/130 (2 M12 fail-closed,
  since closed by M19), oracle-dec 173/179, port-dec 175/179
  (n=0 artifact only), ident 162/179 (+3 gen62881), N35 HOLDS,
  0 nondet. EXP sweep: 32/32 legit cap cells ident, no
  over-emit; 1 mutant edge (ds-only cap512, port stricter,
  fail-closed — R-015/R-016).
- CLAIMS-AUDIT: 26 PROVEN / 18 LANE-ONLY / 7 CONTRA (5
  resolved, 2 open = #39 u10-CNT + #48 u16, same M12 root —
  both resolved this refresh by M19). Adopted: PROVEN vs
  MERGED split labels, merge-proof pointer gate, E1 limits,
  boundary-pair gate, DECISIONS-diff-first refresh. Re-verify
  list folded into rank-3/5 (R5-bundle does #16/#17/#19/#46;
  #14 D-B7 boundary + #28 Huffman end-to-end + #49 now
  closed-by-COMP-R4-gen62881 still owed).
- M17: dec-u6k + port_cli min-cap merged, P0 proof 1536B ident,
  unit 318/0, smoke PASS. u16 REFUSED (compverify refutation).
- M18: enc-u16 + enc-u15 merged per coordinator order, M17
  refusal grounds REPRODUCED (53B live, roundtrip NOT), gates
  green (318/0). u15 45-diffs proof positive.
- M19: enc-u17 merged, M12 3-leg POSITIVE, unit 377/0 (L0cap
  XFAIL->PASS), smoke PASS. M12 CLOSED as roundtrip.

## Counts

- Closed this refresh4: 7 (M12-roundtrip PROVEN, u15-merged +
  oracle-accepts, EXP-decoder PROVEN, EXP-caller PROVEN,
  REV-non-e00-8 PROVEN, ZA-valid-131 PROVEN, R4-bundle ran).
- New this refresh4: 2 P0 regressions (TRUNC-1024, REV-1968) +
  R5-bundle rollover + C11 conflict + R-015/R-016 edge.
- Open: 15 (was 14): 2 P0 + 2 P1 fuzz + E-B2-general + PARITY +
  R5-bundle + models + batch-7.
- Audit CONTRA-open 2->0 (M12 root closed both).

## Ranking rationale (battery impact)

Regressions top (P0, blocks promotion, 4,666 new rows, silent
truncation + silent acceptance — worse than fail-closed).
Emission second (seq/text = biggest ident gap; U15 narrowed it).
Proof bundle third (R5 decides 5 items incl M19 corpus touch).
P1 fuzz remainders fourth. Models fifth (added G8 + U15-G4LONG +
R-015/R-016). Perf/docs batch last (unchanged).

## Reruns owed (verify lanes, not triage)

1. Dec-lane fix: TRUNC-1024 cap path (1024 fallback scope) +
   REV-1968 leniency; keep R4 closures (exp-5, valid-ZA, 8 REV).
2. Merge fix + re-green unit/smoke (watch M6-class windows).
3. FUZZDEC-R5 full sweep (same pools + decfuzz_r4.py, stable
   seeds, frozen pair, oracle pinned): TRUNC gone? REV-1968
   gone? ZA-417 closure? REV-e00-8 coverage?
4. COMP-verify R5 on post-M19 binary (M12 corpus legs, M19
   no-regress, MTF V1/V2 + N35 re-pin, U15 delta re-check).
5. PERFMUST-R3 on post-M19 binary ((a) expect zeros-L0 move;
   §3 tails; no-regress).
6. D-B7 positive boundary probe (T62912/62913 + R62880/62881,
   both sides, merged binary — audit #14).
7. Huffman-emit end-to-end cell + oracle cross-decode (audit
   #28; relabel u5/u8-E-B6 LANE-ONLY until then).
8. R4R1/R4R2 as TRUNC regression cells + R4R3 as REV regression
   cell post-fix.
9. A2 quiet-rig rerun + Linux LSan/ASan (still owed).
10. Q26 collision cell + F §2 MTF confirmatory vector (owed).

## Staleness traps avoided

- COMP-R4 DUT (M18-final 95aeac3f) = pre-M19: its 2 M12
  fail-closed legs do NOT contradict M19 (u17 landed after).
- FUZZDEC-R4 DUT (95aeac3f, M17 dec+cli) = pre-M18/M19: says
  nothing about u15/u16/u17 emission (dec-only campaign).
- Same sha 95aeac3f in both R4 reports = same binary (dec/cli
  identical; enc M18 in COMP-R4's own build window). No conflict.
- R4 "8 REV survive" = carried e00 subclass (C21 gap), not a
  C21 refutation — non-e00 8/8 closed as predicted.
- u16 E1 37/37 green + both-sides-refuted = C7 precedent, not
  evidence for any open roundtrip claim.
- (a) 90/288 still M15-DUT (no PERFMUST-R3 yet); says nothing
  about U15/M12 cells.
- Audit "R4 absent" + "triage stale M17/M18" notes are
  pre-refresh4 observations — both resolved by this refresh.
