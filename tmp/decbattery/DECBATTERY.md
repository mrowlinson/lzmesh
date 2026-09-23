# DEC-BATTERY — decoder-only cross-test verdict (STAGE-6 early run)

Verdict: **DEC-BATTERY FAIL** — 30,444 DEC_ZERO_ASYM findings (threshold 0),
all one direction (oracle-ok / port-refused) on tag-01 Apple outputs.
Zero findings in every silent-corruption bucket (DEC_DIFF, CROSS_FAIL,
ORACLE_BAD, CRASH, TIMEOUT). Expected at this stage: port COMP path is
fail-closed pending; RAW/framing/END paths byte-identical on 29,320 cells.

## Setup (all builds clean)

- Oracle: Apple libcompression via dlopen, `ORACLE_LIB` default
  (`/usr/lib/libcompression.dylib`), single build: macOS 27.0 build 26A428.
  Probe built from frozen scaffold `oracle_probe.c`, exit 0, zero warnings.
- DUT: `tmp/impldec/lzmesh_dec.c` + `portrepo/include/lzmesh.h`, built
  `cc -O2 -std=c11 -Wall -Wextra`: exit 0, **zero warnings** (build.log).
  Decoder NOT edited. `port_cli` dec-shim (this dir): `enc` → exit 10
  (no encoder yet), `dec` → `lzmesh_decode`, same exit-10-on-zero rule
  as oracle_probe. Build exit 0, zero warnings.
- Framework: scaffold `battery.py --selftest` green (1232 loopback cells
  PASS + sabotage FAIL as expected) — selftest.log.
- Corpus: batterycorpus selftest green — 14,938 enc inputs (179,711,224 B)
  + 45 adv vectors, all shas identical on regenerate — corpus_verify.log.
- Decode-only driver: `decbattery.py` reuses frozen scaffold `Side` +
  taxonomy, no framework edit. Oracle encodes each corpus input at
  E00/E01/E05/E09; both sides decode Apple bytes; outputs compared to
  each other and to the original input.

## Coverage

- Enc tier: 59,752 / 59,752 cells (14,938 inputs × 4 selectors), zero
  skipped, zero `oracle_enc_refused`. Run in 8 chunks (ch0–ch7),
  merged to results/ (~1,306 s cell time total).
- Adv tier: 180 / 180 cells (45 forged vectors × 4 selectors), zero skipped.
- Determinism spot: 20 cells × double-run (oracle enc, oracle dec, port
  dec) — 0 mismatches.

## Enc-tier results (results/summary.json + findings.jsonl)

| Bucket | Count | Threshold | Status |
|---|---|---|---|
| DEC_ZERO_ASYM | 30,432 | 0 | FAIL |
| DEC_DIFF | 0 | 0 | green |
| CROSS_FAIL | 0 | 0 | green |
| ORACLE_BAD | 0 | 0 | green (oracle sanity holds) |
| CRASH | 0 | 0 | green |
| TIMEOUT | 0 | 0 | green |

- Agree cells: 29,320 (28,704 Apple-RAW outputs + 616 lone-END), all
  byte-identical, all round-trip to input.
- Divergence direction: 30,432/30,432 oracle-ok / port-refused. Zero
  reverse (port never accepts what Apple refuses, never emits wrong bytes).
- Apple-tag split: asym 30,432/30,432 on tag-01 outputs; agree 100% on
  tag-00/ff outputs. No overlap: first-byte value perfectly predicts bucket.
- Min divergence input size: 22 bytes at every selector (42 cells each);
  sizes 0–21 diverge nowhere (all agree).
- By selector: e00 6,827 / e01 7,889 / e05 7,850 / e09 7,866 (e00 emits
  RAW more often; port agrees on all of them).
- By family: zeros 7,167 / runs 7,153 / mixed 5,218 / edge 4,911 /
  text 3,081 / random 2,902.

## Adv-tier results (adv/summary.json + findings.jsonl)

