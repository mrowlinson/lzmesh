# IOS-R3.md — standalone older-iOS re-verify on M35-close DUT

Date: 2026-09-17. Lane: ios-runner round3 (BIG). Baseline: R2 = M34, 558/558.
No src edits (build via `ios/Makefile.ios` only). No commits. No oracle contact.

## 0. DUT (exact merge-state + sha)

- State: **M35 CLOSED** — enc-u32 SHAPE-R-TC2 + dec-c19 B2-accept leg.
  NOT in tree: u31 (0 refs, planning-only), u6x (0 refs, reads-only).
- enc sha256 `c605ad41…` / md5 `4a99a054` / 5735 lines / 206343 B / mtime 12:10:36
  (= M35 T1/T2 pin verbatim: 5735/206343; u32 = 37 ref lines, u30 = 20, u31 = 0).
- dec sha256 `e181dbf0…` / md5 `9d14f2c0` / 1767 lines / 63544 B / mtime 12:10:52
  (= M35 c19 pin: 1767 lines; c19-lower = 3 lines, u6x = 0).
- cli sha256 `c1d663cb…` (== M21–M34), header sha256 `c5f46459…` (== M21–M34).
- DECISIONS sha256 `941e2c30…` / md5 `d6487f65`, ends M35 close entry 12:17:07.
- Re-verified twice post-run: enc/dec shas + mtimes + DECISIONS frozen
  (pre-build = post-build = post-run; no racer window this round).
- Toolchain: Xcode 27.0 / Apple clang 21.0.0, SDK 27.0 (same as R2/R11).

PATH NOTE: suite staged verbatim into this dir: gen11.py sha `f4661ae0…`
identical to R2; run13.sh/run13h.sh differ from run12 pair ONLY lines 6-8
(paths). Runners are iOS-lane .sh/.py, zero port-source contact.

## 1. Build (T1): PASS

`make -f ios/Makefile.ios clean && make -f ios/Makefile.ios all` exit 0,
**zero warnings** (`-O2 -std=c11 -Wall -Wextra`; grep count 0 in r3-build.log).
Host baseline `host_cli` (macOS cc, same sources/flags) exit 0, zero warnings.

| Slice | liblzmesh.a (was R2) | port_cli (was R2) |
|---|---|---|
| device | 88,664 B (81,216, +7,448) | 125,184 B (108,640, +16,544) |
| sim-arm64 | 93,616 B (85,328, +8,288) | 126,216 B (109,544, +16,672) |
| sim-x86_64 | 97,832 B (90,408, +7,424) | 96,456 B (88,096, +8,360) |

Binary identity (sha256-16): device cli `8d5f7461…` lib `00b629a7…`;
sim-arm64 cli `0daf8f85…` lib `c70d6c22…`; x86_64 cli `1160fcfc…` lib `e133da60…`;
staged signed sim_cli `0f9a6ed9…` (125,632 B); host_cli `060b8470…` (109,720 B).

## 2. Smoke battery (T2): PASS — 558/558 sim, 558/558 host, ZERO drift

Sim-arm64 CLI on booted iPhone 17 Pro sim 7AF381E4 (prior UDID; two sims booted,
explicit UDID used), ad-hoc-signed copy, shell stdio redirect. Runner run13.sh,
log run.log, exit 0. Host dry-run run13h.sh first: 558/558 exit 0.
Host-vs-sim PASS lines byte-identical (diff clean — stronger than agree).

- All 558 R2 pins reproduced exactly: ascii60 e00 66 B; n001000/n004096 e05
  33 B; n032768 e05 59 B; ascii60 COMP 39 B @e01/e05/e09; bare-5 + e02 reject
  exit-10 (2/2); empty 1 B; p2n35 25 B; p7n100 31 B; zeros100-e05 23 B;
  E2a slivers 41/42/43/44 + 67/68/69/70 + schedule pins + `fffd3f`/`fffd7f`;
  U10-CNT 65542/70006; run22-e05 23 B; SHAPE-R r24 25 B + layout hexpin, r4x8
  + r6x6 RAW vetoes; E2b-TERM n39/n107 32 B + n307 36 B + bo/fo + term hexpins
  + o32 exact; SHAPE-P-SUF p+29 sweep 24/24 + p31e01 60 B + boundaries;
  R12/R12B COMP pins + modes/lit hexpins; R12CD 27/30/31/30/34/30 B + 6
  full-hex oracle-byte pins + 9 veto/guard RAWs (incl cdvTR n15 21 B, cdvTR2
  n35 41 B — u32 fires NOWHERE in-suite); e00 vectors 7/13/20/33/29/29/29/
  33/33/59 B; L0 zeros sweep 27/23/23/23/27/27/27/27/27 B; ZA V1/V2/flats
  exact + sb8 refuse + unused 28 B exact + ib0 refuse (14/14).
