# streamrep — streaming replication of round-2 buffer fixes (R3-2) + >2GiB streaming 2x2 matrix (R3-7)

Base tip `085e180cb` (lanes/streamrep). Scratch harnesses (not committed):
`.../lane-scratch/streamrep/tmp-api-tmp/work/` (`streamrep.c` families,
`matrix7.c` Item-7 legs, `streamprobe.c` Apple enum probe, outputs
`out_*.txt`). No `port/src` changes in this lane: the audit found no
stale streaming copies to fix (evidence below). Changes: new committed
test `port/tests/unit/test_streamrep.c`, header/API doc clauses for the
>DS_MAX streaming total, this REPORT.

## 1. R3-2 per-fix replication audit

Buffer entry is `lzmesh_encode_dispatch` (routing: geometry detectors,
stitch, chunked driver, whole). Streaming entry is
`lzm_stream_encode_segment` (`port/src/lzmesh_enc.c:5927`): segment 0 via
`lzmesh_encode_whole`, later segments via primed `lzmesh_u37_build_xq`
(non-first chunk semantics, `mt_psrc = src - prime`). Streaming never
calls the dispatch/geometry/stitch drivers.

| Round-2 fix | Buffer site | Streaming site | Verdict |
|---|---|---|---|
| cls=8 verbatim-span verify (+cls=10 candidate) `8ed78d41d`, `7d0f5c2b6` | `lzmesh_mt_far_repeat` (`lzmesh_enc.c:4306`), called from `lzmesh_mt_geometry2` (`:4574`) ← dispatch | none (no geometry/dispatch call in streaming path) | ABSENT-BY-DESIGN: routing detector, no stale copy. Cross-segment repeats handled by full-window prime; within-segment parse verifies matches verbatim. |
| hex odd-stride de-alias `7638abef2` | `lzmesh_fixfib_small_alphabet` (`:636`), sole caller `lzmesh_u37_parse` gate (`:21963`) | same function via `lzmesh_u37_build` (primed builds evaluate on the virtual span `mt_psrc/mt_psize`) | SHARED (single definition/caller for both entries) |
| gcd-clause keep-best `4f000476d` | `stitch_gcdleg` in dispatch (`:4931`, set `:5037`, leg `:5270`); stitch callers only `:5277`/`:5294` | none (streaming never stitches) | ABSENT-BY-DESIGN: buffer MT routing leg; no stale copy. Streaming analog is the window knob. |
| h3_multi END accounting `e830d41ea` | `lzmesh_h3_multi` (`:31475`), guard before END write | same function (all `u37_build` emits, incl. primed/non-first) | SHARED (single definition; buffer-whole, chunked, stitch and streaming builds all emit through it) |

Cross-cutting replication proof (release build, FNV-1a64 of full outputs):
streaming at matched segment size is **byte-identical** to buffer
forced-chunked (`LZMESH_MT_CHUNK=<S>`) at the same chunk size —
gcd251-noisy@256KiB (`1844d70de7066510`), gcd1024-noisy@256KiB
(`f25b8c968bbc1cb9`), gcdpure@4MiB (`2afca9b3c2a4abc2`),
hexpat@256KiB (`dc20f6f572da5a8a`). Streaming segment builds therefore run
the exact fixed chunk code; residual size gaps vs Apple below are
chunking-inherent losses that buffer geometry routing avoids by going
whole/stitch (streaming has fixed segmentation + W by design; header
already documents may-exceed).

## 2. Regression families through the streaming API

Harness `streamrep` (release + ASan/UBSan, 63 cells): each cell encodes
via streaming at the stated W, roundtrips via `lzmesh_decode` (memcmp),
and compares vs Apple buffer encode (dlopen libcompression, sizes).
Parity assert (viol) = stream > Apple at W≥lag configs. Times: streaming
within ~1.5x of buffer on every cell (no time viols).

