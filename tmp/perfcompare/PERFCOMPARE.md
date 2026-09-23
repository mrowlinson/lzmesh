# PERF-COMPARE — Apple oracle vs port (pre-encoder-fix baseline)

- date: 2026-09-17T04:14:59-04:00 (compare run; rebuild 04:14)
- rig: Darwin 27.0.0 arm64, Apple M1 Max (10 cores), macOS 27 build 26A428, python 3.14.6
- mode=compare matrix=all warmup=5 reps=15 cells=1064 elapsed=4.8s
- port lib: tmp/perfcompare/liblzmesh.dylib (linked from rebuilt lane .o files, black-box)
- port scratch: enc 323468 / 1372044 / 1388428 / 8728460 (L0/L1/L5/L9); dec 65536
- oracle scratch: identical values (port mirrors Apple scratch sizes exactly)
- verdict: **PASS** (1 WARN, 0 FAIL)
- status: CURRENT-build baseline. Encoder fix landing later triggers a rerun;
  encode ratios + byte parity below are pre-fix numbers, recorded not endorsed.

## (a) Rebuild

`make clean && make` in tmp/portrepo: exit 0, **zero warnings**
(-O2 -std=c11 -Wall -Wextra). Full log: build.log.
Shared lib for harness linked from rebuilt objects (no source read):
`cc -dynamiclib -o perfcompare/liblzmesh.dylib src/lzmesh_dec.o src/lzmesh_enc.o`;
all 5 public symbols exported (nm-verified, black-box).

## (b) Coverage

Full matrix, no subsetting: 1064 cells = M1 776 (194 seed-0 inputs x 4 levels)
+ M2 288 (4 sizes x 6 fams x 3 seeds x 4 levels). Tiny-matrix smoke first
(tiny_compare.json, 12 cells, PASS) then full run (port_compare.json).
Apple OK 1064/1064, port OK 1064/1064, nondet flags 0/0.
Harness end-to-end validated: compare mode + port DUT + cross-decode all ran.

## MUST verdicts (Appendix B only)

| id | kind | verdict | detail |
|---|---|---|---|
| A6-ORACLE-VALIDITY | GATE | PASS | 0 bad cells |
| A1-ENC-NOINV | MUST-NOT | PASS | 266 E09/E05 pairs; 12 inversions (max +26 B), 204 equal — INFO only, never fails |
| A2-DEC-LEVELBLIND | MUST | PASS | 6 identical-stream sets, 0 failed, worst skew 0.0729 (group m2-s00-262144-runs L1/5/9); 195 below floor |
| A5-RATIO | WARN | WARN | 4/2128 below 0.5x; worst 0.3803 (see slowest cells) |
| A7-PORT-PARITY | INFO | INFO | 678/1064 byte-mismatched, 0 port-bad, Apple-decodes-port 1064/1064 |
| A3/A4 | INFO | INFO | E00-slowest hold 22.7% (10/44; baseline run 18.2% — run jitter, INFO); E09/E05 trat small 1.000 / mid 1.243 / large 1.492 |
| PM-D1..D13 | STATIC | STATIC | code inspection at landing, not buffer timing |

Apple-side T1–T7 in PORT_COMPARE.md match APPLE_BASELINE.md within run jitter
(e.g. text E00 dec @262K 2011 vs 2092; E09/E05 large trat 1.492 vs 1.509).

## Headline ratios (port/Apple MB/s; >1 = port faster)

Overall medians over 1056 sized cells: **enc 3.68x, dec 1.28x** (p10 enc 1.64x,
dec 1.03x). BUT these numbers are dominated by the pre-fix encoder emitting
near-raw streams (see B1/B2): port encode runs at ~35–43 GB/s (memcpy speed)
and port decode able to memcopy its own raw-ish streams. Decode ratios are
additionally confounded: each side decodes its OWN blob, so 678/1064 cells
compare decode of different streams. Post-fix rerun required for real ratios.

Worst ratios by level (all tiny inputs, ~1–3 us absolute — fixed-overhead noise):

