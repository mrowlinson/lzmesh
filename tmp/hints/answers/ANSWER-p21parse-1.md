# ANSWER-p21parse-1 (text-256k e09 finder census + retry ladder CLOSED)

Q: per-position finder census (CHAIN/HASH/RETRY/EXTEND), own-code O-COUNT
extension, counts-only. VERDICT: all four delivered below; ladder rule
CLOSED (outer TRY/want × inner F1-fixpoint); NO chains exist on L9
(single-slot cascade, W9 off) — S1 "chain depth" = legs histogram (1-3).

BEDS: tmp/p21memo/{mkq1.py,q1bed.py,q1pos-text.tsv,q1attempts.tsv,
q1builds.tsv} on lanes/p21-memo. Gates: q1probe==port_cli enc+dec 4/4
IDENT; 7/7 ocount text-row + out EXACT (parse/tab/best/rep/slot/extc/
extb = 1/8421376/32620/91157/64434/64703/66938). Load-robust counts,
zero timing. Reconciliations: legs-hist == h1/h2/h3 EXACT (48807/11869/
2907+844all-miss); legs0-visited = 134 rep-hit + 7 end-zone (pos
size-8..size-2, elig-fail); rows 91157 = 91150 distinct + 7 end-zone.

## 1. CHAIN census (text, last/only attempt; n=262144)

visited (loop best-queries) = 32620 (12.4%); take-skipped = 229524
(87.6%, zero probes by construction); peek-only queried = 58537.
probes (=legs+repc+w9) per VISITED: mean 4.305, p50/p90/p99/max =
4/5/6/6, zero-probe 7/32620 (0.02%, end-zone only). Per ALL pos:
240112 probes = 0.916/pos.
W9 walk steps = 0 (default-off confirmed); max depth = 3 legs. There
are no chains to walk — per-query cost = 3 rep-cands + ≤3 slot legs +
~1 extend call (see §4), NOT chain chasing.

## 2. HASH census (1 mult/leg by construction: P11 fused u64 + 1 mult)

hash computes total = 83798 = legs total (0.320/pos overall,
1.308/visited, 0.919/queried). legs/visited: mean 1.308, p50/p90/max
= 1/2/3. legs=={0,1,2,3} over all queried rows = 26730/48807/11869/
3751 (== h1/h2 hits + h3-att; §0).
NO-table-probe positions = 229665 (87.61%): 229524 take-skipped +
141 visited-legs0 (134 rep-hit short-circuit + 7 end-zone).
head_eq: 64586 calls (of 83798 legs — 19212 die at table-miss q
EMPTY/stale), charged 414844B = 6.42 B/call. rep: 156314 candidates
(1.71/entry: nrep=3 cur + nrep=1 peek mix), 166053 exact pairs =
1.06 B/cand (first-byte-miss-dominated). backext (J4 L9-live): 297
calls / 299 pairs — negligible.
cmp-bytes/visited: mean 9.525, p50/p90/p99/max = 10/10/13/18
(slot-charged 208049 + rep-exact 102372 + backext 299 over visited;
all-pos total 581196 = 2.22/pos).

## 3. RETRY ladder: rule CLOSED (outer × inner, measured per attempt)

Rule: OUTER = one emit-build (p14_u37_try); iff ret==0 (STORE-decline)
slow path runs a 2nd want-probe build, then RAW fallback (no 3rd
build: want==0 → RAW directly). INNER (F1 fixpoint, L9 f1 on) =
pass-1 (ncut=0) → split → iff h3n>1 && !P15-P0-skip: ONE re-parse
with cuts (ncut=h3n-1), conv after it0 (cap it<2 never binds here).

| arm | builds (probe,ret) | attempts (ncut,best,tab) | parse |
| text | 1×(0,79169) | a0: 0,32620,8421376 (P15-P0 conv-immediate) | 1 |
| ramp-94 | 1×(0,261969) | a0: 0,1926,8.42MB; a1: 5,8614,8.42MB (F1 re-parse) | 2 |
| ramp-95 | 2×(0,0),(1,0) | a0/a1 = 94-pair; a2/a3 = SAME pair again (TRY-fail + want re-probe) | 4 |
| period-p128/p65 | 1×(0,161/98) | a0: 0,128/65,8.42MB (h3n=1, no F1) | 1 |
| zeros | 0 (owned/run path, parse never runs) | — | 0 |

T4 decomposed: "pays to store" = TRY pass-pair + want pass-pair (each
1926+8614 best, 2×8.42MB tab, 1×0B extend) + RAW emit. Per-attempt tab
= 8421376 EVERY attempt (full re-zero, never incremental). Note: cuts
change visit count 4.5x (1926→8614 same input; litrun-reset path
effect) — parse cost is cut-sensitive. ntok: text 32084 (=32083 takes
+1); ramps 1 (all-miss → lit-run; R/C blocks decided at SPLIT, not
parse); period 1 (single giant take).

## 4. EXTEND census (text; beyond-need, consistent with 64703/66938)

called-pos = 32205/32620 visited (98.7% call extend!). extb|called:
mean 1.047, p99/max = 6/16; extb==0 at 15807/32205 called (49.1%).
Call-heavy, byte-light: ~2 calls/query (rep-leg + slot-leg), ~1B
each, half find zero. Contrast period-p128: 1 call / 262009B (slot-
charged 7B total — hash lookups die at table-miss; rep 3.0B/vis
first-miss). ramp-94/95: 1/2 calls, 0B (100% MISS, ANSWER-4 ✓).

## S1 read for B-PARSESELF

Per best-query (32620): 2.79 rep-entries, 1.98 slot-entries, 2.57
legs/hash, 1.98 head_eq calls, 17.8 cmpB, 1.98 ext calls, 2.05 extB.
Port/query = 193ns (617c); oracle/query-equiv = 33.5ns (107c) IF same
query count — oracle count unknown, M3 counters decide (NEEDS held).
83.8k hash mults cannot hold 510c/query — look to loads/branches/
call-overhead per the mix above, not mults or chains.

## NEEDS (owed back by p21parse, Air slot)

M1/M2/M3 + KNEE per HINT-P21-PARSESELF §5-7 (unchanged). Memo-side
followups staged on request: insert-side hash/store census (i5/h1
sites identified), cut-sensitivity mechanism (1926→8614), per-leg
head_eq outcome split (hit/miss by leg).
