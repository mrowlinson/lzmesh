# GAP-12 — API/ABI contract battery A1+A2 (+F closers) — EVIDENCE
Style: terse fragments. Leg: host only (/usr/lib/libcompression.dylib, dlopen). 4080 isolated
codec calls (3624 OK + 456 crash, all SIGSEGV) + 3600 thread ops. 0 harness faults. 103 logs.
Method: per-cell process; each call in forked child over MAP_SHARED arena (mmap redzones +
PROT_NONE guards); parent survives SIGSEGV, dumps ret/errno/fnv/canaries. Pred deck precommitted
(PREDICTIONS.md sha 775901be, 2026-09-17T04:00:30Z, 92 cells) before probes; F1..F10 post-deck
(FOLLOWUPS.md/FOLLOWUPS2.md, predictions pre-F-runs). Every row: pred → meas + bytes + log.
Verdict: ✓ pred held, ✗ pred wrong (correction = finding), ~ partial/confounded.

## A1 crash/zeroing census (48 cells)
W0 controls N=5: A1-01 enc1B E05 pred ret7 exact+errno-untouched → meas ret7
`00 01 00 00 00 41 ff` ✓ + UNPREDICTED residue `0a 00 41` past ret (beyond=3, 5/5 determ) ~
(M2). A1-02 dec7B pred ret1 `41`+A5-rest → meas exact ✓ beyond0. A1-03 E09-1K pred 20..60
tag01 → ret27 `01 00 04 00 00 10 00 10 00 41 07 ff f6 03 00 00 ...` ✓ beyond0. A1-04
NULL-vs-explicit pred identical → 32/32 fnv c5a1679c ×10 ✓.
W1 E09-onebyte N=100: A1-10 NULLscratch pred p .01-.50 → 0/100 ret7 beyond3 ✗ (no crash-prob
host leg). A1-11 explicit pred p0 → 0/100 ✓. A1-12 E05 pred p0 ✓. A1-13 cap7 pred p~A1-10 →
0/100 ret7 red0/64 ✗-crash ✓-ret + exact-cap OOB-clean. A1-14 cap0 pred p0 ret0 ✓. A1-15
heapfrag pred p>A1-10 → 0/100 ✗-moot. A1-16 empty pred p0 ret1 `ff` ✓ beyond0. A1-17 E01
pred p0 ✓.
W2 NULL-matrix N=20, ALL ✓: A1-20 enc dstNULL64 crash20/20 sig11. A1-21 dstNULL0 ret0.
A1-22 srcNULL1 crash20. A1-23 srcNULL0 ret1 `ff`. A1-24 bothNULL len0cap64 crash20 (ff-write
to NULL). A1-25 bothNULL0 ret0. A1-26 dec dstNULL64 crash20. A1-27 dstNULL0 ret0. A1-28
srcNULL7 crash20. A1-29 srcNULL0 ret0 untouched. A1-30 bothNULL crash20. A1-33 len0cap1NULL
crash20. A1-34 allNULL0 ret0. A1-35 len0cap0 ret0. A1-31 PRNG16K E09 NULL-vs-expl: 16390/
16390 fnv 846bf2cf ×40 ✓ beyond9 (M2). A1-32 dec NULL-vs-expl: 4096/4096 fnv 34f07dc5=input ✓.
W3 canary N=5: A1-40 enc undersize E32 cap22+guard pred ret0 stream-prefix red0 → meas ret0
21B prefix `00 00 10 00 00 15 00 15 00 41 42 43 44 ff 00 ff db 0f 00 00 03`+A5 red0 ✓
(tag-00 compressed-shaped fail staging, U5). A1-41 dec cap100+guard pred ret100 safe →
ret100 red0 ✓ (S4.5 + cap-clamp vs M4). A1-42 pred src-same ✓ ret27 beyond0. A1-43 NULLdst
pred crash+src-same → 5/5 sig11 hash c40bf6cc→same ✓ (zeroing NOT src-side). A1-44 scratch1K
small-stream pred crash/corrupt p≥.5 → 5/5 OK ret4096 CORRECT (fnv=input) scr0/8192 ✗
(conditional: safe when need fits). A1-45 tag16 2blk pred ret0 "AB"+tags → ret0 beyond2 head
`41 42 10 10 ...` ✓ stop-exact.
W4 guard N=5: A1-50 enc E16390 cap16290 red8K+guard pred ret0 red-intact → ret0 red0/8192
9B prefix `00 00 40 00 00 0f 40 0f 40` ✓ (early-abort staging, U5). A1-51 scratch8K TEXT32K
pred crash p≥.5 → 0/5 crash ret32768 CORRECT (F1 fnv 6b4cf871=input) scr2794/8192 sfirst0
✗-crash ✓-OOB (SILENT heap overflow, plaintext `6d 69 76 64 78 ...` past scratch — M3).
A1-52 exact-cap+guard pred ret4096 safe ✓. A1-53 C7-edge+srcguard pred ret0 untouched safe →
ret0 untouched ✓ BUT forge C6-confounded (ds3 fo11) → order via F3 ~.
W5 paradox N=20: A1-60 cap0 ret0 ✓. A1-61 cap1 ret0 ✓. A1-62 cap6 ret0 ✓. A1-63 cap7
crash20/20 ✓. A1-64 cap64 crash20/20 ✓. Boundary 6→7 SHARP (M1). A1-65 dec: cap0 OK ret0,
cap1 CRASH, cap64 CRASH (40 crashes=20×2) ✓ (needed=declen1).
W6 N=5: A1-70 sizes 1388428/65536 exact ✓ + 32/32 equiv ✓. A1-71 raw-trunc pred ret0
untouched?-or-partial → ret0 + 1B `41` (streaming) ✓-ret. A1-72 sizes: dec 65536×4 ✓; enc
E00 323468 E01 1372044 E05 1388428 E09 8728460 ✓. A1-73 normal-arm 0/5 ret7 ✓; no-ASLR arm
NOT RUN moot (p=0, U1).

