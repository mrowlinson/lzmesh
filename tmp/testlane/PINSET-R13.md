# PINSET-R13 — R7R1-accept + H4-discriminant pins on M38

Role: testlane pin record. Locks the P0-R7R1 fix (H4, M38) accept side:
29 R7R1 battery-corpus 51B COMP vectors ACCEPT byte-exact vs oracle on
both trees + H4 discriminant boundary (near-miss b8 06-vs-02 pairs,
b8==00+N==1 FAIL leg, REV-8 standing) + 51B-census spot coverage.
Format precedent: PINSET-R12 (124-pin). Cap 70000 throughout (= full
decode). Convention: ret 0 = REFUSE (no output). ret N = ACCEPT N bytes.

Freeze (TODAY, verified, zero edits):
- Tree LIVE = `tmp/portrepo/src/lzmesh_dec.c` 70901 B / 1928 lines
  sha256 `549d27abd41caef3932ac9e509e4dd1e9ccc5f0f92be863783d47f7e2dec2cc3`
  (== M38-LOG FLUSH6 freeze).
- Tree RECON = `tmp/impldec/lzmesh_dec.c` 70901 B / 1928 lines
  sha256 `ae4a7e46fcae55d8edd9ac931cb8e33c64f4b7cd495a963df9d8424a04bae36f`
  (== M38-LOG u7 FIX-LIVE baseline; port-vs-lane FULL diff = L1366
  1-line comment only, pre-existing, untouched by M38).
- H4 present both trees (`u7 R7R1 H4` @L602, b8==02 fall-through rule).
- Redrives `redrive_r13live` / `redrive_r13recon` built TODAY
  `-std=c11 -O2 -Wall -Wextra`, zero warnings (logs
  `out-r13/build-live.log`, `out-r13/build-recon.log`, both empty),
  own-rig main (`redrive_r13.c`, byte-copy of R12 rig + banner rename),
  testlane `lzmesh.h` shim (decode decl identical to port header;
  shim omits encode-only decls). Zero oracle contact in rig. Scoring:
  `score_r13.py` (full log `out-r13/score_full.txt`).
- Oracle legs via in-wall `tmp/portrepo/oracle_probe` (+ `port_cli`
  4th leg), same recipe as M38 FLUSH3. Zero forbidden contact (no
  fullbattery/oraclecache/evidence/other-lane reads; R7R1+acc51 vectors
  via in-wall u7_work lane proof dirs; REV-8 via in-wall vec-r12).

## Block 1 — R7R1-ACCEPT-PINS (29 pins, flushed first)

All 29: oracle rc0 len==n == LIVE ret==n bytes==oracle == RECON
ret==n bytes==oracle == port_cli rc0 bytes==oracle. n parsed from
in-wall filenames. All blobs len 51 tag 01 asserted. Files in `vec-r13/`
(original u7_work/r7r1/ filenames kept verbatim); `.raw` = oracle output
minted TODAY. Full sha256 in `vec-r13/MANIFEST-R13.txt`.