- u32/c19 fire nowhere: all trailing-short vetoes hold RAW (D1-family needs
  r2-live+trail, absent from suite vectors); suite holds zero over-long-5B
  forges (c19 accept-only target shape absent); every decode cell rc-identical
  sim-vs-host, zero accept->refuse or reverse flips.
- Mutant sweep 51/51 sim==host agree (rc in {0,10}, zero crashes) + M20 CLI-cap
  4/4 agree via SIMCTL_CHILD_DECODE_SIZE.
- Sim-vs-host enc bytes 231/231 identical; 14/14 hexpins; stderr silent on
  every accept cell; all determinism 8/8 pins hold.

## 3. Floor check (T3): PASS — UNCHANGED

`make -f ios/Makefile.ios verify` exit 0 (log r3-verify.log). vtool stamps:
device `LC_VERSION_MIN_IPHONEOS 7.0`, sim-x86_64 `LC_VERSION_MIN_IPHONEOS 7.0`,
sim-arm64 `LC_BUILD_VERSION IOSSIMULATOR minos 14.0` (ld-enforced, no sub-14
arm64-sim runtime exists — platform reality, same as R1–R2).

Symbols: `nm -u` SET byte-identical to R2 on all three slices (diff clean on
the verify-log sym section; 11th round with zero import delta), counts
19/19/18; forbidden grep empty on all three CLIs; `otool -L` libSystem-only
all slices; 5/5/5 public syms per `.a`; `_lzmesh_*` globals 138 per `.a`
(was 135: +3 = u32's 3 new funcs per M35 T1; c19 adds zero — same
harmless-in-a-`.a` class).

Floors launch/pass: sim-arm64 slice launched + passed 558/558 FOR REAL on the
booted sim (min-iOS-14.0 arm64-sim floor exercised). Device-arm64 (7.0) and
sim-x86_64 (7.0) slices verified statically (minos + libc-only imports +
libSystem-only link) — no physical old device attached, same as R1–R2.

## 4. Size + warnings audit (T4): PASS, no anomaly

- Warnings: 0 in ios build log (all 3 slices), 0 in host build log. Zero-warning
  build holds (12th round running incl. R1).
- Growth is code only: sim-arm64 `__text` 62,376 → 69,796
  (+7,420 = u32 + c19 sections); `__TEXT` 65,536 → 81,920 (+16,384 page-cross
  → CLI file +16,672). Device `__TEXT` 81,920 → 98,304 (second cross, +16,384
  padding → CLI +16,544). x86_64 `__TEXT` 73,728 → 81,920 (+8,192 → CLI
  +8,360); `__text` 68,679 → 75,463 (+6,784, same sections). Libs +7.4–8.3 KB
  all slices (code only, no boundary effects in `.a`).

## 5. Verdict (T5): GO all floors, zero regressions

| Floor | Verdict | Basis |
|---|---|---|
| device arm64, iOS 7.0 | **GO** | minos 7.0 honest, libc-only imports (set-identical), libSystem-only, 5/5 API, zero-warning build |
| sim x86_64, iOS 7.0 | **GO** | same + 18-import set (no _bzero, as R2–R11) |
| sim arm64, iOS 14.0 (ld floor) | **GO** | same + 558/558 executed PASS on booted sim |

- Smoke: 558 PASS / 0 FAIL (sim), 558/558 (host). Regressions vs R2: NONE.
- Spec/corpus context (read-allowed): SPECFINAL-v2 has no deployment section
  (all "floor" hits are codec floors — spec adds no OS constraint, per IOS-1);
  M35's 8 unit FAILs are stale test-lane pins (M23/M30-class, oracle-refuted
  at merge: 5 over-long-5B + 3 D1-COMP flips) — this suite asserts
  roundtrip/agree, never oracle bytes, and the 8 flip shapes are absent here,
  proven by the zero-drift 558. SANITIZER-R1 GO (zero memory-safety findings)
  stands on the M34 DUT; the M35 delta is not sanitizer-covered yet.
- Gaps (not verdict-blockers): (a) no physical-device run (none attached);
  (b) u32 TC2 + c19 B2 new shapes have no absolute sim pins yet —
  suite proves no-drift, not new-shape coverage (same blind-spot class the
  merge lane flagged for unit, M28/M32/M34); (c) M35 stale-pin flips covered
  only via shape-absence here; suggest u32-golden + over-long-5B absolute
  pins next round.

Artifacts (this dir): STATUS.md, r3-clean.log, r3-build.log, r3-verify.log,
host-build.log, hostdry.log (558), run.log (558), gen11.py, run13.sh,
run13h.sh, sim_cli, host_cli, nm-u-*.txt, size-*.txt, work/.