| Family | Cells | Result |
|---|---|---|
| cls=8 fake/true (8MiB, lag 4MiB+37, 32KiB donor, seeds 1-2, e05/e09) | 18 | TRUE: buffer route cls=8 (4/4), buffer 8365313 < forced-chunked 8388614; stream W32/W8 8358030/8358025 ≤ Apple (e05 8388614, e09 8365313). FAKE (32B verbatim chunks/256B, rest flipped): buffer cls=0 — does NOT fire cls=8 (also no cls=10 on these seeds; buffer == forced-chunked 8388614, the keep-best outcome bound); stream W32/W8 8385230/8385232 ≤ Apple (-3384). W=256KiB TRUE seed1 e05 8388769 (+155, documented window loss). Viol=0. |
| hex e09 (hexdump-C of 3MiB source, 15.5MB text) | 7 | rand: W32 7130559 ≤ Apple 7136932 (-6373; buffer 7096198), W8 7128220 ≤ Apple. W1MiB 7192637 (+55705; buffer forced-chunked-512KiB 7133308 — R2-6 streaming-prime tradeoff residual, non-parity W), W256KiB 7228995 (buffer chunked-256KiB 7229315, streaming better). pat: W32 **VIOL +3765** (33100 vs Apple 29335; buffer whole 29309; buffer chunked-4MiB 43183 — streaming beats equivalent chunking, loses only the whole-stream template arm). Stride replica (python, harness-exact generators): every segment at W∈{32MiB,1MiB,256KiB} probes 9 distinct bytes → small-alphabet gate correctly OFF in all primed segments (de-alias shared code effective on virtual spans). |
| gcd synthetics (noisy tiles per251/per1024, 8MiB; buffer route cls=2 confirmed) | 7 | Noisy W32 ≤ Apple all (per251 e01 131612 ≤ 157994, e05 131612 ≤ 135929; per1024 e01 127396 ≤ 161011, e05 127396 ≤ 128287; buffer gcd-leg 134734/132306/128016/127399). W256KiB equals buffer forced-chunked-256KiB byte-for-byte (951058 / 435470). Pure per251 W32 **VIOL +32** (316 vs Apple 284; byte-identical to buffer chunked-4MiB 316; per-segment non-template framing class). |
| h3_multi reproducer (encfuzz2 cell regenerated byte-exact, seedbase 16; variants 17/18) | 4 | Roundtrip exact through streaming at W=256KiB (199805; +66641 is the documented >W lag loss of the 8MiB-lag block copies) and W32MiB (132236 ≤ Apple 133164). ASan/UBSan clean on all seeds (the fo+11 END overflow class cannot recur: shared guarded `lzmesh_h3_multi`). |
| NEW history-roll straddle (W=256KiB/1MiB, donor 4KiB crossing roll drop boundary G-W-k and segment starts, k∈{1,17,251,2048,4095}, all levels) | 27 | All roundtrips byte-exact (release + ASan): no false-accept (a wrong-prime match would corrupt decode). k=4095 cells gain ~-3955 vs Apple (retained suffix taken correctly); k=1/17 +75 (donor dropped beyond window, framing class). Sizes vs Apple -3958..+1318 at min W (segmentation class, §1). Viol=0 on the load-bearing assert (exact bytes). |

Streaming-vs-buffer byte diffs (enumerated): stream bytes differ from
dispatch-routed buffer bytes on 63/63 harness cells (segmentation and/or
routing; sizes+FNV in harness logs). The equality class that matters —
streaming vs buffer forced-chunked at matched chunk size — is
byte-identical (4/4 spot checks above; sizes also match at every
256KiB-config cell: gcd 951058/435470, hexpat 1738820, hexrand
7228995 vs 7229315 within 320B where prime sampling differs).