| pin | file (n) | bin sha16 | raw sha16 | lane 70000 |
| R13-A01 | s00-n000057-runs.bin (57) | `c6757894a0097a3a` | `6e38b38dc9c0d1c5` | 57/57 exact |
| R13-A02 | s01-n000063-edge-v1.bin (63) | `b841060367bc2854` | `610426cc9ed69159` | 63/63 exact |
| R13-A03 | s02-n000059-zeros-v1.bin (59) | `c44c83a0b3d485bb` | `e43c68a92ea69823` | 59/59 exact |
| R13-A04 | s05-n000064-runs.bin (64) | `8b2f3c668f0e2529` | `f444c9804bc17d28` | 64/64 exact |
| R13-A05 | s06-n000074-random.bin (74) | `bc316dd5f47a6966` | `778d00be32c18223` | 74/74 exact |
| R13-A06 | s06-n000100-zeros.bin (100) | `5506fb6d5d328b63` | `319b44c767f9a3fc` | 100/100 exact |
| R13-A07 | s08-n000060-zeros.bin (60) | `edce3a18805343ac` | `813c4018c9e53485` | 60/60 exact |
| R13-A08 | s10-n000056-random-v1.bin (56) | `4da1c07ff9f6672e` | `7e6e8ad381093df2` | 56/56 exact |
| R13-A09 | s12-n000057-runs.bin (57) | `ce2ec39e746b0549` | `01904b7a9874ea0f` | 57/57 exact |
| R13-A10 | s12-n000100-zeros.bin (100) | `3dcc01687776850a` | `897e4bf3915fda42` | 100/100 exact |
| R13-A11 | s16-n000054-edge-v1.bin (54) | `631ca7a3abc1753b` | `ae5e7ff8878b15f0` | 54/54 exact |
| R13-A12 | s17-n000063-runs-v1.bin (63) | `16d2a108594085f2` | `ee2de3fdac9a92d9` | 63/63 exact |
| R13-A13 | s22-n000058-zeros.bin (58) | `4428e265aa86c6a0` | `9ff49a59b6f67b76` | 58/58 exact |
| R13-A14 | s25-n000060-random.bin (60) | `e20b3a415ae04218` | `62f1a9e772efa69b` | 60/60 exact |
| R13-A15 | s27-n000056-edge.bin (56) | `574d0e2d481ca97d` | `15161e48a1178d59` | 56/56 exact |
| R13-A16 | s30-n000062-runs-v1.bin (62) | `4f343d3fd80d028b` | `f278fab6b68954fe` | 62/62 exact |
| R13-A17 | s32-n000058-random-v1.bin (58) | `d6da0a1631664ac8` | `d3cbff78c8369f94` | 58/58 exact |
| R13-A18 | s36-n000100-zeros.bin (100) | `075b6248f7718ef6` | `42b459813d2744d3` | 100/100 exact |
| R13-A19 | s37-n000050-runs.bin (50) | `02fdf782f88abb06` | `97a5a3e90e9178de` | 50/50 exact |
| R13-A20 | s37-n000060-random.bin (60) | `7eaf669d088b55a9` | `4bc7a3e1a07f45ef` | 60/60 exact |
| R13-A21 | s38-n000073-zeros.bin (73) | `ba12161ece052858` | `7833b506fd903ba2` | 73/73 exact |
| R13-A22 | s40-n000064-zeros.bin (64) | `936ffa16cf013e4e` | `3880d6c5d9806bd1` | 64/64 exact |
| R13-A23 | s51-n000058-random.bin (58) | `a638e8c824e60215` | `63706dd2aaa503e7` | 58/58 exact |
| R13-A24 | s52-n000059-runs.bin (59) | `e37277fe51a876d3` | `49176e33f89cbb07` | 59/59 exact |
| R13-A25 | s55-n000058-edge.bin (58) | `6dc64a930bfc1b32` | `d9e3dc6cb1176f31` | 58/58 exact |
| R13-A26 | s57-n000059-zeros.bin (59) | `597d16f4eb6e04d0` | `49208de599480237` | 59/59 exact |
| R13-A27 | s57-n000064-random.bin (64) | `f9c76469631c989b` | `7443901728200793` | 64/64 exact |
| R13-A28 | s58-n000055-edge.bin (55) | `a011bef15ed1e458` | `9f139a951a12874d` | 55/55 exact |
| R13-A29 | s59-n000057-zeros.bin (57) | `40483334aab5b702` | `43cd5a402ac0f496` | 57/57 exact |

Block-1 verify: 29/29 accept byte-exact on oracle+LIVE+RECON+port_cli
TODAY (`t1_accept.py` exit 0; rows `out-r13/t1_rows.tsv`).

## Block 2 — H4-DISCRIMINANT-PINS (flushed second)

b8 = stream byte 19 (= L0[8], L0 base 11; led=09 verified). Files in
`vec-r13/`; full sha256 in `MANIFEST-R13.txt`. v01-v08 copied verbatim
from `vec-r12/` (cmp IDENTICAL 8/8 TODAY; sha16 match PINSET-R12 table).

