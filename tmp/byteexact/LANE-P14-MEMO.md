# LANE-P14-MEMO (Tue Sep 29 2026, research-only, zero port/)

Base 12c845b0 (lane-4). Branch lanes/p14-memo, worktree tmp/wt-p14-memo.
Brief: STRUCTURAL bets only (micro era over) + mailbox (poll <=15min).
No Air compute, no port/ code. All refs enc.c @12c845b0, read first-hand.

## Verdicts (numbers first)

- Gap: text-enc L1/L5/L9 +78/+125/+314%, mixed L5/L9 +26/+138%
  (README @12c845b0, Air n35 SEP, Apple pipe-floor understates).
- S1 P11-B want/emit build fusion: +35-45% DERIVED on kept-u37
  (all 5 gap cells). Kills emit's front (parse+F1+split+tables);
  parse-calls/large-encode 6->3. Design: lazy takes-copy at
  success points (:17419/:17777) + emit resume at h3_multi-entry
  (:17414). ~40 lines. Branch-neutral (O(1) branches/encode).
- S2 want-chain census: chain ~= 5-10% of enc DERIVED (range, see
  arithmetic); realistic capture +3-5% iff bed greens. Bed-only.
- Store-side: CLOSED (F1/F2/F3/F4/D5a ledger in
  ANSWER-p14-f2sites-1). f2sites slot2 released, no Air burned.
- Mailbox: 2 Q answered (p13-spanfuse-1, p14-f2sites-1), 0 open at
  close. p12-stores-1 / p10-tabinit-1 answered pre-wave.

## P11-A ratio arithmetic (S2 chain-share derivation)

Pre-P11 enc = C+3B, post = C+2B (B = u37_build, C = chain+dispatch).
Observed x1.42-1.48 (LANE-P11-PROBE: text +42.1/+42.6/+48.3, mixed
+36.1/+39.6/+45.9). r=1.43: 0.14B = 0.43C => C ~= 0.33B. r=1.48:
C ~= 0.08B. => C ~= 0.1-0.35B (SENSITIVE near r=1.5 — range, not
point) => chain ~= 3-12% of post-P11 enc; working ~= 5-10%.
S1a cross-check: W8 re-profile parse 38/33 + catchup 29/25 (both
builds) => halving fronts ~= -30% enc => +35-45%. Consistent.

## Own-source audits (first-hand, @12c845b0)

- S1a byte-proof: h3_multi/h3_probe/f1_rescue const toks
  (:16843-16844/:16220-16222/:16818-16826); streams/suffix read-only
  (:17470-17550/:17646-17654); F1 restores toks0 (:17432-17434,
  :17440-17443); tail table-free except out:-free (:17412-17886);
  h3_multi NULL-contract :16934-16936; u37 callers all in-file
  (:1506/:1652/:1662/:1808/:1817/:1939, zero external).
- Bench-irrelevant: u35/u35m NCAP-decline (16393 < 128K); u35m6 IN
  range (S2 suspect #1); d1 n<=62 (E2 parked); L0/zeros 0 builds.
- Over-read kill: load_n OOB-safe :195-198, src exact-size =>
  unconditional-fuse illegal for library inputs (with prejudice).

## Consumed (brief: >=1 or why none)

- LANE-P11-PROBE census (want37/emit37/build/parse/reparse counts,
  x1.42-1.48) — S1/S2 ceilings derived from it.
- ANSWER-p10-tabinit-1 arm2 (6-parse backlog routing) — S1 is its
  grandchild (P11-A killed re-want; S1 kills probe-vs-emit).
- ANSWER-p12-stores-1 (D5a bankruptcy, no predicated store) —
  binds S1 branch-neutral + store-side closure.
- HINT-P13-SPANFUSE2 (S0-S4) + HINT-P13-PACK2 (B0-B6) — all items
  resolved-or-routed (S1-S4 closed this wave; B6 rider in S2 bed).
- HINT-P11-PARSE-NEON P2 (NEON closed) + HINT-P11-STORES D5d
  (qlink 0/319600) — cited in answers/parked.
- QUESTION-p14-f2sites-1 (V3 autopsy: branch-ceiling 2.2%,
  nested-strip=V1, over-read illegality) — confirmed + extended
  (cross-pos carry kill, with-prejudice rule, g6 verdict).

## Files (this branch, docs-only)

- tmp/hints/HINT-P14-STRUCT.md (S1/S2/exts/parked/order).
- tmp/hints/answers/ANSWER-p14-f2sites-1.md (family-CLOSED verdict).
- tmp/hints/answers/ANSWER-p13-spanfuse-1.md (NO-V3 verdict).
- tmp/byteexact/LANE-P14-MEMO.md (this file).
Mailbox drops: HINT + 2 ANSWERs copied to main tmp/ (in-wave
visibility for p14-struct THIRD slot + parent; uncommitted scratch
per precedent). Claim filed at start, removed at end. No push.

## Provenance

Worktree tmp/wt-p14-memo only; main checkout untouched except
mailbox drops (HINT + 2 ANSWERs) + CLAIM (removed). Zero port/,
zero tests/, zero Air. Derived (not measured) numbers labeled
DERIVED throughout; struct lane beds before any timing claim.
