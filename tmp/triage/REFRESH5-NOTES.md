# REFRESH5-NOTES.md — OPEN-FIXES refresh5 (M20 + FUZZDEC-R5 + DIVERGENCE-R4 + u6p/u18)

Date: 2026-09-17. Folds: DECISIONS M20, FUZZDEC-R5.md
(PASS-WITH-KNOWN-REMAINDER), DIVERGENCE-R4.md (M16 DUT: E1
x20372 + E2a x234 + E2b x1, decode-0, adv-0), GAPLOG-u6p
(wrap-split lane-complete) + GAPLOG-u18 (SHAPE-P-SUF
lane-complete) headers. No .c read. No commits.

## Source-by-source delta

- M20 (CLI-cap fix): port_cli.c ONLY — dec cap = env when
  DECODE_SIZE set, else walk; 0 -> 1024 fallback kept for the
  no-env path only. R4R1/R4R2 IDENTICAL (was 1024), R4R3/R4R4
  both-refused (was port-ok 1024); R4R5/R4R6 unchanged (non-cap
  P1, bigger cap cannot flip refuse->accept). Expansion-5 holds
  (three-way ident, no gigabyte); 1536B short-dst preserved;
  no-env walk exact. Gates: build zero-warning, unit 377/0
  (M19-identical), selftest OK, smoke PASS.
- FUZZDEC-R5: PASS-WITH-KNOWN-REMAINDER. 107,520 mutants +
  2,240 valid checks (109,760 pairs), ~239k execs, 0 crash /
  timeout / nondet / valid-row findings. TRUNC-1024 GONE
  (2,698 -> 0, all both-ok-equal); REV 1,976 -> 8 carried e00
  (1,968 M17-new -> both-refused); ZA 417 set-identical
  (added 0 removed 0, same op/sel split); DIFF 0 everywhere.
  Findings 5,091 -> 425. Both-ok +2,698 and both-refused
  +1,968 exact. Repros R5R1 == R4R5, R5R2 == R4R6 byte-identical
  (seed-stability proof). Verdict: safe to promote on the
  decoder-differential axis; remainder is lane-owned P1.
- DIVERGENCE-R4 (full battery, M16 DUT — STALE vs HEAD):
  59,752 cells, ENC_DIFF 20,607, ALL other buckets 0. E1 20,372
  port-RAW-vs-Apple-COMP (pure enc match-finding gap; both sides
  decode fine, zero DEC rows; smallest e00 n=43 zeros,
  e01/e05/e09 n=24 runs). E2a 234 e00 multi-block split miss
  (Apple 2-3 blocks o=53B x135 / o=79B x99, port ONE 27B block;
  E00 budget-cap ds=16385, S5.4c). E2b 1 packing diff (n=37 e01,
  bo/fo 21 vs 19). Decode ZERO (R2 30,432 refuses + R3
  wrong-bytes all gone), adv 180/180. Post-M16 landed (u6k,
  cli-cap, u15, u16, u17) narrows E1/E2a unmeasured — rerun
  decides current counts.
- u6p (dec RACER-P, lane-complete, merge-pending): u32-wrap
  split — decode_len reports wrap, lit_run FAILs on wrap (e00
  REV-8 reject), match_len saturates to UINT32_MAX (ZA
  clamp-accept via existing match_take). 6 hunks, D-B2 region
  only. Probe 8/8 ALL-PASS + discriminator flips (P1 20->0,
  P2/P4 0->18 = exactly this edit). R4-row proof not claimable
  in-lane (bins + oracle outside wall); FUZZDEC-R6 decides.
  HOLDs: DUP-dummy flip, Huffman overread-consume, R-018.
- u18 (enc SHAPE-P-SUF, lane-complete, merge-pending):
  p-periodic 9..32 non-run single-token new-dist + suffix lanes
  COMP at L1/L5/L9. Seam u12 -> u15 -> u18, fires only where
  want_comp == 0. 38/38 byte-freeze + 914/914 self-check (70/72
  COMP, was 0/72; 2 slots-dirty fail-closed). Byte-identity NOT
  claimed (S5.9.a, C7 E1-coherence only). Narrows E1 p9..32
  subclass post-merge; COMP-VERIFY decides ident (expect
  G8-class delta, U18-HUF).

## Counts

- Closed this refresh5: 4 (TRUNC-1024 PROVEN, REV-1968-new
  PROVEN, M20-merge PROVEN, FUZZDEC-R5 leg ran) + C11 closed.
- New this refresh5: 5 (E1, E2a, E2b, u6p-merge, u18-merge).
- Open: 18 (was 15): 0 P0; 2 P1 fuzz (ZA-417 + REV-e00-8,
  both R5-confirmed carried); encoder docket E1/E2a/E2b +
  E-B2-general + ENC-PARITY; 2 merge-pending (u6p, u18);
  rerun bundle (COMP-R5 + PERFMUST-R3 + fullbattery-R5 +
  FUZZDEC-R6); models lump; batch-7.

## Ranking rationale (encoder now critical path)

Decoder P0s gone with R5 proof (added 0 rows, valid clean) ->
encoder docket tops (20,607 measured cells, stale-high).
u6p merge + FUZZDEC-R6 second (last decoder remainder,
mechanism landed lane-side). Proof bundle third (decides 8+
items incl E1/E2a re-census). Models fourth (+ U18 gaps).
Perf/docs batch last (unchanged).

## Reruns owed (verify lanes, not triage)

1. Merge u18 (+ u6p) + re-green unit/smoke (watch M6-class
   windows; u18 seam is additive, u6p D-B2-region only).
2. COMP-R5 post-merge (u15/u17/u18 ident? E2a-current?
   MTF V1/V2 + N35 re-pin, U15 1B delta re-check).
3. Fullbattery-R5 post-merge (E1/E2a re-census; expect drop
   from 20,607).
4. PERFMUST-R3 ((a) move? §3 tails; no-regress).
5. FUZZDEC-R6 post-u6p-merge (ZA-417 + REV-8 flips? zero new
   rows? same pools + frozen pair + pinned oracle).
6. D-B7 positive boundary probe (audit #14, still owed).
7. Huffman-emit end-to-end cell + oracle cross-decode
   (audit #28).
8. A2 quiet-rig rerun + Linux LSan/ASan (still owed).
9. Q26 collision cell + F §2 MTF confirmatory vector (owed).

## Staleness traps avoided

- DIVERGENCE-R4 DUT = M16 build (dec u6i/u6j/u6l + enc
  u14/u12): E1/E2a counts are ceilings, not HEAD state.
  Post-M16 u15/u17 narrow them; u18 pending.
- R4 battery decode-0 (valid cells) vs R4 fuzz regressions
  (mutants) are different axes — no contradiction. M20 + R5
  closed the mutant axis except carried P1.
- u6p/u18 self-probes are E1-coherence only (C7 precedent) —
  merge + battery/fuzz reruns decide counts and identity.
- (a) 90/288 still M15-DUT; says nothing about u15/u17/u18.
- R5R1/R5R2 == R4R5/R4R6 bytes is seed-stability proof, not
  new vectors. R5 added 0 rows in every bucket.
- M20 behavior delta is exactly env-set + walk<env; walk>=env
  and no-env paths are value-identical to M17 by construction.
