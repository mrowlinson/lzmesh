# SANITIZER-R4 — LANE-ENC pack9-state first sanitizer round

Wall: sibling ONLY. Reads: tmp/implenc/lzmesh_enc.c (pack9-state) +
selftests + throwaway runners (battery/one/smoke/solver/u33dbg) +
pack7_shim/lzmesh.h + tmp/implenc/GAPLOG-pack9.md + own
SANITIZER-R3.md (method). FORBIDDEN untouched (no LZMESH, no
evidence, no other lanes/rounds, no queryprobe — Q15 vectors used
ONLY via in-wall reconstructions: battery carryovers d06/h6/f1-f4,
u33dbg e5 rebuild, solver-R4 h1 INH hex). No commits. Scratch:
r4work/ (copies; lane enc pristine). Style: terse fragments.

Target pins: enc 7413 lines / 262577 B, sha1 29b69ff97549...e0eb
(cmp copy IDENTICAL; brief's 0a4122e0 NOT matched — size/lines
match, hash differs, recorded as-is). Compiler: Apple clang
21.0.0, arm64-darwin27. Pack9 scope (GAPLOG-pack9): u33 SHAPE-E5
+ u35 SHAPE-H1 arms, solver, emission seam — NEW code, ZERO prior
sanitizer execs.

Flags: -fsanitize=address,undefined -O1 -g -fno-omit-frame-pointer
-std=c11 -Wall -Wextra -Ishim. UBSan print_stacktrace=1,
halt_on_error=1. ASan abort_on_error=1, detect_leaks=0 (LSan
absent on Darwin; leaks via `leaks --atExit` on plain -O1 -g
twins, R3 method).

## Stage 0 — BUILD (status: DONE)