## A2 contract forges (44 cells)
W1 order N=3: A2-01 C8zero pred ret0 untouched → untouched ✓ (C6-valid ds16 fo9: header
pre-replay ✓). A2-02 C3viol pred ret0 untouched-C3-first → untouched ✓ (C3 isolated: C6
9<2^31 ok, C7 19<20 ok). A2-03 raw16trunc5 pred ret0 untouched → ret0 + 6B `48 45 4c 4c
4f ff` ("HELLO"+END over-copy) ✗-bytes (M5: min(ds,remaining) incl END). A2-04 C14/C15 pred
ret0 partial → ret0 untouched ✗ + C6-CONFOUNDED (ds8 fo10) → F7. A2-05 resvmode pred ret0
untouched → ret0 untouched ~ C6-confounded (ds4 fo9) → F2 causal reject ✓. A2-06 hibits
pred accept → ret0 ~ C6-confounded (ds3 fo11) → F2 causal IGNORE (byte-identical).
W2 N=3: A2-10/11 empty-src dec ret0 ✓ untouched. A2-12 empty enc ret1 `ff` ✓ beyond0.
A2-13 empty cap0 ret0 ✓. A2-14/15 beyond-ds ret1/4096 beyond0 ✓ (dec past-ret intact).
A2-16 ds0 ret0 untouched ✓ (C2, 0-copy). A2-17 AB ret2 ✓. A2-18 trunc pred ?→ ret0 +1B
`41` (streaming, =A1-71). A2-19 2blk+badtag pred ret0 AB-prefix → beyond2 `41 42` ✓.
W3 N=3: A2-20 enc NULLdst crash3/3 sig11 ✓ (no size-query). A2-21 NULLsrc0 ret1 ✓. A2-22
equiv 32/32 fnv-eq ✓. A2-23/24/25 errno 24301→24301 all ✓ (success+error+NULL). A2-26
12-forges: ALL ret0, errno untouched, 0 crash ✓ 0-only (no SIZE_MAX); beyond 0/0/6/0/0/0/
1/2/0/0/0/0 (raw-streaming partials vs header-untouched). A2-27 enc caps1..10 ALL ret0 ✓
(no encode trunc-cap).
W4 N=3: A2-30 inplace-raw (aliased base, disjoint ranges) ret2 `41 42` ✓ (limitation noted:
ranges disjoint). A2-31 dst=src+1 comp pred corrupt/0 → ret0 + ABCD prefix (dst clobbers
unread src) ✓. A2-32 far 4096/4096 ✓. A2-33 enc inplace pred corrupt/0 → ret32 head ==
far control IDENTICAL ✗ (single-comp-block safe, parse-before-write). A2-34 control ✓.
A2-35/36 hammer 8×50: alleq1 ret32 h7a5ed07c / ret4096 h34f07dc5 ✓ (hashes cross-match
A1-32 srchash + PAT input). A2-37 shared-dst race alleq1 correct ✓. A2-38 garbage
360 calls: ALL ret0 0 crash ✓; 327 untouched + 33 partials (11 inputs×3, 63..539B M5).
A2-39 cap4101 ret4096 beyond0 ✓. A2-40 4101B enc ret4107 walk nb1 sum4101 ✓ beyond9.
A2-41 raw4101 ret4101 ✓.
W5 tiny N=1: PRNG 16K..64K all single-raw S+6 nb1 tag00 ✓. TEXT: nb1 ≤57344, nb2 @61440
(ds0 57946)/65536 (ds0 57900); A2-57 grid 16K..64K step4K: nb2 @57344?no @61440 yes...;
F6 step512: nb = 1,1,2,2,1,1,1,2,2 over 57344..61440 → NON-MONOTONIC (seeds differ per
size; no clean size-T; split band 57.8K..61.4K first-ds0 57860..60169, content-dependent).
Pred "step exists" ~; clean-T ✗. All walks w=0 sum=S ✓.