REV-8 standing (8/8 refuse 0/0 both trees TODAY, zero reopen):

| pin | file (clen) | sha16 | b19 | lane 70000 |
| R13-V01 | v01-s01-n100-sparse-0xe00-m13.bin (51) | `b6dd395739a94a12` | 02 | 0/0 |
| R13-V02 | v02-s02-n65-sparse-0xe00-m31.bin (51) | `3e933d30f85d5e27` | 00 | 0/0 |
| R13-V03 | v03-s04-n63-sparse-0xe00-m31.bin (51) | `e3d348934e3fa591` | 02 | 0/0 |
| R13-V04 | v04-s07-n100-sparse-0xe00-m39.bin (51) | `ff03f277b256eb44` | 02 | 0/0 |
| R13-V05 | v05-s07-n128-period-0xe00-m13.bin (59) | `9073936a440dc406` | f8 | 0/0 |
| R13-V06 | v06-s09-n64-sparse-0xe00-m31.bin (51) | `28e61a033d7167c6` | 02 | 0/0 |
| R13-V07 | v07-s11-n256-alphabet-0xe00-m38.bin (75) | `15c220689bb9478a` | 70 | 0/0 |
| R13-V08 | v08-s15-n64-sparse-0xe00-m38.bin (51) | `211247a38696e2a9` | 02 | 0/0 |

b8==00+N==1 FAIL leg (H4 keep-class, A6 sig-only):
| pin | file | b19/sig TODAY | leg (carried) | lane 70000 |
| R13-F00 | v02 (same bytes as R13-V02) | b19=00 sig=020080 | N==1 no-tag11 FAIL (GAPLOG-u7 FLUSH3/5) | 0/0 |

Corpus near-miss pairs (06-accept vs 02-refuse; TRUE diffs TODAY —
CORRECTION vs GAPLOG-u7 "differ ONLY at b8" shorthand: b8 is one of
several differing bytes; offsets 1/10/46 are n-fields where n differs;
23/25/26/28/33/34 are non-gate payload. b8-is-the-gate is proven by
the single-byte forges D01/D02 below, not by these pairs alone):

| pin | accept side (b8=06) | refuse side (b8=02) | TRUE byte-diff TODAY |
| R13-NM1 | s12-n000100-zeros.bin (n=100, A10) | v01 (n=100) | 4B: 19:06>02, 23:00>04, 26:40>00, 28:00>02 |
| R13-NM2 | s22-n000058-zeros.bin (n=58, A13) | v01 (n=100) | 7B: 1,10,19:06>02,23,28,33,46 |
| R13-NM3 | s36-n000100-zeros.bin (n=100, A18) | v03 (n=63) | 7B: 1,10,19:06>02,25,28,34,46 |

Single-byte b8 forge flips (BOTH directions, all-else-identical —
the discriminant proof; verdicts TODAY both trees):

| pin | forge (1B from corpus) | sha256 | lane 70000 | oracle leg TODAY |
| R13-D01 | d01-v01-b19-06.forge.bin (v01 b19 02->06) | `0843dc422a4d4224811de6ac897a74bc7655cba9f302f06b006b92e2622fc267` | 100/100 both, byte-identical out sha `e0b2a9ba9426673ad11ec9d698776c0f18340d57ff3923a8116b1902691ea602` (saved `.forge.raw`) | rc0:100, bytes==lane; port_cli rc0 bytes==lane (4-way exact) |
| R13-D02 | d02-s12n100-b19-02.forge.bin (s12n100 b19 06->02) | `d52beea8818195e28260c72f12957e20fd4a699aaa872628291f7777495ffe34` | 0/0 both | rc10:0 (refuse-agree) |

Block-2 verify: 8/8 standing refuse + F00 refuse + 3 pair-diffs
recorded + D01 100/100 4-way-exact + D02 0/0 oracle-agree, all TODAY
(`t2_disc.py` exit 0; log `out-r13/t2_log.txt`).

## Block 3 — CENSUS-SPOT (flushed third)

