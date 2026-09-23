# PINSET-R14 — FULL 38-pin battery on pack9-state enc (13/13-CLOSED)

Role: testlane FULL pin. Re-runs FLOOR legs vs post-pack9 tree + fresh
battery cite. No commits. Wall: sibling ONLY (R14-PLAN + R14-FLOOR +
GAPLOG-pack9 + Q15-ANSWERS/JSONs + lane enc + M38 CLI + own-lane files).
Zero oracle contact; filed bytes ONLY.

## Freeze (TODAY, pack9-state)

- Tree ENC = `tmp/implenc/lzmesh_enc.c`: 262577 B / 7413 lines /
  sha256 `0a4122e04d3229afc0cd30ae90c6c779025b6c8a874aa52e56cf1dc18fbd5f59`.
- Pack9 markers live: `grep -c pack9` == 5 (floor 0);
  SHAPE-E5/SHAPE-H1/u33/u35 hits 95; `LZMESH_U18_PMAX 56u` + guards
  intact (u18 T5 baseline preserved).
- Delta vs floor (229866 B / 6538 lines / `2539a8ce…`): +32711 B,
  +875 lines (u33 SHAPE-E5 + u35 SHAPE-H1 + 6-line wiring per GAPLOG-pack9).
- Harness: `out-r14/run_r14b_one` (one-shot) + `out-r14/run_r14b_emit`
  (fresh-emit dumper) + `out-r14/run_r14b_sweep.py` (staging driver),
  all exit 0; `cc -std=c11 -Wall -Wextra -O2` zero warnings enc +
  harness (build logs `build-r14b-one.log`, `build-r14b-emit.log` empty).
  `selftest_pack1=0` every run (13/13 sweep + 13/13 emit dumps).
- Goldens: staged `vec-r14/<vec>.{in,gold}` (floor staging, sha-pinned
  by `MANIFEST-R14-pack8.txt`); fresh pack9 bytes in `<vec>.emit`;
  pack8 emits preserved in `vec-r14/pack8emit/` (hold-compare keys).
  No 70000 cap (ENC pins).
- Logs: `out-r14/sweep9.log`, `out-r14/emit9-<vec>.stderr`,
  `out-r14/enc9/` (ENC-18 outputs).

## Block 1 — IDENT-PINS (13/13 byte-exact, one-shot + cmp-verified)

| pin | vec | gold | emit | verdict |
| R14-I01 | d06 | 23B | 23B | IDENT (one-shot + cmp clean) |
| R14-I02 | f1 | 29B | 29B | IDENT (one-shot + cmp clean) |
| R14-I03 | f2 | 32B | 32B | IDENT (one-shot + cmp clean) |
| R14-I04 | f3 | 49B | 49B | IDENT (one-shot + cmp clean) |
| R14-I05 | f4 | 25B | 25B | IDENT (one-shot + cmp clean) |
| R14-I06 | r43 (Q15-r) | 30B COMP | 30B | IDENT (one-shot + cmp clean) |
| R14-I07 | d8 (Q15-s) | 36B COMP | 36B | IDENT (one-shot + cmp clean) |
| R14-I08 | d9 (Q15-s) | 42B COMP | 42B | IDENT (one-shot + cmp clean) |
| R14-I09 | t5a (Q15-t) | 57B RAW | 57B | IDENT (one-shot + cmp clean) |
| R14-I10 | t5b (Q15-t) | 84B COMP | 84B | IDENT (one-shot + cmp clean) |
| R14-I11 | h6 (T5) | 84B COMP | 84B | IDENT (one-shot + cmp clean) |
| R14-W01→I12 | e5 (Q15-p) | 80B COMP | 80B | IDENT-CLOSED (u33; one-shot + cmp clean) |
| R14-W02→I13 | h1 (Q15-q) | 402B COMP | 402B | IDENT-CLOSED (u35; one-shot + cmp clean) |

Verify line: 13/13 IDENT byte-exact, first-dif n/a. HOLD→CLOSED.

## Block 2 — DIF-WATCH (2/2 IDENT-close, byte-exact)

