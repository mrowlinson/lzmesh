# IOS-R2.md — standalone older-iOS re-verify on M34-close DUT

Date: 2026-09-17. Lane: ios-runner round2 (BIG). Baseline: R11 = M30, 558/558.
No src edits (build via `ios/Makefile.ios` only). No commits. No oracle contact.

## 0. DUT (exact merge-state + sha)

- State: **M34 CLOSED (ACCEPTED)** — enc-u30 SHAPE-R-TC1 + dec M33 u6w B1-narrow.
  NOT in tree: c19 B2-accept (held, no verdict), u31 (planning-only, zero bytes).
- enc sha256 `f3b2fbd1…` / md5 `cb00fcb8…` / 5158 lines / 186981 B / mtime 11:35:49
  (= M34 T2 pin verbatim: 5158/186981, 13 u30 refs, 0 u31).
- dec sha256 `f1997067…` / md5 `87c95030…` / 1751 lines / 62622 B / mtime 11:25:24
  (= M33 u6w pin).
- cli sha256 `c1d663cb…` (== M21–M34), header sha256 `c5f46459…` (== M21–M34).
- DECISIONS sha256 `bcc6241e…` / md5 `60a149c2…`, ends M34 close entry 11:42:54.
- Re-verified post-run: enc/dec mtimes + shas frozen (no post-close racer).
- Toolchain: Xcode 27.0 / Apple clang 21.0.0, SDK 27.0 (same as R11).

RACER NOTE: M34 enc-u30 cp landed 11:35:49 mid first ios build (11:36, exit 0,
zero warnings, sizes recorded but UNTRUSTED). Rebuilt clean 11:41 on settled
tree (sha f3b2fbd1 before + after) — sizes byte-identical, proving the first
build had post-cp bytes, now on record. M34 closed ACCEPT during the sim run;
final tree == M34 pins exactly, so all results stand on the M34-close DUT.

PATH NOTE: brief READ-ALLOW `tmp/ios/` did not exist; baseline read from
`tmp/iostarget/` (IOS-BUILD.md + IOS-RESMOKE11.md, reports only, zero source
contact) + `ios/build/resmoke11/` runner scripts (iOS-lane .sh/.py, not port
sources). Suite staged verbatim into this dir: gen11.py sha `f4661ae0…`
identical; run12.sh/run12h.sh differ from run11 pair ONLY lines 6-8 (paths).

## 1. Build (T1): PASS

`make -f ios/Makefile.ios clean && make -f ios/Makefile.ios all` exit 0,
**zero warnings** (`-O2 -std=c11 -Wall -Wextra`; grep count 0 in r2-build2.log).
Host baseline `host_cli` (macOS cc, same sources/flags) exit 0, zero warnings.

| Slice | liblzmesh.a (was R11) | port_cli (was R11) |
|---|---|---|
| device | 81,216 B (68,168, +13,048) | 108,640 B (91,816, +16,824) |
| sim-arm64 | 85,328 B (71,096, +14,232) | 109,544 B (109,112, +432) |
| sim-x86_64 | 90,408 B (76,752, +13,656) | 88,096 B (75,368, +12,728) |

Binary identity (sha256-16): device cli `420cdbf4…` lib `fff4b187…`;
sim-arm64 cli `0b09aec9…` lib `0ae0077e…`; x86_64 cli `4161799b…` lib `acf3880c…`;
staged signed sim_cli `8a52d57e…` (109,056 B); host_cli `a0c2e6a3…` (93,048 B).

## 2. Smoke battery (T2): PASS — 558/558 sim, 558/558 host, ZERO drift

Sim-arm64 CLI on booted iPhone 17 Pro sim 7AF381E4 (prior UDID; two sims booted,
explicit UDID used), ad-hoc-signed copy, shell stdio redirect. Runner run12.sh,
log run.log, exit 0. Host dry-run run12h.sh first: 558/558 exit 0.

- All 558 R11 pins reproduced exactly: ascii60 e00 66 B; n001000/n004096 e05
  33 B; n032768 e05 59 B; ascii60 COMP 39 B @e01/e05/e09; bare-5 + e02 reject
  exit-10 (2/2); empty 1 B; p2n35 25 B; p7n100 31 B; zeros100-e05 23 B;
  E2a slivers 41/42/43/44 + 67/68/69/70 + schedule pins + `fffd3f`/`fffd7f`;
  U10-CNT 65542/70006; run22-e05 23 B; SHAPE-R r24 25 B + layout hexpin, r4x8
  + r6x6 RAW vetoes; E2b-TERM n39/n107 32 B + n307 36 B + bo/fo + term hexpins
  + o32 exact; SHAPE-P-SUF p+29 sweep 24/24 + p31e01 60 B + boundaries;
  R12/R12B COMP pins + modes/lit hexpins; R12CD 27/30/31/30/34/30 B + 6
  full-hex oracle-byte pins + 9 veto/guard RAWs (incl cdvTR n15 21 B, cdvTR2
  n35 41 B — u29/u30 fire NOWHERE in-suite); e00 vectors 7/13/20/33/29/29/29/
  33/33/59 B; L0 zeros sweep 27/23/23/23/27/27/27/27/27 B; ZA V1/V2/flats
  exact + sb8 refuse + unused 28 B exact + ib0 refuse (14/14).
