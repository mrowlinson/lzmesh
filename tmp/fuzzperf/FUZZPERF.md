# FUZZPERF — fuzz + perf verification (Stage-6 VERIFY)

Date: 2026-09-17. Rig: M1 Max, macOS 27 build 26A428.
Oracle: /usr/lib/libcompression.dylib via vendored probes (frozen `bin/oracle_probe`).
Port: `tmp/portrepo` rebuilt `make clean && make` EXIT 0; DUTs frozen to `bin/`
after a sibling lane's `make clean` mid-campaign tainted run 1 with 74 spawn-fail
rows (rebuilt + reran clean; lib re-verified STABLE 37/37 edge cases across rebuild).
Frozen: port_cli md5 44fc561734f74833e4522e6a8b82d7ea,
liblzmesh.a md5 ece624a171f91d7ad6db4b59df06f222.

Method: prior harnesses reused as-is (`tmp/fuzzharness` selftest GREEN;
`tmp/perfbench` read for baseline cross-check only — its batterycorpus import
is outside this lane, so perf uses an independent C bench + own corpus).

## 1. Differential fuzz — encode (frozen DUTs, `enc2/`)

`encode_fuzz.py --seeds 8 --selectors e00,e01,e05,e09`, default 90-size sweep.
2880 cells: ENC_DIFF 1221, DEC_ZERO_ASYM (cross-dec) 1221,
CRASH 0, TIMEOUT 0, NONDET 0, ORACLE_BAD 0. Verdict FAIL (expected: no parity).

- No hangs, no crashes, deterministic on both sides across 2880 cells.
- Byte parity holds only where both sides emit raw (n=0 `ff`, incompressible
  inputs); everywhere else port output = raw/store (+6B on 262144 text at ALL
  levels: 262150B vs Apple 124548/48845-48904/44881-45020/44870-45021).
- Cross: Apple reads all port raw output; port refuses all Apple
  entropy-coded output (the 1221 cross asys).

## 2. Differential fuzz — decode, Apple pool (`decA/`)

420 valid Apple streams x 40 layered mutants = 16800 mutants (+420 valid).
DEC_VALID asym 216 + DEC_MUT asym 583, ALL oracle-ok/port-refused.
DEC_DIFF 0, CRASH 0 (1 spawn-fail artifact from the same mid-run clean),
TIMEOUT 0, NONDET 0. Verdict FAIL (decoder has no entropy path yet).

- When the port decodes (raw-only inputs), bytes always agree with Apple.
- No crash/timeout/NONDET over 17220 decode pairs.

## 3. Differential fuzz — decode, port pool (`decP/`, roles swapped)

420 port streams x 40 mutants = 16800. Exactly 1 finding, DEC_MUT asym:
`s00-n512-run` mutant `append_garbage+bit1` — Apple exit 0 + 512B, port exit 10.
Reproduced manually. Apple tolerates trailing garbage after END; port rejects.
Note: spec S1.8 demands "zero trailing" in the sizer walk, so port strictness
may be spec-correct and Apple lenient — triage item, not a verdict.
Otherwise 16799/16800 mutants agree (mostly both-refuse), 0 crash/timeout.

## 4. API edge differential (`api_edge.tsv`, 37 cases, fork-isolated)