## F closers (10 cells, N=3; F6 N=1)
F1 explicit-TEXT32K: ret32768 DSTFNv 6b4cf871 == A1-51 undersize == inputfnv ✓ triple-equal
(M3: OOB + correct bytes). F2 real-stream flips (fo21 flags0208: litRAW tokREPEAT lenRAW
distREPEAT): control 4096 fnv34f07dc5 ✓; hi-bits|F000 → 4096 fnv34f07dc5 IDENTICAL
(post-deck STRICT pred ✗ → verdict IGNORED, causal single-flip); lit-mode3 → ret0 untouched
✓ causal REJECT. F3 C6-valid C7 (ds32 fo12, 22B+guard): ret0 untouched no-crash ✓ isolated;
+END variant: ret0 + 17×`48` (pred 3 ✗ → M4). F4 raw-Q overlap: control 4101 fnv-f59f5658;
doff1 → 4101 IDENTICAL (pred corrupt ✗; uniform-Q hid direction + END survived); doff2048/
4100 → ret0 + full-Q prefix (END clobbered) (pred ret4101 ✗). → F9. F5 PRNG in-place vs
far: ret 16390=16390 ✓ but dretfnv aae7b80b≠2061d6ca + head differs (pred identical ✗ →
raw-fallback in-place CORRUPTS). F6 bisect above (record-only ✓). F7 C6-valid C14 (token
0x20, dist0): ret0 + 17B `48`+16×`00` (pred 1B ✗ → M4). F8 tails 3/3 determ: `0a 00 41`
✓ (fo10+'A' fallback theory); PRNG16K 9B `65 33 56 c0 ff fc 3f 00 00`; 4101B 9B `56 ce
1f c0 ff 01 10 00 00` (shared `c0 ff`+`00 00` shape, recorded). F9 patterned trunc100:
doff6/1/control ALL ret100 dretfnv de239011 correct `00 01 02 ...` (pred echo ✗ →
memmove-SAFE all directions; R5 closed). F10 two-phase: phase1 ret16390 walk VALID nb1
sum16384; phase2 ret16384 d2fnv dc54c944≠inpfnv 64b9551b match0 ✓ SILENT corruption.

