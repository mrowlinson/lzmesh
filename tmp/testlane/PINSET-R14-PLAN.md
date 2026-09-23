# PINSET-R14-PLAN — post-pack9 ENC identity + DIF-watch pin run (PLAN ONLY)

Role: testlane plan. Gate: runs AFTER pack9 lands. Pins pack8's 11/13
IDENT set as R14 regression floor, watches e5/h1 DIF pair for
pack9-close vs hold, re-pins Q15 goldens + IOS 18 ENC goldens.
No runs claimed here. No commits.
Format precedent: PINSET-R13 (freeze + blocks + verify lines).
Wall: sibling ONLY. Sources: PINSET-R13 head (format), GAPLOG-pack8
(11/13 + e5/h1 DIF + battery 14/14), Q15-ANSWERS (7 goldens),
IOS-PINSET-R1 head (18 ENC goldens, sel e05 canonical).

## Freeze (gate day, verify before any pin)

- Tree ENC = `tmp/implenc/lzmesh_enc.c` post-pack9 (record bytes/lines/
  sha256; pack9 diff summary vs pack8 u18 PMAX56 baseline).
- Harness: throwaway one-shot + sweep driver (pack8 pattern:
  `run_pack8_one.c` / `run_pack8_sweep.py` analogues, exit 0),
  `cc -std=c11 -Wall -Wextra -O2` zero warnings enc + harness.
  `selftest_pack1=0` every run.
- Goldens: Q15 filed hex from `res_q15_{p,q,r,s,t}.json` (input+output
  together) + pack7 carryover goldens (d06, f1-f4, h6) + IOS-PINSET-R1
  ENC block (18 goldens, sel e05). Zero oracle contact; filed bytes ONLY.
- Cap/sel: ENC pins have no 70000 cap (decode-only convention);
  record sel where applicable (e05 canonical for IOS ENC legs).

## Block 1 — IDENT-PINS (11 pins, must all hold)

Byte-exact emit vs filed golden. Pack8 sizes (gold == emit):

| pin | vec | gold | shape note (pack8) |
| R14-I01 | d06 | 23B | carryover IDENT |
| R14-I02 | f1 | 29B | carryover IDENT |
| R14-I03 | f2 | 32B | carryover IDENT |
| R14-I04 | f3 | 49B | carryover IDENT |
| R14-I05 | f4 | 25B | carryover IDENT |
| R14-I06 | r43 (Q15-r) | 30B COMP | p=7 SHAPE-P, bo==fo=19 |
| R14-I07 | d8 (Q15-s) | 36B COMP | p=8 SHAPE-P, bo==fo=25 |
| R14-I08 | d9 (Q15-s) | 42B COMP | p=9 SHAPE-P-SUF, bo=26 fo=31 |
| R14-I09 | t5a (Q15-t) | 57B RAW | stores n+6 |
| R14-I10 | t5b (Q15-t) | 84B COMP | T5-shape, p=51 |
| R14-I11 | h6 (T5) | 84B COMP | T5-shape, tail == t5b tail |

File per pin in `vec-r14/`: `<vec>.in` + `<vec>.gold` (filed bytes) +
`<vec>.emit` (fresh); full sha256 in `MANIFEST-R14.txt`.
Verify line: 11/11 IDENT byte-exact, first-dif n/a, else FAIL.

## Block 2 — DIF-WATCH (2 pins, close-or-hold)

Pack8 verdict: both DIF first=0 (tag; 516B RAW emit vs COMP gold),
coverage gaps (pack6f gap-4: multi-token parse + HUF payload), not byte
bugs. Pack9 either closes one/both or holds.

| pin | vec | gold | pack8 emit | watch rule |
| R14-W01 | e5 (Q15-p, C-exact n=510) | 80B COMP sha `7294a0f5…` | 516B RAW | IDENT iff 2-token parse lands (tc=2 litc=44 lc=8 dc=2 m=0100); else DIF first=0 + emit sha == pack8 emit sha |
| R14-W02 | h1 (Q15-q, SHUF7 n=510) | 402B COMP sha `71f3b152…` | 516B RAW | IDENT iff HUF-payload path lands (m1=2 litc=510); else DIF first=0 + emit sha == pack8 emit sha |

Record: verdict (IDENT/DIF), emit bytes+sha, first-dif offset, and for
IDENT-close the pack9 mechanism (parse/scheduler vs payload/suffix).
Unexpected byte-shift on a held DIF = FAIL (not a silent hold).
Verify line: 2/2 adjudicated (each IDENT-close byte-exact or DIF-hold
emit-identical to pack8).