r4work/ copies cmp-clean: enc_r4.c vs lane lzmesh_enc.c IDENTICAL
(262577 B); 5 runners + pack7_shim header copied. ASan+UBSan:
enc_asan.o + battery/one/smoke/solver/u33dbg _asan bins, all
link 0. Plain twins: all 5 build 0. Warnings: enc 0 (warning-
free, both trees); battery_r4.c 2 pre-existing throwaway-only
(-Wunused-but-set w, -Wunused G_f3 — matches pack9 FLUSH4 "2
pre-existing throwaway-only warnings unchanged"). Logs:
r4work/build-asan.log, build-plain.log.

## Stage 1 — SELFTEST (status: DONE)

ASan+UBSan (UBSAN print_stacktrace/halt, ASan abort, leaks off):
battery_asan exit 0 BATTERY ALL-OK 14/14 (selftest_pack1=0 +
5 counts + S3.3 + empty-region + dist 7/7 + h6 x5); solver_asan
exit 0, pack1 ndif=0 / u4 ndif=18 EXACT vs pack9 probe (gap-4
tie-break re-confirmed); u33dbg_asan exit 0, e1=70 e2=396 /
layout lenB=lenC=8 modes=0x8 bo=64 fo=69 / keep=1 (matches
pack9 debug). Carryover identity via one_asan: 6/6 IDENT
(d06 23B, f1 29B, f2 32B, f3 49B, f4 25B, h6 84B). 0 sanitizer
hits across all legs (grep Sanitizer|runtime error = 0). Logs:
r4work/selftest-{battery,solver,u33dbg,carryover}.log.

## Stage 2 — EMISSION-FUZZ (status: DONE)

fuzzenc_r4.c throwaway (NOT a lane change; ASan+plain twins, 0
warnings): 7 seeds (e5 u33dbg-rebuild, h1 INH, d06/f1-f4/h6) x
6 mutation classes (pokes/truncate/extend/periodic-rewrite/
skewed/clean) x 8 levels (E00/E01/E05/E09 + bare/bogus) x dst-
cap dice (full/tight/tiny/0) + solver leg (random freq x
nsym 2..256 x maxlen 1..11 x 4 styles -> pack1_lengths +
bitmap/gather + u4_build) + API-gate probes (dst-NULL,
src-NULL, cap0). Framing oracle: RAW tag/u32/END recheck,
COMP tag, END-only iff nn==0 (S1.7/S2.7; pilot ANOM was
driver-strictness, fixed + contract-verified in-wall).

4 legs x 400000 mixed iters, all exit 0, anom=0, 0 sanitizer
hits (grep Sanitizer|runtime error|ANOM = 0 over all logs):

| leg | seed | acc/ref | raw/comp | solve-ok | anom |
|---|---|---|---|---|---|
| 1 | A5A5A501 | 97811/102020 | 67859/29758 | 20514 | 0 |
| 2 | 5EED1234 | 97702/102388 | 67862/29651 | 20353 | 0 |
| 3 | DEADBEEF | 97973/101971 | 68022/29757 | 20290 | 0 |
| 4 | 12345678 | 97557/101966 | 67850/29545 | 20106 | 0 |

Totals: 1,600,000 iters (~800K emission + ~800K solver),
391,043 acc / 408,345 refused / 271,593 raw / 118,711 comp,
81,263 solver-ok; wall ~6.4 min (<= 8 min budget). API gates
all pass (no ANOM gate lines). Logs: r4work/fuzz-leg{1..4}.log.

## Stage 3 — LEAKS (status: DONE)

R3 method: `leaks --atExit` over plain -O1 -g twins (LSan
absent on Darwin; ASan detect_leaks not re-probed — platform
fact carried). Library baseline: enc_r4.c has ZERO
malloc/calloc/realloc/free references (grep = 0) — stateless,
zero-alloc; sweep confirms driver-level zero.

11 paths, ALL `0 leaks for 0 total leaked bytes`, leaks-exit 0:
battery (ALL-OK run), one x3 (d06/h6/f3 IDENT emits),
smoke x2 (h6 @ E01/E00), solver, u33dbg, fuzz_plain 20K mixed
(FUZZDONE anom=0 — first run used stale pre-fix twin showing
10 driver-strictness ANOMs; rebuilt + re-ran clean),
refusal x2 (usage exit-2, BADHEX exit-2 — in-process frees
covered; leaks exit does NOT propagate target code).
0 library leaks, 0 driver leaks. Logs: r4work/leak-logs/*.log.

## Stage 4 — F1-NOTE (status: DONE)

R4 finding set: EMPTY (0 sanitizer hits over selftest +
1.6M fuzz iters + 20K leaks-twin iters, 0 leaks over 11
paths, framing oracle clean, API gates pass). Mapping
vacuous, same as R1/R2/R3:
- F1 (encoder lazy-const boundaries, per R2/R3 §4): no finding
  maps; owed re-triage resolves NO-NEW-EVIDENCE — record
  stands. (gapf1 record itself NOT re-read: wall.)
- No same/new distinction arises; nothing filed anywhere.

## Verdict: CLEAN (lane-enc pack9-state)

Pack9-state enc (7413 lines / 262577 B, sha1 29b69ff9...)
shows zero findings across: selftest (battery ALL-OK 14/14 +
solver/u33dbg probe-match + 6/6 carryover IDENT, all exit 0);
1.6M-iter / ~6.4 min emission+solver fuzz (391K acc / 408K
refused / 272K raw / 119K comp / 81K solver-ok, 0 anomalies,
API gates pass); 11-path leaks sweep at absolute zero
(library is zero-alloc by grep). Pack9's NEW code (u33/u35
arms, solver, emission seam) has its first sanitizer round:
no ASan/UBSan signal anywhere.

Gaps (owed, not covered):
- e5/h1/r43/d8/d9/t5a/t5b byte-IDENT NOT re-run (goldens live
  in queryprobe, out-of-wall); substituted by e5-rebuild + h1-
  INH + carryover seeds under fuzz + battery carryover IDENT.
- L5/L9 + generalization arms beyond pack9 scope NOT fuzzed
  (u34-owned gaps 1-7 carried from GAPLOG-pack9).
- Fuzz time-bounded (~6.4 min / 1.6M iters); scratch-pointer
  paths NOT exercised (runners pass NULL; scratch leg owed).
- LSan unavailable on Darwin (carried; low risk: zero-alloc).
- Brief-hash mismatch recorded (0a4122e0 vs 29b69ff9...);
  size/lines match, copy cmp-clean.
- Lane enc untouched (reads/copies only; all R4 artifacts in
  tmp/sanitizer/r4work/ + this file); no commits.