| pin | vec | gold | pack9 emit | verdict |
| R14-W01 | e5 (Q15-p, C-exact n=510) | 80B COMP sha `7294a0f5…` | 80B sha `7294a0f5…db7c4d` == gold | IDENT-CLOSED (u33 SHAPE-E5 2-token parse; cmp clean vs gold; pack8 hold key `e85e2078…` superseded) |
| R14-W02 | h1 (Q15-q, SHUF7 n=510) | 402B COMP sha `71f3b152…` | 402B sha `71f3b152…1fc221` == gold | IDENT-CLOSED (u35 SHAPE-H1 HUF-payload path; cmp clean vs gold; pack8 hold key `76b81f73…` superseded) |

Mechanism (per GAPLOG-pack9, behavior confirmed on this rig by
byte-exact COMP tags): W01 2-token concat-sequential parse (tc=2);
W02 L1-only lit-HUF payload path. No unexpected byte-shift anywhere
(all other 11 pins bit-identical to floor).
Verify line: 2/2 adjudicated IDENT-close byte-exact. CLOSED.

## Block 3 — GOLDEN-PINS (7/7, no drift + 1 md erratum)

Checker: `out-r14/check_r14b_golden7.py` (rc=0). Staged `vec-r14/*.in`
+ `*.gold` vs `res_q15_{p,q,r,s,t}.json` filed hex + ANSWERS OUT shas:

| pin | vec | staged gold sha | filed | verdict |
| R14-G01 | e5 | `7294a0f5…db7c4d` | L24 `7294a0f5…db7c4d` | MATCH (IN+gold == JSON hex) |
| R14-G02 | h1 | `71f3b152…1fc221` | L41 `71f3b152…1fc221` | MATCH (IN+gold == JSON hex) |
| R14-G03 | r43 | `b8b3f3e1…b29bad` | L59 `b8b3f3e1…b29bad` | MATCH (IN+gold == JSON hex) |
| R14-G04 | d8 | `c8f23ec5…9f4f82c` | L78 `c8f23ec5…9f4f82c` | MATCH (IN+gold == JSON hex) |
| R14-G05 | d9 | `ce84bc6a…c44efc` | L83 `ce84bc6a…c44efc` | MATCH (IN+gold == JSON hex) |
| R14-G06 | t5a | `534a3970…32c4d7e` | L101 `534a3970…32c4d7e` | MATCH (IN+gold == JSON hex) |
| R14-G07 | t5b | `33deeada…4b55431` | JSON `sha256` field EXACT | MATCH (IN+gold == JSON hex; see erratum) |

Erratum (new, parent-owed): ANSWERS.md L106 prints a 65-char sha
(`…8eaaac3f…`, extra `a`) — cannot equal any sha256. Staged t5b.gold
is correct: == JSON `hex` bytes, == ANSWERS spelled OUT_HEX[84B],
sha == JSON `t5b.sha256` field `33deeada8eaac3f…` exactly. No byte
drift; the md line has the typo. (Floor §Block-3 claimed a 64-char
MATCH vs L106 — that claim is suspect for t5b; bytes were right.)
IN sizes: 510/510/43/504/504/51/510 as filed.
Verify line: 7/7 golden bytes match filed (6/7 md-sha lines + G07 via
JSON sha field + spelled OUT_HEX). HOLD.

## Block 4 — ENC-REGRESSION (18/18 IDENT + battery cited + spot 4)

CLI: `ios_golden_cli` (M38 port, sha256
`d055b23475a2d54aa8594edd6c7d6dbfa7aa8b200803c425d41f092c8d1087ff`
— identical to floor binary). Legs: 6 `vec-iosr1/enc/e-*.raw` x 3
sels, rc=0 + stderr silent + byte-exact vs filed `.bin` each leg.
Outputs: `out-r14/enc9/<input>-<sel>.out` (+ `.stderr`, all empty;
36 files).

