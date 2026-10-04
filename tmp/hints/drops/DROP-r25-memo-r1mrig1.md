# DROP-r25-memo-r1mrig1 (R1m oracle-bed rig SURVEY + local pilot PROOF; recipe for check1-redundancy bed)

lane: r25-memo | base 7b4e78291. rig: oracle_probe (local build) + craft.py pattern (distmax OF-05). NO Air needed (verdicts, not timing). proactive (tL5d S41 seed support; hunter owns the bed).

## rig proof (pilot, first-hand)

- oracle_probe built local rc0 (oracle_probe.c + -ldl, /usr/lib/libcompression.dylib via dlopen).
- OF-05 crafted COMP (hand framing, no encoder; A=64 D2=100 ML=10): oracle rc0 + port rc0 + ORACLE-PORT-AGREE + ORACLE-EXPECTED-AGREE (174B). crafted-COMP verdict loop works locally end to end.
- pieces: tmp/distmax/craft.py (token/lenbytes/bitstream-lane pattern) + port/tests/battery/oracle_probe.c + port_cli dec + DECODE_SIZE=raw+1024 harness (battery.py convention).

## input-shape recipe (run >> lit_bound, take <= lit_n - lit_used)

- fields: lit_bound = tok_n + round32(lit_n) - 1 (dec.c 2489); take = min(run, ds-wblk) (2611-2614); check2 take <= lit_n-lit_used (2615); lit escape via lit_f==3 + lenbytes (lit_run).
- construction: COMP block with (a) matches-heavy prefix driving wblk -> ds-epsilon (lit_used ~= 0: output from matches, not literals), then (b) ONE token with escape-coded run >> tok_n+round32(lit_n). gives: check1 FIRES (lit_used+run > lit_bound) while take = ds-wblk = epsilon <= lit_n-lit_used (check2 passes).
- knobs to sweep: epsilon (ds-wblk: 1, 2, 4, 8), run magnitude (lit_bound+1, 2x, 10x, lenbytes-max), lit_n scale (small/large), level (L5 flagship + L9/L1 controls), first/non-first block.
- controls (mandatory): (i) same inputs with SMALL run (check1 quiet) -> all three arms must AGREE (proves framing valid); (ii) port check1-ON must FAIL every test input (proves check1 fires as designed).

## verdict rule

- per input: Apple FAIL => check1 LOAD-BEARING (keep, close R1m). Apple clamp-through-decoded (bytes == port-OFF) => REDUNDANT (drop 1 check/token on 17% lit-leg, prize ~0.2-0.3% cell). mixed table => report split (which knob flips Apple).
- N target: >=12 test + >=4 controls (verdict per input, no pooling).

## who-runs-what

- hunter (tL5d) owns input crafting + port-OFF build + verdict table (R1m is banked-B1P2-attached hunter work per ANSWER-r24-tL5d-3). memo provides this rig + reviews the table on request (PRELIM<=15min). NO Air, NO PMU, NO bytes risk (bed-only).

## consumes

- QUESTION-r24-tL5d-3 (spec) + ANSWER-r24-tL5d-3 (carry) + dec.c lit-leg (P4 2589-2633, bounds 2489/2608-2617) + tmp/distmax/craft.py + oracle_probe.c + battery.py dec convention.