## Block 3 — GOLDEN-PINS (7 Q15 goldens, filed-byte integrity)

Proves R14 compared against the same Q15 bytes (no golden drift):

| pin | vec | IN sha / OUT sha (Q15-ANSWERS) |
| R14-G01 | e5 | out `7294a0f509c2156d…` (IN 510B C-exact filed) |
| R14-G02 | h1 | out `71f3b152e01f5b8c…` (IN 510B SHUF7 filed) |
| R14-G03 | r43 | out `b8b3f3e11de0ea99…` (IN 43B filed) |
| R14-G04 | d8 | out `c8f23ec5b45a29674…` (IN 504B 8x63 filed) |
| R14-G05 | d9 | out `ce84bc6ac7587695b…` (IN 504B 9x56 filed) |
| R14-G06 | t5a | out `534a39706ee985ba…` (IN 51B BLOCK51 filed) |
| R14-G07 | t5b | out `33deeada8eaaac3f…` (IN 510B 51x10 filed) |

Check: sha256 of `vec-r14/*.in` + `*.gold` == Q15-ANSWERS / JSON hex.
Verify line: 7/7 golden shas match filed.

## Block 4 — ENC-REGRESSION (IOS 18 + battery 14/14)

- IOS-ENC legs (18 pins, R14-E01..E18): redrive IOS-PINSET-R1 ENC block
  goldens (sel e05 canonical) vs post-pack9 emit. Files/names/shas taken
  from the ENC block on gate day (beyond R1 head). Verdict per pin:
  IDENT byte-exact. Standing survives pack9 iff 18/18 IDENT.
- Battery: rebuild pack7 battery runner vs new object
  (`run_pack8_battery` analogue). Bar: ALL-OK 14/14
  (selftest + 5 counts + S3.3 + empty-region + dist 7/7 + h6 x5),
  zero new warnings (2 pre-existing throwaway-only warnings allowed,
  unchanged).
Verify line: 18/18 IOS-ENC IDENT + battery 14/14 ALL-OK.

## GREEN bar (R14 gates pack9)

1. IDENT-PINS 11/11 byte-exact (zero regressions; any miss = RED).
2. DIF-WATCH 2/2 adjudicated: each IDENT-close exact or DIF-hold
   emit-identical to pack8 (unexpected shift = RED).
3. GOLDEN-PINS 7/7 shas match filed (drift = RED).
4. ENC-REGRESSION 18/18 IDENT + battery 14/14 ALL-OK (any miss = RED).
5. Hygiene: zero warnings enc+harness, selftest=0 all runs, 0 encodes,
   no forbidden reads (no LZMESH/, evidence, other lanes/rounds).

Identity score (report, not gate): IDENT/(13) incl. W01/W02 outcome —
pack8 floor 11/13 (84.6%); pack9-close paths: 12/13 or 13/13.

## Recipe (gate-day runbook)

1. Freeze: record enc bytes/lines/sha, pack9 diff stat, compiler flags,
   rig names; build, confirm zero warnings.
2. Stage `vec-r14/`: copy filed IN/GOLD hex (Q15 JSON + carryovers +
   IOS ENC block); sha-check vs Block-3 table + MANIFEST-R14.
3. Sweep: one-shot per vec, exit 0; save `.emit` bytes; log
   `out-r14/sweep.log`; diff emit vs gold (first-dif offset on DIF).
4. Watch: compare W01/W02 emits vs pack8 emit shas; adjudicate
   close-or-hold per Block-2 rules.
5. Battery: rebuild + run, save `out-r14/battery.log`; confirm 14/14.
6. Score: scorer script exit 0; full log `out-r14/score_full.txt`;
   per-block verify lines; sha manifest; GREEN/RED per bar above.
7. File: PINSET-R14.md (this plan's blocks filled with TODAY verdicts).
   No commits. Single-runner session, bounded writes under `vec-r14/` +
   `out-r14/` only.

## Gaps (carried, parent-owed)

1. e5 multi-token parse + h1 HUF payload (pack6f gap-4) — pack9 may or
   may not close; R14 only adjudicates.
2. u18 p33..56 skewed-freq flip risk (pack8 gap-2) — needs skewed-T5
   probe if parent wants it closed (cheap Q-item).
3. Pack2 43B-body source cite still owed (r43 is defined-43B-input,
   not the original body vector).
4. Q11 BODY -1B erratum restated (pack6f gap-6).