agree=24/37. AGREE: n0/ff, NULL-src-0, NULL-dst-0, NULL-dst-capN(enc),
cap0, tiny-enc, bad/neg level, empty/garbage/trunc/1B/FF decode, sizer
(valid=4096 on Apple bytes, garbage/empty=0), scratch table exact,
null-vs-sized scratch (both SELFOK), inplace-dec (0=0, vacuous — port
can't read Apple bytes at all).

DIFFs:
- (a) enc level-blind + raw-only: 4102B identical sha at L0/L1/L5/L9 on
  4K text vs Apple 2012/921/857/855. MAJOR (no parse-effort levels).
- (b) port decodes 0 bytes of any Apple entropy stream (incl. tiny-prefix).
  MAJOR (decoder raw-path only). Own blobs roundtrip on BOTH sides.
- (c) NULL+len/cap>0: Apple SIGSEGV x3 (enc-nullsrc-N, dec-nullsrc-N,
  dec-nulldst-N); port returns 0. Safe-side DIFF, but spec S1.7 says
  "MUST reproduce ... SIGSEGV iff cap suffices" — triage: crash-parity
  vs fail-safe. Note enc-nulldst-capN: Apple also returns 0 (cap
  insufficient), AGREE.
- (d) overlap: Apple inplace/overlap output == normal output; port
  inplace/overlap sha != normal sha (cfr 820f... vs c92a.../3c79...).
  Overlap-unsafe encoder — needs a roundtrip probe on the overlap blob.

## 5. CORRECTNESS BUG: run-path emits undecodable streams (L1/L5/L9)

Port L1/5/9 on long runs (1024 zeros, 512 x 0x41, all perf zeros cells)
emits 27B blobs that NEITHER side decodes (portdec=0, appledec=0) while
`sizer` claims 1024. L0 (raw) roundtrips. Perf: 36/288 port-roundtrip-fail
cells, all zeros @L1/5/9. Fuzzharness cross-checks miss this shape
(both-refuse agrees; ROUND check only fires on ok-but-wrong).
Vector: `vectors/corrupt-run-L5-zeros1024.bin` (27B, `01 00 04 00 ...`).
MAJOR — self-roundtrip MUST violated; corrupt output is silent (no signal).

## 6. Perf compare (`perf.tsv`, 288 cells, own corpus, medians of 15)

Bench: `perf_cmp.c`, steady-state reused scratch, per-op medians, inner
iters (200/20/5/1) under both sides equally for timer floor. Decode times
use each side's OWN bytes (port cannot read Apple's — no shared-bytes
decode race possible yet). Cells where port roundtrip fails excluded
from decode ratios (36 zeros cells).

text enc MB/s (Apple / port / time-ratio A:P; >1 = port faster):
| size   | L0            | L1             | L5             | L9             |
| 1024   | 252/68267/271 | 74/68267/873   | 98/68267/694   | 95/68267/722   |
| 16384  | 815/54613/57  | 360/54613/148  | 259/54613/211  | 216/54613/253  |
| 65536  | 934/54613/54  | 349/54613/157  | 312/54613/175  | 229/54613/239  |
| 262144 | 1040/52429/50 | 406/52429/129  | 335/52429/157  | 338/52429/155  |

text dec MB/s (own bytes):
| size   | L0           | L1            | L5            | L9            |
| 1024   | 819/68267/83 | 263/68267/260 | 334/68267/205 | 298/68267/229 |
| 16384  | 1928/65536/29| 1170/65536/56 | 1524/65536/42 | 1647/65536/40 |
| 65536  | 2244/65536/28| 1316/65536/50 | 1862/65536/34 | 1734/65536/38 |
| 262144 | 2383/43691/18| 1317/43691/33 | 1900/43691/22 | 1956/43691/22 |

@262144 enc MB/s by family (A/P): text 1040/52429, 406/52429, 335/52429,
338/52429; random 904/52429, 797/52429, 683/52429, 638/52429;
zeros 2080/65536, 10082/2945, 9709/2979, 2341/2945 (port SLOWER on
zeros-L1+ — the broken run path does work then emits garbage);
runs 785/52429, 1079/52429, 1036/52429, 824/52429;
mixed 892/52429, 559/52429, 109/52429, 81/52429;
edge 982/52429, 328/52429, 262/52429, 278/52429.

Ratios are real measurements but vacuous as comparisons until byte parity
lands: the port is a ~50GB/s memcpy that compresses nothing (except the
broken run path). Apple-side absolute numbers differ from the perfbench
lane's APPLE_BASELINE (own corpus + inner-loop method), same order of
magnitude, same family ordering. No A5-style ratio MUST is committable
pre-parity; recorded as INFO.

## 7. Byte-identity MUSTs (project MUSTs)

- port-enc == apple-enc: FAIL (parity only on raw-emitting inputs, 48/288
  perf cells, all `random` fam; 1221/2880 ENC_DIFF in encode fuzz).
- port-dec(apple-bytes) == apple-dec: FAIL (0 bytes everywhere entropy-coded).
- self-roundtrip both sides: Apple 288/288; port 252/288 (36 run-path fails).
- determinism: PASS everywhere (0 NONDET over ~23k pairs + edge re-calls).

## Files

- `bin/`: frozen DUTs (port_cli, oracle_probe, liblzmesh.a) + md5s above.
- `api_edge.c/tsv`, `api_edge2.tsv` (post-rebuild stability rerun, identical),
  `perf_cmp.c/tsv`, `zprobe.c`, `zdump.c`.
- `enc/`, `enc2/`, `decA/`, `decP/`: findings.jsonl + summary.json + vectors.
- `decA-pool.jsonl`, `decP-pool.jsonl`: stream pools (reproducible by rerun).
- `vectors/corrupt-run-L5-zeros1024.bin`: §5 minimal vector.