470-shape e00-51B census (DIVERGENCE-R7 §D): 89 RAW-51B tag00 + 352
COMP-51B tag01 + 29 R7R1 COMP-51B tag01. Post-H4 expectation: accept-all
470. In-wall coverage TODAY: 381/470 (documented spot-subset).

| pin | set | files | verify TODAY |
| R13-C381 | 352 acc51 COMP-51B (`vec-r13/census/`, verbatim copies of in-wall u7_work/acc51/) + 29 R7R1 (block 1) | per-file bin+out sha256 in `vec-r13/MANIFEST-R13-CENSUS.txt` (352x2 lines) + `MANIFEST-R13.txt` | 352/352 oracle rc0 len==n == LIVE ret==n bytes==oracle == RECON ret==n bytes==oracle (`t3_census.py` exit 0); + 29/29 block-1 => 381/381 |

OWED (full-470 note): the 89 RAW-51B tag00 vectors are NOT in-wall
(no u7_work/vec copy; round7 census joined oraclecache zips, forbidden
to this lane). RAW tag00 never enters the COMP/Q1 path H4 touches, and
all 89 accepted pre-H4 (DIVERGENCE-R7 §D: port accepts 441 incl 89 RAW),
so H4 cannot move them by construction (H4 lives in the is51 sig
branch of the COMP gate; verdict-monotonic per GAPLOG-u7 FLUSH4).
Owed leg: re-drive the 89 on M38 when an in-wall copy exists; expected
89/89 accept-identical, zero gate contact. No gap inside R13 scope:
every in-wall census vector pinned + redrove TODAY.

## Block 4 — verify-all + counts (flushed last)

- Pins total: 44 = 29 R7R1-accept (block 1) + 14 discriminant (8 REV-8
  standing + 1 F00 FAIL-leg + 3 near-miss pairs + 2 b8-forges, block 2)
  + 1 census set-pin R13-C381 (block 3: 352 acc51 + 29 block-1 shared).
- Redrive TODAY: `score_r13.py` 48/48 OK, 0 FAIL, exit 0 (2 freeze +
  2 manifest + 29 B1 + 8 stand + 1 F00 + 3 NM + 2 forge + 1 B3-set),
  on M38-port LIVE (549d27ab) + lane RECON (ae4a7e46). Every pin
  ret+bytes identical across trees. Oracle legs: 29/29 block-1 4-way
  exact (oracle+live+recon+port_cli), 352/352 census 3-way exact
  (oracle+live+recon), D01 4-way exact, D02 refuse-agree — all minted
  TODAY via in-wall oracle_probe/port_cli.
- Hash per pin: sha256 in tables above; full file hashes in
  `vec-r13/MANIFEST-R13.txt` (69 lines) + `vec-r13/MANIFEST-R13-CENSUS.txt`
  (704 lines: 352 bin + 352 out-sha).
- Repro: `redrive_r13live|redrive_r13recon <cap> <outbase> <files...>`;
  `python3 score_r13.py` (exit 0 = all green). Files in `vec-r13/`:
  29 R7R1 (.bin+.raw) + 8 rev8 + 2 forges (+1 .forge.raw) + 352 census/
  + 2 manifests. Scripts: `t1_accept.py`, `t2_disc.py`, `t3_census.py`,
  `score_r13.py`; rig `redrive_r13.c`; logs in `out-r13/`.
- Gaps / non-pins: (1) 89 RAW-51B tag00 owed (not in-wall; zero-gate by
  construction, expected 89/89 accept — see block 3); (2) N/tag11 values
  on discriminant pins carried from GAPLOG-u7 traces, not re-derived
  lane-side (b8-gate proven independently by D01/D02 single-byte flips);
  (3) R10-47 / Q13-floors out of R13 scope (M38-LOG gaps, unchanged).
  CORRECTION carried: GAPLOG-u7 "pairs differ ONLY at b8" shorthand is
  byte-false (TRUE diffs 4B/7B/7B recorded in block 2); discriminant
  conclusion stands via forges. No gaps inside R13 scope: every named
  pin redrove TODAY.