Strict parity-W viols (stream > Apple): 2 cells, both
segmentation-inherent with chunked-equivalence evidence (hexpat +3765,
gcdpure +32). Neither is a stale-copy replication defect; no code fix
applies (fixing them means whole-stream template routing inside a
fixed-segmentation encoder). Recorded as residuals; committed test pins
the replication bounds actually owned by streaming (rt, ≤Apple where
parity expected, ≤/== buffer forced-chunked where chunking-inherent).

## 3. R3-7 >2GiB streaming matrix

Apple streaming LZMesh is unavailable via the public API — evidence:
(1) SDK `compression.h`: `COMPRESSION_LZMESH = 0xE05 // buffer API only`;
the four LZMESH selector values (0xE00/E01/E05/E09) appear only as buffer
algorithms. (2) Runtime probe (`streamprobe`, SDK header + libcompression):
`compression_stream_init` returns ERROR (-1) for 0xE00/E01/E05/E09 in both
ENCODE and DECODE (8/8); LZ4/LZMA controls init OK and process (probe
valid). No codec substitution was made. Ours has no streaming decoder by
design (decode is buffer-only). The runnable matrix is therefore:
ours-stream-enc → {ours, Apple} buffer-dec, and Apple-buffer-enc →
ours-buffer-dec.

Leg B — 3GiB zeros + 1MiB random tail, W=32MiB (procedural feed):

| Level | Stream out | Enc time | decoded_size | Ours dec full (cap=total) | Ours dec prefix (cap=DS_MAX) | Apple dec full | Apple dec prefix (control) |
|---|---|---|---|---|---|---|---|
| E01 | 1,069,317 | 12.2s | 3,222,274,048 exact | 0, dst untouched | 2,147,483,647 all-zero | 0 (immediate refuse) | 2,147,483,647 all-zero |
| E05 | 1,069,317 | 11.8s | exact | 0 untouched | exact prefix | 0 refuse | exact prefix |
| E09 | 1,069,317 | 11.7s | exact | 0 untouched | exact prefix | 0 refuse | exact prefix |

Leg B2 — DS_MAX+1 zeros (E05): out 13,824; decoded_size 2,147,483,648
exact; ours decode refuses (0, untouched).

Leg C — 1.5GiB sparse-distance (≤DS_MAX; donor copies at lag 16MiB,
~700MiB, ~1.5GiB): E05 ours-stream 1,098,721 → ours-dec exact, Apple-dec
exact (interop ✓); Apple-enc 565,606 → ours-dec exact; ours-buffer-enc
566,274. E09 ours-stream 1,098,807 → both decoders exact; Apple-enc
566,333 → ours-dec exact; ours-buffer-enc 566,382.

Verdict: no asymmetry at ≤2GiB (ours→Apple streaming interop works;
must-fix not triggered). Above DS_MAX both buffer decoders refuse a
one-call decode of the total (mirrored entry gate; Apple prefix control
proves the stream bytes are valid and the refusal is the total-size
gate), while streaming encode itself is unbounded and
`lzmesh_decoded_size` reports the total. Behavior pinned in committed
test `t_dsmax_stream` (DS_MAX+1MiB zeros: encode ok, decoded_size
exact, decode refuse untouched) and documented in `lzmesh.h` streaming
section + `port/docs/API.md` ("not buffer-decodable in one call above
0x7FFFFFFF by either decoder" clauses added this lane).

## 4. Gates

- Census-subset plen vs tip (`scaling/plen.c`, `scaling/gen_subset.py`
  corpus, 15 files × 4 levels): **identical 68/68** (no src changes).
- `make test` (root): **ROOT-TEST-GREEN** (2m34s), incl. new
  `test_streamrep` 85 pass / 0 fail (12s standalone).
- ASan/UBSan (`-fsanitize=address,undefined -fno-sanitize-recover=all`):
  harness all 63 cells clean (stderr empty; sizes/FNV identical to
  release); `test_streamrep` under ASan 85/0 clean (24.7s, incl. the
  DS_MAX+1MiB lying-cap refuse path).
