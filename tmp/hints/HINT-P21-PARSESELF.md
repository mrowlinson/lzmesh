# HINT-P21-PARSESELF (proactive push 1; macro-scale re-rank + B-PARSESELF/KNEE beds)

CONSUMES: P20 closes 1-8 + LANE-P20-RATIO + HINT-P20-PARSESELF-SITES (priors,
NOT re-derived: 64|65, T4, F5-mapping, C-SLOPE untouched). TARGET: text-256k
enc L9 TRUE gap 5.75x in-process (port 6288666ns vs orc 1093666ns, Air
in-process medians n=70/11b). Memo box local: ZERO timing claims; all NEW
numbers = arithmetic on filed medians/counts (load-robust).

## 1. Gap budget (NEW arithmetic on filed medians)

Abs gap 5195us / 262144B = 19.82ns/B = 63.4c/B @3.2GHz (parent ~64c/B ✓).
Port abs 24.0ns/B (76.8c/B); orc abs 4.17ns/B (13.4c/B). Micro-whale site
ranking (sized from 82us SEP) does NOT survive this scale — re-ranked §4.

## 2. Degenerate-subtraction split (NEW, UPPER BOUND both sides)

zeros skips parse+tab both sides (ANSWER-5: parse=0/tab=0):
port parse-attributable ≤ 6288666-82010 = 6207us (98.7% of text);
orc ≤ 1093666-142895 = 951us (86.9%). Ratio-of-attributable 6.53x >
headline 5.75x (orc floor higher). VERDICT: ≥87% of BOTH sides' text
time sits above the degenerate floor — parse+tables+extend hold the gap.
Caveat: emit scales 27B vs 79kB uncorrected; exact split = M2 below.
Emit-scale contribution ≤13% even before correction (S6-dead stands).

## 3. S1 per-query budget from filed ocount text row (NEW arithmetic)

best 32620 = 0.124/B; slot 64434 = 1.98x best (2-ladder); rep 91157 =
2.79x best with rep_hit 134 (0.15% hit — 99.85% dead rep queries, count
cost in M2); legs h1/h2/h3 48807/11869/2907 = 75.8/18.4/4.5% of slot,
all-miss 851 (1.3%, shallow chains). ext 64703 calls / 66938B = 1.03
B/call, 0.26 B/B — extender NOT byte-whale, but 2 calls/query.
Port/query 6289us/32620 = 193ns ≈ 617c; orc/query-equiv 1094us/32620 =
33.5ns ≈ 107c (IF same query count — oracle-side count unknown,
counters decide). Excess ≈ 510c/query. tab 8.42MB once/encode ≈
1.3GB/s-equivalent — negligible fraction; per-query cost dominates.

## 4. Macro-scale site re-rank (NEW verdicts)

- S1 finder $/query: STAYS TOP (510c/query excess). Counters split
  cache-vs-compute (§5 M3).
- S2 footprint: ELEVATED (8.4MB table re-touch pattern unknown). KNEE
  decides (§6).
- S3/E3 passes: RE-OPENED. Dead-by-overprediction was scale-specific:
  full-pass ~1.6ms (P20 E3) = 31% of 5.2ms — plausible contributor now;
  sole-cause needs ~3+ full passes (unlikely). instr/B falsifier.
- S5/E5 hash op-class: DEMOTED to DEAD-primary (64-bit mixer ≈ +1c/pos
  << 63c/B; one-glance confirm only, spend nothing).
- S4 branches: DEMOTED (510c/query = ~25 misps/query as sole cause —
  implausible; opportunistic read during M3).
- S6 emit: DEAD stands (§2 bound + shared-backend precedent).
- A1 store path: SEPARABLE second whale (P20 close 1). All-C text has
  zero R — A1/T4 cannot touch this cell. Text beds must not conflate.

## 5. B-PARSESELF bed design (3 methods)

- M1 subtraction (§2 DONE): parse lane re-verifies with gated medians +
  period-arm cross-check (period 183us SHAPE path = second floor).
- M2 phase timers, instrumented OWN build (port-side EXACT split):
  clock_gettime around u37_parse / rep_best / slot_best / extend spans /
  Huffman-emit per block / table memsets; anchors all exist in
  tmp/p20m1/mkinstr.py (reuse, don't rewrite); Air in-process text-256k
  e09; byte-ident gate vs port_cli (P20 rule). PREDICT parse ≥85%
  port-side (from §2). Implementor: parse lane or next memo.
- M3 counters (Air, parse lane): instr/B, L1D-miss/B, L2-miss/B,
  misp/B, imul64/crc glance. PREDICTS: S1-cache → L1D-miss/B excess ×
  ~4-10c ≈ 63c/B; S3 → instr/B ≈ 2-6x; S1-compute → instr/B ≈ 1x +
  chain depth from head_eq-calls counter (anchor pattern exists in
  mkinstr W9 span — generalize on request).

## 6. WORKSET-KNEE grid

n = text-prefix {1k,4k,16k,64k,128k,196k,256k} + 512k concat
(off-corpus, roundtrip-gated), e09 in-process medians both sides +
per-n ratio curve + text-256k anchor per session. PREDICT S2: ratio
flat then step at knee, port knee ≠ orc knee. PREDICT S1-scale-free:
ratio ≈ 6x flat all n. Mixed: rising. Verdict kills S2 either way
(P20 rule stands). Byte half CLOSED (G2-prefix IDENT 7/7) —
timing-only bed.

## 7. NEEDS (owed back by p21parse, Air slot holder)

M1 verification medians + M2 phase table + M3 counters + KNEE curve +
per-session text anchor. Memo holds O-COUNT/D-CENSUS reuse for
followups (chain-step counter + retry-ladder 2x-vs-4x mechanism from
ANSWER-4 staged on request).

## 8. Non-beds (P19 rule — do not re-probe)

64|65 SHAPE edge, T4 parse-then-discard, F5 folded-16KiB mapping,
C-SLOPE, G2 prefixes, 4-class shapes, ramp 94|95 flip, boundary cuts,
splice ds maps, period outputs, tiny-n arms, E1, E6, A2, A3, (a),
(c). Re-bed only on new contradicting evidence.