180 cells, 12 DEC_ZERO_ASYM (3 vectors × 4 selectors), 168 agree
(all both-refused). Zero other buckets.

- `dec-s313-control` (27 B, expect bounded): oracle decodes to 16 MiB
  A-run (sha16 e6c907c2d418fa03, verified equal to `b"A"*2**24`),
  port refuses. CONTROL divergence, same bucket.
- `dec-s313-flip09` (expect refused-or-corrupt): oracle ACCEPTS, 16 MiB,
  sha16 c936c3195c79bda2 (differs from control → corrupt-accept),
  port refuses.
- `dec-s313-flip16` (expect refused-or-corrupt): oracle ACCEPTS, 16 MiB,
  sha16 e6c907c2d418fa03 (identical to control → silent bit-ignore),
  port refuses.
- All 35 expect=refused vectors (raw/comp forgeries, truncations,
  garbage, maxlen): both refuse at all selectors, incl.
  `dec-comp-rsvdhi` (both treat reserved high flags as reject).
- `dec-lone-end` + `dec-end-trailing` (expect bounded): both refuse —
  harness mapping (0-byte decode → exit 10 on BOTH sides), agreement,
  not divergence.

## Smallest repros (repros/REPROS.json + .bin files)

R1 — enc DEC_ZERO_ASYM, seed 0, `s00-n000022-mixed`, size 22, sel 0xe05:
input 22 zero bytes (sha256 6a4875dd…79441) → Apple 23 B tag-01 block
(sha256 853762f3…be81b, hex `01 16 00 00 00 0c 00 0c 00 00 07 0c 49 00
01 00 01 00 01 00 00 00 ff`) → oracle dec exit 0, 22 B, equals input;
port dec exit 10. Replay:
`./oracle_probe enc e05 < R1-input.bin > a.bin`,
`DECODE_SIZE=1046 ./oracle_probe dec e05 < a.bin` (22 zero bytes),
`DECODE_SIZE=1046 ./port_cli dec e05 < a.bin; echo $?` → 10.

R2 — adv DEC_ZERO_ASYM control, `dec-s313-control`, 27 B, sel 0xe05:
blob sha256 4a6f5525…46b4b → oracle dec exit 0, 16,777,216 B A-run;
port dec exit 10. Replay with DECODE_SIZE=16778240 (see REPROS.json).

R3 — adv agree-refused sample, `dec-raw-size0` (6 B `00 00 00 00 00 ff`),
sel 0xe05: oracle exit 10, port exit 10.

## Classification

Single divergence class: port refuses every Apple tag-01 (COMP) output
across all 77 seeds × 4 selectors and all 3 oracle-accepted forged
vectors, while accepting and byte-matching every Apple tag-00/ff output.
No partial decodes, no wrong bytes, no crashes, no hangs anywhere:
decoder fails closed on the unbuilt path only. RAW decode, block
framing walk, END handling, and all 42 forged-refusal vectors agree
exactly with Apple.

## Unresolved / not covered

1. Encode direction untested — no port encoder exists yet (ENC_* N/A).
2. Single Apple build (26A428); no second build named → Gate-2 cap
   stands even after COMP lands.
3. DECODE_SIZE edge behavior (short/oversize buffers) untested; battery
   used input-len+1024 (enc) / 16 MiB (adv) uniformly on both sides.
4. Full-tier decode determinism not run (20-cell spot only, green).
5. Empty-output mapping: both sides report 0-byte decodes as exit 10;
   lone-END acceptance is agreement-by-mapping, not byte comparison.
6. `results/vectors/` holds 30,432 failing inputs (739 MB); identical
   bytes regenerate from the manifest on demand.

## Artifacts (this dir)

build.log, selftest.log, corpus_verify.log, port_cli.c, decbattery.py,
repro.py, oracle_probe, port_cli, lzmesh_dec.o, ch0–ch7/summary.json +
findings.jsonl, results/summary.json + findings.jsonl + vectors/,
adv/summary.json + findings.jsonl, repros/REPROS.json + R1/R2 .bin files.