## Mechanisms (M1..M13)
M1 NULL-gate rule: enc+dec check fit BEFORE touching dst: NULL dst + cap<needed → ret0
no crash; cap≥needed → SIGSEGV. Boundary sharp (enc F_ONE 6→7; dec 7B-stream 0→1). NULL
src legal iff len0 (enc len0 → `ff` iff cap≥1; dec len0 → 0). NULL scratch ≡ explicit
byte-identical (5 equiv cells, fnv-equal). No NULL size-query exists. 456/456 crashes
SIGSEGV; src bytes immutable in ALL calls incl post-crash (0 `(DIFF)` globally).
M2 encode past-ret residue (fallback artifact): raw-fallback encodes write 3B (`0a 00 41`
= fo10 + 'A' — compressed-attempt header+literal left by raw overwrite) or 9B past ret,
deterministic, cap-respecting (exact-cap: zero past-cap bytes; red0 + guards never hit
globally). Compressed-wins + empty + ALL decodes: past-ret intact. Theory: attempt staged
in dst, fallback overwrites prefix, tail residue visible iff cap>ret.
M3 scratch OOB: undersize decode scratch = SILENT heap overflow + CORRECT output (worst
kind): 8K scratch on 32K-HUFFMAN stream → +2794B OOB (plaintext `mivdxkesh...` into
adjacent heap), ret/bytes exact (triple-fnv). 1K scratch on tiny block → safe+correct
(need fits). Rule: scratch must be ≥ queried size; undersize never crashes usefully.
M4 1+16 speculative match copy [INFERRED, 2 evidences]: error-path match writes 16B before
check fires: F3 (len2-token, C17 case) → 1+16 H's; F7 (dist0-token) → 'H'+16 zeros. Link:
`MshCopyFirst16` fast path. Cap-clamped (A1-41 cap100 red0) but NOT ds/check-clamped.
Needs GAP-04 ladder confirmation; contract impact: ret-0 dst holds up to 16B speculative
match bytes, not merely streamed prefix.
M5 raw streaming copy: copies min(ds,remaining) INCLUDING trailing bytes (A2-03: 6B incl
END `ff`), then rejects (ret0). ds0 → 0-copy reject. Trunc-cap exits need no END
(F9 ret100). Raw copy memmove-safe all directions (F9 triple-equal fnv).
M6 header-before-replay: C2/C3/C8/reserved-mode/C7 rejects leave dst UNTOUCHED (A2-01/02/
05/F2-sub1/F3-sub0, all C6-valid or causal). Replay/COUNT-exhaustion errors leave
streaming partials (A1-45/A1-71/A2-03/A2-18/A2-19/F3-sub1/F7).
M7 footer flags: hi-bits IGNORED (F2 byte-identical flip); reserved lit-mode REJECTED
(single-flip causal). OF-03 behavioral: ignore. S2.5.b behavioral: reject (count>0 case;
empty-substream reserved mode untested — U7b).
M8 overlap: dec copy safe (F9); framing decides: header/END clobber → ret0 + full streamed
prefix (F4-sub1/2); comp dst=src+1 → ret0 + prefix (A2-31). Enc: NEVER alias — single-comp
in-place identical (A2-33) but raw-fallback in-place SILENT-corrupts framing-valid stream
(F5/F10 match0). In-place = silent data loss.
M9 threads: 3600 ops (enc+dec+shared-dst-race) 9 runs alleq1 0 faults. Safe + deterministic.
M10 errno NEVER touched (3624/3624 non-crash 24301→24301; 0 exceptions). Errcodes 0-only
(A2-26 12/12 ret0; no SIZE_MAX anywhere). Encode undersize (1..10, E-10, E-100) ALL ret0 —
no encode trunc-cap (vs decode S4.5).
M11 sizes: dec 65536 all selectors; enc E00 323468 E01 1372044 E05 1388428 E09 8728460.
M12 tiny: PRNG single-raw always; TEXT split non-monotonic 57.8K..61.4K (no pure size-T;
content/budget interaction; GAP-07 owns model).
M13 crash census: E09-onebyte 0/100 (NULLscratch, explicit, E05, cap7, heapfrag, E01) + 0/5
ASLR-normal → crash-prob NOT reproduced host leg. All 456 crashes = predicted NULL-deref
SIGSEGV. Zeroing-mech: no src writes ever (M1) — watchpoint superseded.

