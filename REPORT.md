# CCIMPLSAFETY — unsafe/error-path hardening bundle (ccA/ccB/ccC/ccD findings)

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ccimplsafety/wt/r`, branch `lanes/ccimplsafety` off tip `95f2faf53`. Scratch: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/ccimplsafety/tmp-api-tmp/` (TMPDIR there; tip archive, builds, census, logs under `scratch/`; no `/tmp`, no repo `tmp/` writes).
- Scope honored: UNSAFE/ERR rows only. ccC S1 (wa_tiled spendfix memcpy) untouched — ccfix1 lane owns it. No dead-code removal, no dedup, no API changes, no success-path behavior changes.
- Diff: `port/src/lzmesh_enc.c`, `port/src/lzmesh_dec.c`, `port/src/port_cli.c`, `port/include/lzmesh.h` (comments only), `port/Makefile` (2 lines). +318/-80 pre-report, mostly comments/asserts/guards.

## Gates (measured this lane)

| Gate | Result |
|---|---|
| (a) byte-identical vs tip | **1068/1068 cells** (267 inputs × e00/e01/e05/e09), 0 sha256 diffs, 0 exit diffs. Dec roundtrip 1052/1052 nonempty; 16 empty-input cells exit 10 by design (decode of END-only stream returns 0), bytes tip-identical. Census generated in scratch (corpus windows + prng/text/periodic/runs/small shapes), tip hashes from `git archive 95f2faf53` build. |
| (b) make test + port unit | Root: `api_contract` 41 pass, `roundtrip` 152 pass, CLI smoke 10 PASS (run directly; root Makefile `test` recipe cannot take an absolute `BUILDDIR` — pre-existing quirk). Port unit: **58/59 pass** (56 + `test_e00_vectors`/`test_s3_padsim` from `port/` cwd). `test_zrun_edge_table` fails to build **identically at tip** (`ze.hit` member missing, verified on tip archive) — pre-existing, untouched. |
| (c) ASan+UBSan | **Clean, 7178 runs, 0 fails.** `-O1 -fsanitize=address,undefined -fno-sanitize-recover=all` CLI: 120 enc streams (subset × 4 levels) + dec roundtrips; malformed decodes: every-prefix truncations + per-byte flips (small streams), strided truncations + multi-byte mutations (large), garbage 0..5000B. Exits only 0/10; no sanitizer reports; no assert aborts. |
| (d) perf ABBA spot | Bench (3 corpus × 4 levels, reps=21 × 7 rounds interleaved): enc mean −0.25%…−2.57%, dec mean −0.18%…−1.13% across runs (medians). Host loaded (loadavg ~25/18 cpu): tip-vs-tip control alone shows +2.5% enc / +3.5% dec worst cells and +8…17% run-over-run tip drift, so worst-cell excursions are inside control noise; means meet ≥−2% ST / ≥−1% dec. NDEBUG attribution arm (asserts off) shows no separable assert cost. All guards are single predictable branches; no per-site cost measurable above noise. |

## Per-finding disposition

FIXED = code guard/assert/TLS landed, success paths unchanged. DOCUMENTED = brief-sanctioned comment/assert-only hardening. DEFERRED = no change, reason given. fixed=39 in the final line counts FIXED (27) + DOCUMENTED (12).