| op | L0 | L1 | L5 | L9 |
|---|---|---|---|---|
| enc min | 0.86 (m2-1K-runs) | 1.10 | 1.26 | 0.67 (m1-9B-mixed) |
| dec min | 0.48 (m2-1K-runs) | 0.46 (m1-15B-runs) | 0.52 | 0.38 (m1-9B-mixed) |

Sub-0.5x cells (all 4: A5 WARN set):

| cell | op | ratio | size/fam | apple ns | port ns |
|---|---|---|---|---|---|
| m1-s00-n000009-mixed-v1-L9 | dec | 0.380 | 9 B mixed | 1125 | 2958 |
| m1-s00-n000015-runs-L1 | dec | 0.464 | 15 B runs | 1334 | 2875 |
| m1-s00-n000512-edge-L9 | dec | 0.472 | 512 B edge | 1416 | 3000 |
| m2-s00-n001024-runs-L0 | dec | 0.479 | 1024 B runs | 1417 | 2959 |

## Slowest cells (absolute port med ns; port still faster than Apple each row)

Encode:

| cell | size/fam/L | port ns | apple ns | ratio |
|---|---|---|---|---|
| m2-s00-n262144-runs-L5 | 262K runs L5 | 18875 | 33250 | 1.76 |
| m2-s00-n262144-random-L5 | 262K random L5 | 17125 | 1557375 | 90.94 |
| m2-s76-n262144-edge-L0 | 262K edge L0 | 14625 | 393208 | 26.89 |
| m2-s76-n262144-mixed-L5 | 262K mixed L5 | 14250 | 706375 | 49.57 |

Decode:

| cell | size/fam/L | port ns | apple ns | ratio |
|---|---|---|---|---|
| m2-s38-n262144-edge-L0 | 262K edge L0 | 17958 | 113209 | 6.30 |
| m2-s38-n262144-zeros-L5 | 262K zeros L5 | 15833 | 70958 | 4.48 |
| m2-s00-n262144-edge-L0 | 262K edge L0 | 10917 | 90625 | 8.30 |
| m2-s38-n262144-runs-L0 | 262K runs L0 | 10166 | 44459 | 4.37 |

No large-cell slow path in port: slowest port absolute times are 14–19 us
at 262K (both ops), all beating Apple at the same cell.

## Byte parity (pre-fix; B1/B2 — port/Apple output bytes, >1 = port larger)

Mismatch 678/1064, all at size >= 22 (0 mismatches below 22 B), spread across
levels (L0 158 / L1 172 / L5 174 / L9 174). Cross-decode Apple(port-blob) OK
1064/1064 — port streams are valid, just weakly compressed. Worst: runs
@262K E01+ at 7710x Apple bytes (no run compression pre-fix); zeros 7–20x;
text 1.6–3.9x; edge ~1–2.2x. Full tables: TABLES.md (P1–P4 port MB/s,
R1–R4 ratios, B1–B2 byte ratios).

## Unresolved / follow-ups

1. ENCODER FIX PENDING — rerun full compare after landing; encode ratios,
   byte parity, and decode ratios all invalid until then (this run = pre-fix
   baseline + harness validation only).
2. Decode-ratio confounding — harness times each side on its own blob; with
   mismatched streams the dec ratio is not same-work. Follow-up: add
   same-blob decode timing (both sides decode Apple blob + both decode port
   blob) or defer until byte parity holds.
3. 4 sub-0.5x tiny dec cells (9–1024 B, <3 us) — re-check post-fix; likely
   fixed per-call overhead vs Apple, not a scaling problem.
4. A3 hold-rate jitter 18.2% -> 22.7% between runs (INFO only, no action).
5. PM-D1..D13 STATIC — need code-inspection signoff at port landing (not
   this lane's call).

## Artifacts (all under tmp/perfcompare/)

PERFCOMPARE.md (this file), TABLES.md (P1–P4/R1–R4/B1–B2),
PORT_COMPARE.md + port_compare.json (full run), TINY_COMPARE.md +
tiny_compare.json (smoke), analysis.txt, build.log, liblzmesh.dylib,
analyze.py, gen_tables.py.