- Mutant sweep 51/51 sim==host agree (same 5 accepts as R5–R11, rc in {0,10},
  zero crashes) + M20 CLI-cap 4/4 agree via SIMCTL_CHILD_DECODE_SIZE.
- Sim-vs-host enc bytes 231/231 identical; 14/14 hexpins; stderr silent on
  every accept cell; all determinism 2x pins hold.

## 3. Floor check (T3): PASS — UNCHANGED

`make -f ios/Makefile.ios verify` exit 0 (log r2-verify2.log). vtool stamps:
device `LC_VERSION_MIN_IPHONEOS 7.0`, sim-x86_64 `LC_VERSION_MIN_IPHONEOS 7.0`,
sim-arm64 `LC_BUILD_VERSION IOSSIMULATOR minos 14.0` (ld-enforced, no sub-14
arm64-sim runtime exists — platform reality, same as R1–R11).

Symbols: `nm -u` SET byte-identical to R11 on sim-arm64 (diff clean; 10th round
with zero import delta), counts 19/19/18; forbidden grep empty on all three
CLIs; `otool -L` libSystem-only all slices; 5/5/5 public syms per `.a`;
`_lzmesh_*` globals 135 per `.a` (was 129: +6 = u29 want/emit/trail_layout +
u30 want/emit/tc1_layout; u6w adds zero — same harmless-in-a-`.a` class).

Floors launch/pass: sim-arm64 slice launched + passed 558/558 FOR REAL on the
booted sim (min-iOS-14.0 arm64-sim floor exercised). Device-arm64 (7.0) and
sim-x86_64 (7.0) slices verified statically (minos + libc-only imports +
libSystem-only link) — no physical old device attached, same as R1–R11.

## 4. Size + warnings audit (T4): PASS, no anomaly

- Warnings: 0 in ios build log (all 3 slices), 0 in host build log. Zero-warning
  build holds (11th round running incl. R1).
- Growth is code only: sim-arm64 `__text` 50,076 (R11 staged copy) → 62,376
  (+12,300 = u29 + u30 + u6w sections); `__TEXT` still 65,536 (no boundary
  cross → CLI file +432 only). Device CLI +16,824 = `__TEXT` 65,536 → 81,920
  page-boundary cross (+16,384 padding) + code — boundary event, not bloat.
  x86_64 `__TEXT` 73,728 / `__text` 68,679, consistent (fatter codegen, same
  sections). Libs +13–14 KB all slices (enc.o text 48–57 KB, dec.o 10–12 KB
  per slice).

## 5. Verdict (T5): GO all floors, zero regressions

| Floor | Verdict | Basis |
|---|---|---|
| device arm64, iOS 7.0 | **GO** | minos 7.0 honest, libc-only imports (set-identical), libSystem-only, 5/5 API, zero-warning build |
| sim x86_64, iOS 7.0 | **GO** | same + 18-import set (no _bzero, as R2–R11) |
| sim arm64, iOS 14.0 (ld floor) | **GO** | same + 558/558 executed PASS on booted sim |

- Smoke: 558 PASS / 0 FAIL (sim), 558/558 (host). Regressions vs R1–R11: NONE.
- Spec/corpus context (read-allowed): SPECFINAL-v2 has no deployment section
  (all "floor" hits are codec floors — spec adds no OS constraint, per IOS-1);
  DIVERGENCE-R6 full-battery 17,731 ENC_DIFF rows are encoder byte-identity gaps
  with ZERO decode rows — this suite asserts roundtrip/agree, never oracle
  bytes, so corpus scale does not move any pin here.
- Gaps (not verdict-blockers): (a) no physical-device run (none attached);
  (b) u29 TRAIL + u30 TC1 + u6w B1 new shapes have no absolute sim pins yet —
  suite proves no-drift, not new-shape coverage (same blind-spot class the
  merge lane flagged for unit, M32/M34); (c) M33 B1 reject legs covered only
  via agree-cells; suggest u30-golden + B1-forge absolute pins next round.

Artifacts (this dir): STATUS.md, r2-clean.log, r2-build.log (racer, superseded),
r2-build2.log, r2-verify.log, r2-verify2.log, host-build.log, hostdry.log (558),
run.log (558), gen11.py, run12.sh, run12h.sh, sim_cli, host_cli, work/.