## A3 record-only (NO probe by design)
ds0-ambiguity FUNDAMENTAL: dst[0]-on-error unobservable in isolation (any observation IS the
call). Spec NOTE: ports MUST treat ret-0 dst as garbage (now strengthened: holds up to 16B
speculative match bytes per M4, plus streaming prefixes per M5/M6 — never assume untouched).

## Port-API safety appendix (writer-ready)
- NULL: dstNULL legal ONLY with cap0 (ret0) — else SIGSEGV iff cap≥needed (M1). srcNULL
  legal iff len0. scratchNULL always legal (≡ explicit). No NULL size query; no errno.
- dst-on-0 = GARBAGE (M4/M5/M6): 0..16B speculative + streaming prefixes; A3 NOTE.
- scratch: EXACT-or-larger always; undersize = silent heap OOB + correct output (M3) —
  never probe, never undersize. Sizes M11.
- overlap: decode copy safe but framing may fail → ret0 (check ret). Encode: NEVER alias
  src/dst (silent corruption M8); in-place decode of aliased raw base OK (ranges disjoint).
- caps: exact-cap safe both directions; over-alloc harmless. Encode clobbers dst[ret..cap)
  on raw-fallback (M2 residue) — never rely on it. Decode leaves past-ret intact.
- threads: safe, deterministic (M9). errno: never touched; errors ONLY via ret0 + OOB size
  walk (S4.5.a). Empty: enc len0 → `ff` (cap≥1); dec len0 → 0.
- flags: ignore hi-bits on decode; reject reserved modes (M7). Errors: 0-only (M10).

## Unresolved (with owner)
U1 lldb no-ASLR arm: not run — moot (crash p=0 both configs; nothing to modulate). LANE.
U2 lldb store-trace on src: SUPERSEDED by 456 post-crash shared-mmap hashes (0 diffs). LANE.
U3 NULL-alloc internal malloc path: contract covered (equiv+sizes); trace = impl detail. —.
U4 F3/F7 check order (C13 vs C14 vs copy vs C17): needs PC attribution. GAP-04 H2/H3.
U5 fail-prefix internals (A1-40 tag-00 staging; `0f 40 0f 40`): encoder detail, no contract
  impact. —. U6 Pal-26.5-API / SIGBUS-x86 / 2nd build: single-leg host. GAP-03. U7 A2-04
  C13/C15/C16 precedence + empty-substream reserved modes: needs C6-valid multi-viol forge
  ladder. GAP-04 H2. U8 garbage 11 partial inputs class breakdown: data on disk
  (logs/A2-38.log sub-args), analysis deferred. LANE. U9 tiny content model. GAP-07 B5.

## Provenance
Inputs (ONLY): KICKOFF-CLEANROOM.md; docs/03 (1-1200, 3 windows); docs/02 (1-1001,
2 windows); docs/10 §10.2 ONE window 133-298; GAPTABLE.md (2 windows); own files.
Zero forbidden contacts. Predeck PREDECK.time 2026-09-17T04:00:30Z sha PREDECK.sha.
Harness gap12_probe.c (2 builds: main +F TAILDIFF/dretfnv/F1-F10; additive-only delta).
Logs: logs/A1-*.log A2-*.log F*.log + TRANSCRIPT.log (1.4M). No commits (lane rule).