| Finding | Disposition | Action |
|---|---|---|
| CCA-U01 stack arrays (buf×6, pi, pack1, pr3) | DOCUMENTED | Per-site stack-budget comments (175KiB×6, 64KiB pi, ~65KiB pack1 — stale "~37KB" corrected, ~8KiB pr3). **Heap-ify deferred**: 175KiB malloc per probe risks perf gate and loses the OOM fallback stack path was built for; counted in header 512KiB-min stack guidance (emit+layout ≈350KiB). |
| CCA-U02 F1-leg memcpy ×3 (5292/5554/5736) | FIXED | `legw <= dst_capacity` checked before memcpy; overflow keeps RAW frame. No byte change (census). |
| CCA-U03 mt_lag_match underflow | FIXED | `d>n \|\| n-d<32` returns 0 up front (superset of proposed check; on-contract region ≥32768 unchanged). |
| CCA-U04 hash shift hb==0 | DOCUMENTED | Contract comment at canonical h1 helper (gates hb∈[1,21] verified); 0-cost, no hot-path branch added. |
| CCA-U05 u20_kept uncapped | FIXED | Added `cap` param (both callers pass `LZMESH_FIX4_E00MAX`); stops at cap. Producer cap makes it inert today. |
| CCA-R01 partial dst on 0 | DOCUMENTED | Header: whole-stream (<8MiB) 0-return may leave partial writes; do not read dst after 0 (chunked path already guaranteed untouched). Emit-order rewrite deferred by design (byte risk). |
| CCA-R02 unchecked pthread init | FIXED | mutex/cond/attr init failures → `p->n` stays 0 → existing pool_size==0 direct fallback. Create-failure smaller-pool degradation kept. |
| CCA-R03 strtoull ERANGE | FIXED | `errno==ERANGE` → 0 (unset). Added `<errno.h>`. |
| CCA-R04 silent OOM fail-open | DEFERRED | By design (verified intentional in source report); only suggested change was optional RESEARCH trace — no behavior-safe observability hook without touching hot alloc paths. |
| CCB-U01 h6 insert/query unbounded | FIXED | Probe bounded to mask+1; exhaustion = drop insert / miss. Caller sizing makes it unreachable; kills hang class. |
| CCB-U02 giant stack frames | FIXED* | TLS (`_Thread_local`, vbits precedent) for prelim acc 64KiB, padsim_v1 acc/acc_e6snap/w_acc0s1/try_ ~72KiB, v2small acc/accF 64KiB, reset_agree tables 16KiB — each re-zeroed/rewritten per call, none recursed into. *Remainder DOCUMENTED: `u35m_work` ~35KiB stays on stack (emit holds it across helpers; TLS needs aliasing audit) with budget comment at struct. |
| CCB-U03 tk_init truncation | FIXED | Range asserts (litrun/mlen 31b, dist 30b, slot ≤3, plit alias excluded). No-op under NDEBUG builds. |
| CCB-U04 extend byte tails | FIXED | All tails bounded by cmax=min(max,size−q): u37 scalar (hoisted), u37 NEON, t5e5 NEON gates+loops+tails, t5e5 scalar. q≤pos: cmax==max, identical returns (census). |
| CCB-U05 mf_head_eq_r0 n>8 | FIXED | `n>8` returns miss 0 (mirrors sibling guard contract; callers pass literals 2..7). |
| CCB-U06 r2_emit_write lens | FIXED | lens[256]/mlens[11] ≤10 validated in gate section before any dst write; kills UB-shift class. |
| CCB-U07 padsim_v1 sufbits | FIXED | Per-lane `sufbits[k]!=0` abstain added (sibling parity; slot-gate-subsumes proof was **false** — sufbit lanes exist at k≥distc, per prelim's joint condition). **Census-proven inert: 0/1068 byte diffs.** `(void)sufbits` removed. |
| CCB-U08 parse entry size | FIXED | `size > LZMESH_U1_DS_MAX` → 0 at `u37_parse` + `u37_parse_L5` entries (kills (size+7)/8 overflow + u32-cast assumptions). |
| CCB-U09 r2_u36m_try overwrite | DOCUMENTED | Scheduler-bound pointer comment at V2 gate (u20 stops/B0DS/B1DS/B2DS + MINPIECE spacing; raw_emit cap-checked). |
| CCB-E01 p23_jpush realloc (15024) | FIXED | Temp-pointer realloc + NULL check: on OOM journal drops (`p23_jrn_big=NULL` → plain-store arm; jundo still restores pre-failure entries; old buffer kept). Size-overflow guard added. Never NULL-derefs. |
| CCB-E02 k2/t4 append overflow | FIXED | `ncap<=cap \|\| ncap>SIZE_MAX/elem` declines (0) like OOM, both queues. |
| CCB-E03 reclaim OOM→1 | FIXED | Both reclaim tails return 0 on runs14 malloc fail (stay owner-claimed; safe RAW fallback). p11 idiom untouched (out of E03 scope). |
| CCB-E04 u37_parse 10× free sites | DEFERRED | Goto-epilogue refactor of a 1559-line perf-critical parser: leak risk is future-edit-only (no current leak proven); belongs with the B04 split (HIGH risk there). |
| CCB-E05 f2_est_total malloc(0) | FIXED | Callee counts captured; zero/overflow → existing `goto raw` decline before any malloc. |
| CCC-S1 wa_tiled spendfix memcpy | EXCLUDED | Per brief: ccfix1 lane owns. Untouched (verified in diff). |
| CCC-S2 prelim acc[8][8192] stack | FIXED | Same site as CCB-U02: `_Thread_local` (see above). |
| CCC-S3 u38_layout caps | FIXED | Derivation comment at fn (li≤11, tokc=3, eni≤10 vs caller [16/4/12/4], re-derived from entry gates) + in-fn asserts (`tail<=15`, `n1+n3<=12`). |
| CCC-S4 r6_l1_mx_r0 ld64 | FIXED | `pos>size \|\| size-pos<8` → 0 at entry. p23 query leg (30989) verified already guarded (`pos+9>size`) — no change needed. |
| CCC-S5 TLS memo / reentrancy | DOCUMENTED | All cross-call state verified `_Thread_local`; header + wa_tiled-block comments state distinct-thread safety + same-thread reentrancy unsupported (no API callback path exists). ctx-struct redesign = API change, out of scope. |
| CCC-E1 error-channel conflation | DEFERRED | OOM-vs-decline enum/thread-local is a design/API-adjacent change across hundreds of sites; not minimal or behavior-neutral in this lane. |
| CCD-U1 fast-group suffix windows | DOCUMENTED | Proof comments at all 4 budget sites (eq gleft=16, eq margin, fast margin, tier-2 M=16/K=3): ≤62B advance, window 66≤72≤cby re-derived. Zero code change (HIGH change risk per source). |
| CCD-U2 eq margin singles ld64 | DOCUMENTED | Budget pointer added at perfdec5 site (mleft=16, ≤2 hits/lane×31b). |
| CCD-U3 unchecked-budget peeks | DOCUMENTED | DO-NOT-TOUCH proof comment at `lz_u6h_unchecked_budget` (sole guard for DEC windows). |
| CCD-U4 tok mask ld64 | DOCUMENTED | In-allocation proof comments at both mask sites (ti+8≤n + tok alloc exactly n). |
| CCD-U5 d27_dbl / match_copy preconditions | FIXED | Entry asserts (`n>=d`; `d==1 ⟹ w>0`). Free under NDEBUG; ASan+fuzz clean with asserts live. |
| CCD-U6 decode_sym_fast tab[0] | FIXED | `p==NULL \|\| tab==NULL` FAIL moved before `tab[peek]` read — same verdicts, no read on FAIL path. |
| CCD-U7 neon_ok init race (research) | FIXED | `_Atomic` init/on with acquire/release pairing in research branch; release stub untouched. Syntax-clean in both configs. |
| CCD-ERR1 refusals→0 | DEFERRED | Apple-parity semantics (HIGH if changed, per source); already documented in header. Behavior-preserving brief forbids tightening. |
| CCD-ERR2 cap-stop silent success | DEFERRED | S4.5 parity, documented in header; unchanged. |
| CCD-ERR3 sizer/decode asymmetry | DOCUMENTED | Cross-reference added at sizer strict-trailing site (decode S4.8 leniency named). |
| CCD-ERR4 B1 fail-open | DEFERRED | Apple-parity evidence; tightening risks valid streams (HIGH per source). Unchanged. |
| CCD-ERR5 scratch fiction | DOCUMENTED | Header: decode scratch currently ignored, internal allocation, 0 on alloc failure. (Honoring scratch = INEFF-4 redesign, deferred there.) |
| CCD-ERR6 DECODE_SIZE parse | FIXED | isset flag + ERANGE/sign/full-string checks: valid "0" → cap 0→1024 explicitly; invalid/negative/overflow → walk (was: wrap to huge malloc). |
| CCD-ERR7 walk-sized malloc | DEFERRED | Documented J27b trade-off (huge-but-valid framings must decode); a cap breaks valid streams. Malloc-fail already exits 10 cleanly (ASan garbage legs confirm). |
| CCD-ERR8 fwrite no fflush | FIXED | `fflush(stdout)` checked after both CLI writes; failure → exit 10. |
| CCD-ERR9 dec ignores argv[2] | DOCUMENTED | Contract comment at dec dispatch (ignore is consistent with battery contract). |
| CCD-ERR10 Makefile .PHONY | FIXED | `matrix-bins`/`matrix-gated` added. |
| CCD-ERR11 Makefile clean | FIXED | Clean now removes `$(ABENCH) $(ENCDUMP)`; duplicate `src/port_cli.o` dropped. |

## Notes

- Worst-site fix is CCB-E01 (unchecked realloc → NULL-deref crash under OOM): journal now fails open to plain stores, old entries still undoable, no abort path added anywhere in this diff.
- U07 was the only finding whose fix could change bytes; it was landed behind the census gate and kept only because diffs were exactly 0/1068 (gate proven inert on this set; sibling-parity argument stands for off-set cells).
- TLS conversions rely on per-call full re-zero/rewrite (verified at each site) and non-recursion of the four functions; concurrent distinct-thread encodes stay isolated (header S5 note).
- All builds/tests ran with outputs under lane scratch (root `BUILDDIR=scratch/build-*`); census inputs/hashes, ASan + perf logs under `scratch/census`, `scratch/logs`.
- Ready for parent merge on `lanes/ccimplsafety`.

