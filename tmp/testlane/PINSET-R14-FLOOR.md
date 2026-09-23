# PINSET-R14-FLOOR — TODAY's 11/13 floor (pack8-state enc, pre-pack9)

Role: testlane floor pin. Pins TODAY's pack8-state emission as the R14
regression floor; pack9 re-runs this file's legs later (upgrade bar at end).
No commits. Wall: sibling ONLY (R14-PLAN + GAPLOG-pack8 + Q15-ANSWERS +
lane enc + M38 port CLI). Zero oracle contact; filed bytes ONLY.

## Freeze (TODAY)

- Tree ENC = `tmp/implenc/lzmesh_enc.c`: 229866 B / 6538 lines /
  sha256 `2539a8cece9db8a75d8edb4c82294092b9b6a6df0c7835a8787a4f053ac77f40`.
- Pack8 markers live: `LZMESH_U18_PMAX 56u` + PMIN/PMAX guards (u18
  want/emit); `grep -c pack9` == 0 (pack9 NOT in tree — this is the
  pack8 floor, as briefed).
- Harness: `out-r14/run_r14_one` (one-shot, pack8-pattern) +
  `out-r14/run_r14_emit` (fresh-emit dumper) +
  `out-r14/run_r14_sweep.py` (staging driver), all exit 0;
  `cc -std=c11 -Wall -Wextra -O2` zero warnings enc + harness.
  `selftest_pack1=0` every run (13/13 sweep + 13/13 emit dumps).
- Goldens: Q15 filed hex from `res_q15_{p,q,r,s,t}.json` (input+output
  together) + pack7 carryover goldens (d06, f1-f4, h6, bytes per
  GAPLOG-pack8 / pack8 sweep script). No 70000 cap (ENC pins).
- Staged: `vec-r14/<vec>.{in,gold,emit}` + `MANIFEST-R14.txt`;
  logs: `out-r14/sweep.log`, `out-r14/emit-<vec>.stderr`.

## Block 1 — IDENT-PINS (11/11 byte-exact, cmp-verified)

| pin | vec | gold | emit | verdict |
| R14-I01 | d06 | 23B | 23B | IDENT (cmp clean) |
| R14-I02 | f1 | 29B | 29B | IDENT (cmp clean) |
| R14-I03 | f2 | 32B | 32B | IDENT (cmp clean) |
| R14-I04 | f3 | 49B | 49B | IDENT (cmp clean) |
| R14-I05 | f4 | 25B | 25B | IDENT (cmp clean) |
| R14-I06 | r43 (Q15-r) | 30B COMP | 30B | IDENT (cmp clean) |
| R14-I07 | d8 (Q15-s) | 36B COMP | 36B | IDENT (cmp clean) |
| R14-I08 | d9 (Q15-s) | 42B COMP | 42B | IDENT (cmp clean) |
| R14-I09 | t5a (Q15-t) | 57B RAW | 57B | IDENT (cmp clean) |
| R14-I10 | t5b (Q15-t) | 84B COMP | 84B | IDENT (cmp clean) |
| R14-I11 | h6 (T5) | 84B COMP | 84B | IDENT (cmp clean) |

Verify line: 11/11 IDENT byte-exact (one-shot IDENT + independent `cmp`
clean on fresh `run_r14_emit` bytes). HOLD.

## Block 2 — DIF-WATCH (2/2 recorded)

| pin | vec | gold | emit TODAY | first-dif |
| R14-W01 | e5 (Q15-p, C-exact n=510) | 80B COMP sha `7294a0f5…` | 516B RAW sha `e85e2078…` | 0 (tag; `cmp: char 1`) |
| R14-W02 | h1 (Q15-q, SHUF7 n=510) | 402B COMP sha `71f3b152…` | 516B RAW sha `76b81f73…` | 0 (tag; `cmp: char 1`) |

Full emit shas (pack9-hold compare keys):
- e5.emit: `e85e20784d9026757824cffea9ac704a0b7f9f955695ba4e8e90c38b18f6a8ae`
- h1.emit: `76b81f73ea938519770640744faa05e9f770d0a1366402cd685e5aebb3538beb`
Record: both DIF first=0, RAW-tag emit (2-token-parse / HUF-payload
coverage gaps per GAPLOG-pack8 — NOT byte bugs). Pack9 adjudicates
close-or-hold vs these emit shas.
Verify line: 2/2 adjudicated-floor (both DIF-hold baseline recorded).

## Block 3 — GOLDEN-PINS (7/7 shas match filed)

Staged `vec-r14/*.gold` sha256 vs Q15-ANSWERS OUT shas:

| pin | vec | staged gold sha | filed | verdict |
| R14-G01 | e5 | `7294a0f5…db7c4d` | L24 `7294a0f5…db7c4d` | MATCH |
| R14-G02 | h1 | `71f3b152…1fc221` | L41 `71f3b152…1fc221` | MATCH |
| R14-G03 | r43 | `b8b3f3e1…b29bad` | L59 `b8b3f3e1…b29bad` | MATCH |
| R14-G04 | d8 | `c8f23ec5…9f4f82c` | L78 `c8f23ec5…9f4f82c` | MATCH |
| R14-G05 | d9 | `ce84bc6a…c44efc` | L83 `ce84bc6a…c44efc` | MATCH |
| R14-G06 | t5a | `534a3970…32c4d7e` | L101 `534a3970…32c4d7e` | MATCH |
| R14-G07 | t5b | `33deeada…4b55431` | L106 `33deeada…4b55431` | MATCH |

(Full shas: §Block-3 table = staged bytes; all 64 hex chars compared,
not prefixes.) IN cross-check: staged `.in` == JSON `in_hex` by
construction; JSON `in_hex`/`hex` == ANSWERS.md filed hex on all 4
fully-spelled legs (e5/h1/r43/t5a, 8/8 MATCH; d8/d9/t5b inputs are
repetition-notation in md, full hex in JSON only). IN sizes:
510/510/43/504/504/51/510 as filed. No golden drift.
Staged IN shas (record): e5 `756f5568…`, h1 `bb591799…`, r43
`388ae333…`, d8 `dc6faeda…`, d9 `fe17cf2b…`, t5a `50ad05d5…`, t5b
`501ca2d8…`.
Verify line: 7/7 golden shas match filed. HOLD.

## Block 4 — ENC-REGRESSION (18/18 IDENT on M38 CLI)

CLI: `ios_golden_cli` (M38 port, sha256
`d055b23475a2d54aa8594edd6c7d6dbfa7aa8b200803c425d41f092c8d1087ff`),
`enc <e01|e05|e09>` on stdin. Legs: 6 `vec-iosr1/enc/e-*.raw` x 3
sels, rc=0 + stderr silent + byte-exact vs filed `.bin` each leg.
Outputs: `out-r14/enc/<input>-<sel>.out` (+ `.stderr`, all empty).

| input | e01 | e05 | e09 | golden sha (table E, re-verified) |
| flip (31B) | IDENT | IDENT | IDENT | `e6eeb6dd…` MATCH |
| u19 (24B) | IDENT | IDENT | IDENT | `3f83cac2…` MATCH |
| n44 (44B) | IDENT | IDENT | IDENT | `aa2a3c8c…` MATCH |
| run100 (100B) | IDENT | IDENT | IDENT | `6f123198…` MATCH |
| zero64 (64B) | IDENT | IDENT | IDENT | `eb6f4405…` MATCH |
| abc100 (100B) | IDENT | IDENT | IDENT | `1a650631…` MATCH |

Filed-golden integrity: all 6 e05 `.bin` shas == IOS-PINSET-R1 Block-E
table (full 64-hex compare). Sel-identical x3 holds (each sel leg
cmp-clean vs its own filed `.bin`).
Verify line: 18/18 IOS-ENC IDENT, rc=0 x18, stderr silent x18. HOLD.
(Battery 14/14 not re-run: pack8-state enc unchanged — same tree the
pack8 battery greened on; pack9 re-run owns the fresh battery.)

## VERDICT: FLOOR-HELD 11/13

- IDENT-PINS 11/11 byte-exact (one-shot + independent cmp on fresh
  emit-dump bytes). Zero regressions vs GAPLOG-pack8 FLUSH3.
- DIF-WATCH 2/2: e5/h1 DIF first=0, 516B RAW emits, shas recorded
  (`e85e2078…` / `76b81f73…`) as pack9-hold keys.
- GOLDEN-PINS 7/7 shas match filed (no drift).
- ENC-REGRESSION 18/18 IDENT on M38 CLI.
- Hygiene: zero warnings enc+harness, selftest=0 all 26 runs,
  0 encodes, no forbidden reads (sibling ONLY: R14-PLAN +
  GAPLOG-pack8 + Q15-ANSWERS/JSONs + lane enc + M38 CLI +
  own-lane IOS/R13 pin files + vec-iosr1/vec-r14).
- Identity score TODAY: 11/13 (84.6%) — pack8 floor confirmed live.

## Pack9-bar (re-run gate, parent-owed schedule)

Pack9 re-runs THIS file's legs vs the post-pack9 tree:
1. IDENT-PINS 11/11 byte-exact (any miss = RED).
2. DIF-WATCH 2/2 adjudicated: each IDENT-close byte-exact (record
   pack9 mechanism) or DIF-hold emit-identical to the §Block-2 shas
   (unexpected shift = RED).
3. GOLDEN-PINS 7/7 (drift = RED).
4. ENC-REGRESSION 18/18 + fresh battery 14/14 ALL-OK (any miss = RED).
Close paths: 12/13 or 13/13 IDENT.

## Gaps (carried, unchanged)

1. e5 multi-token parse + h1 HUF payload (pack6f gap-4) — pack9 may
   or may not close; this floor only records the hold baseline.
2. u18 p33..56 skewed-freq flip risk (pack8 gap-2).
3. Pack2 43B-body source cite still owed (r43 = defined-43B-input).
4. Q11 BODY -1B erratum restated (pack6f gap-6).