| input | e01 | e05 | e09 |
| flip (31B) | IDENT | IDENT | IDENT |
| u19 (24B) | IDENT | IDENT | IDENT |
| n44 (44B) | IDENT | IDENT | IDENT |
| run100 (100B) | IDENT | IDENT | IDENT |
| zero64 (64B) | IDENT | IDENT | IDENT |
| abc100 (100B) | IDENT | IDENT | IDENT |

Verify line: 18/18 IOS-ENC IDENT, rc=0 x18, stderr silent x18. HOLD.

Battery (record, not redo): GAPLOG-pack9 FLUSH4 cites
`run_pack9_battery` (pack7 runner rebuilt vs landed pack9 object)
ALL-OK 14/14 (selftest + 5 counts + S3.3 + empty-region + dist 7/7
+ h6 x5), enc warning-free, 2 pre-existing throwaway-only warnings
unchanged. Not rebuilt on this rig (pack9-owned runner, walled);
this rig re-greens the identity surface instead — spot 4, all
cmp-clean with selftest=0: e5 80B COMP (CLOSED), h1 402B COMP
(CLOSED), r43 30B COMP (floor pin), t5b 84B COMP (floor pin).
Spot evidence: `sweep9.log` (13 selftest=0 + 13 IDENT) +
`emit9-{e5,h1,r43,t5b}.stderr`.

## VERDICT: GREEN — 13/13-CLOSED (100%)

- IDENT-PINS 13/13 byte-exact (11 floor HOLD + e5/h1 CLOSED).
  One-shot IDENT x13 + independent `cmp` clean on fresh
  `run_r14b_emit` bytes x13. Zero regressions.
- DIF-WATCH 2/2 IDENT-close byte-exact (u33 parse + u35 payload).
- GOLDEN-PINS 7/7 bytes match filed (6/7 md-sha + G07 JSON-sha;
  L106 65-char typo erratum filed above — bytes correct).
- ENC-REGRESSION 18/18 IDENT on M38 CLI (same binary as floor).
- Battery 14/14 cited from GAPLOG-pack9 FLUSH4 + spot 4 re-greened
  on this rig (e5/h1/r43/t5b cmp-clean, selftest=0).
- Hygiene: zero warnings enc+harness (both build logs empty),
  selftest=0 all 26 runs, 0 encodes, no forbidden reads (sibling
  ONLY: R14-PLAN + R14-FLOOR + GAPLOG-pack9 + Q15-ANSWERS/JSONs +
  lane enc + M38 CLI + own-lane vec-iosr1/vec-r14/out-r14).
- Identity score TODAY: 13/13 (100%) — pack8 floor 11/13 (84.6%)
  superseded. pack9-close bar MET.

## u34-bar (re-run gate, parent-owed schedule)

u34 re-runs THIS file's legs vs the post-u34 tree:
1. IDENT-PINS 13/13 byte-exact (any miss = RED).
2. GOLDEN-PINS 7/7 incl. corrected t5b sha
   `33deeada8eaac3f…` (drift = RED; L106 typo fix owed).
3. ENC-REGRESSION 18/18 + fresh battery 14/14 ALL-OK (any miss = RED).
Close paths: none left — hold 13/13 while generalizing (pack9 gaps
1-4: u33 L5/L9 + class-narrow + u35 L1-only/n-cap/B-TAB + u4 ties).

## Gaps (carried + 1 new)

1. e5 multi-token parse + h1 HUF payload CLOSED for the pinned
   classes (pack6f gap-4 DONE for e5-class-sequential + L1-no-take
   lit-HUF); generalization gaps move to u34 (pack9 gaps 1-4).
2. u18 p33..56 skewed-freq flip risk (pack8 gap-2) — still open.
3. Pack2 43B-body source cite still owed (r43 = defined-43B-input).
4. Q11 BODY -1B erratum restated (pack6f gap-6).
5. NEW: Q15-ANSWERS.md L106 t5b sha 65-char typo (`…8eaaac3f…`);
   correct `…8eaac3f…` per JSON `sha256` field + spelled OUT_HEX.
   Floor §Block-3 t5b MATCH claim suspect (bytes were right).
