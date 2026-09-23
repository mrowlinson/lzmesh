# ENCNULL — NULL vs supplied scratch probe

Host: macOS 27.0 26A428 arm64, live `compression_encode/decode_buffer`. [MEASURED]
Method: own C harness `encnull_probe.c` (1 case/process, crash-safe), driver
`run_matrix.py`, analysis `analyze.py`, fresh-process re-decode `filedec.c`.
Guard: 8192B `0xCC` canary after every supplied scratch; `guard_changed` = bytes hit.
`changed` = scratch bytes differing from pre-fill after call. `M` = decode-verify
vs caller input (NULL scratch, fresh decode). `same/DIFF` = FNV64 vs NULL output.

Inputs (12, deterministic, generated in-harness):
i00 empty 0B; i01 1B "A"; i02 2B "AB"; i03 21B A-run; i04 22B A-run;
i05 128B AB-alternating; i06 1024B zeros; i07 4096B xorshift-PRNG seed 0x12345678;
i08 16384B sentence-repeat; i09 65536B period-16 A-P;
i10 262144B zeros-half + PRNG-half seed 0xDEADBEEF; i11 1MiB A-run.
Selectors: 0xE00 0xE01 0xE05 0xE09. Total 456 cases + 20 flaky reruns + 5 determinism.

## 0. Scratch-size queries [MEASURED]

| sel | enc_need | dec_need |
|---|---|---|
| 0xE00 | 323468 | 65536 |
| 0xE01 | 1372044 | 65536 |
| 0xE05 | 1388428 | 65536 |
| 0xE09 | 8728460 | 65536 |

dec_need 65536 all selectors = Apple 64KB doc figure. [MEASURED + APPLE-DOC agree]
enc_need grows with level: 0.3M / 1.37M / 1.39M / 8.7M.

## Q1. NULL vs explicit correct-size scratch [MEASURED]

48/48 encode combos: NULL == zero == 0xAA == 0x55, byte-identical (`cmp`),
return values equal. 12/12 decode combos (0xE05): NULL == zero == 0xAA identical.
Return lengths (same all 4 fills; rows i00..i11):
E00: 1,7,8,27,23,59,27,4102,9300,32925,138489,491
E01: 1,7,8,27,23,25,27,4102,78,49,131120,27
E05: 1,7,8,27,23,25,27,4102,79,49,131120,27
E09: 1,7,8,27,23,25,27,4102,79,49,131120,27
Decode rets = input lens exactly, 12/12, all 3 fills.
VERDICT: scratch optional; NULL ≡ correct-size supplied. No fill dependence.

## Q2. Wrong-size scratch [MEASURED]

Never returns 0 for undersized scratch in 192 undersized encode runs + 36 decode
runs: NO size validation anywhere. Per-case `half/double/onebyte/zeromalloc` as
`ret/M/rc/guard/vsNULL` (rc 0 unless noted; M vs caller input):

sE00 i00: 1/1/0/0/same | 1/same | 1/same/g0 | 1/same
sE00 i01..i04: same-pattern, rets 7,8,27,23; half g0; onebyte g7681; zm ok
sE00 i05: ret59; half g0; onebyte g7944; zm ok
sE00 i06: ret27; half g0; onebyte g7681/same; zm ret27/M0/same (src clobbered post-read; filedec file VALID, see below)
sE00 i07: ret4102; half g0; onebyte g8192/same; zm ret4102/M1/DIFF (src clobbered pre-read; raw block of corrupted input)
sE00 i08: ret9300; half g0; onebyte g7992; zm ok
sE00 i09: ret32925; half g0; onebyte g7960; zm ok
sE00 i10: ret138489; half g0; onebyte g8192; zm ok
sE00 i11: ret491; half g0; onebyte g7681; zm ok
sE01 i00..i06: rets 1,7,8,27,23,25,27; half g0; onebyte g0..7681; zm ok except i06 M0-artifact (same as E00)
sE01 i07: ret4102; half g8192/same (overflow, correct bytes, rc0); onebyte g8192/same; zm DIFF (same as E00)
sE01 i08: ret78; half g8192/same; onebyte g7992/same; zm ok
sE01 i09: ret49; half g8192/same; onebyte g7960/same; zm ok
sE01 i10: ret131120; half g8192/same; onebyte g8192/same; zm ok
sE01 i11: ret27; half g8192/same; onebyte g7681/same; zm ok
sE05: same shape as sE01 (rets 1,7,8,27,23,25,27,4102,79,49,131120,27);
half i07-i11 g8192 (i10 8191), bytes same, rc0; zm i06 M0-artifact, i07 DIFF
sE09 i00..i08: rets as E05; half g0 clean (working set < half 4364230);
onebyte g7681..8192, bytes same, rc0; zm ok except i06 M0-artifact, i07 DIFF
sE09 i09: half CRASH SIGSEGV 6/6; double ret49 g0 same; onebyte 3-outcome (below); zm CRASH SIGBUS 6/6
sE09 i10: half CRASH SIGSEGV 6/6; double ret131120 g0 same; onebyte 3-outcome; zm CRASH SIGBUS 6/6
sE09 i11: half CRASH SIGSEGV 6/6; double ret27 g0 same; onebyte ret27 g7681 same rc0 (no src clobber); zm CRASH SIGBUS 6/6

double: 48/48 identical bytes, guard 0/8192. Oversize harmless. VERDICT: safe.
half: fits→clean-correct (E00 12/12, max working 159904 < half 161734; E09 i00-i08);
overflow→correct-bytes + silent heap smash rc0 (E01/E05 i07-i11, guard 8192/8192);
overflow→SIGSEGV (E09 i09-i11, 6/6 over 2 runs). VERDICT: unsafe, no validation.
onebyte: small inputs correct + guard smash rc0. E09 i09/i10 flaky over 26 obs:
crash SIGBUS 3 (run-dependent), silent input-zeroing 21 (27B output = valid encoding
of 64KB/256KB ZEROS; fnv eb05052ea5b62325 / 9c735bed0a722325 EXACT vs computed
zero-hashes), correct bytes 2 (byte-equal NULL). VERDICT: unsafe; worst case is
silent valid-encoding-of-wrong-data, rc 0, self-consistent decode.
zeromalloc malloc(0): small inputs correct rc0. i06 x4sel: output CORRECT
(fresh-process filedec → true 1024-zeros, fnv 51d88627df287325), src clobbered
after read → in-process M=0 artifact. i07 x4sel deterministic 5/5: src clobbered
(8aec9173b03e2775) before/during read → 4102B raw block of corrupted input,
4079/4102 bytes differ from NULL, M=1 vs corrupted. E09 i09-i11 SIGBUS 6/6.
VERDICT: unsafe, no validation.

Decode wrong-size (0xE05, 12 inputs): half 12/12 correct guard 0 (working set max
16328 < half 32768); onebyte 12/12 correct rc0, guard 0..8127 (i10 8127, rest ≤60).
VERDICT: decode also unvalidated; survives by small working set, still overflows.

Cross-selector: 48/48 streams decode under same selector AND under 0xE05 (M=1 both).
Decode ignores level. [MEASURED]

## Q3. Scratch contents: dependence + clobber [MEASURED]

Dependence: none. 4 fills identical outputs 48/48 (Q1). Post-write head identical
across fills (e.g. i07 head 0808080808080909 for both AA and zero pre-fill;
i05/i08-i10 heads 0000… both): deterministic overwrite, no read-modify-write.
Clobber counts `aa_changed / usable` (guard 0/0 every correct-size + double case;
advertised sizes sufficient, zero overrun in 144 obs):
E00/323468: 0,8193,8195,8215,8216,8695,9222,16955,42314,72044,159904,70646
E01/1372044: 128,8449,8451,10243,10243,24593,139271,541241,1057243,1057150,1181750,1056775
E05/1388428: 16512,24833,24835,26627,26627,40977,155655,557622,1073629,1073534,1198081,1073159
E09/8728460: 16512,24833,24835,26627,26627,40977,155655,557622,2122205,8413566,8538113,8413191
Decode/65536 (aa): 0,0,0,0,3,9,7,0,61,28,16318,7 (raw blocks 0; i10 16318).
Notes: E00-empty writes 0 bytes; E01-empty 128; E05/E09-empty 16512 (level-dependent
init even for 1-byte `ff` output). E05/E09 counts identical i00-i07, diverge i08+.
VERDICT: scratch always clobbered (except trivial paths); contents never affect output.

## Inference (tagged, not measured)

[INFERRED+chain: identical outputs with/without caller buffer → NULL path must
allocate equivalent working memory internally; no allocator interposition done —
strength weak] NULL = internal malloc.
[INFERRED+chain: src_pre≠src_post ONLY in undersized modes + guard smash + SIGSEGV/
SIGBUS → overflow writes reach adjacent heap incl caller input buffer; allocator
adjacency not traced — strength moderate] OOB reach.
[INFERRED+chain: src wiped to EXACT zeros (hash-verified 64KB/256KB) before encode
read it → encoder zeroes large scratch regions early and the memset overruns;
zeroed-first-literal 0x00 blocks corroborate — strength moderate] zeroing overrun.

## Unresolved

1. NULL-path allocation mechanics (malloc size/heap vs stack) — no interposition.
2. Heap damage past 8KB guard in silent-survival cases — needs ASAN/MSan build.
3. Overflow write sequence/timing (read-vs-clobber order) — not traced.
4. i07-zm clobbered-src full anatomy (8aec9173b03e2775, zero head) — heap artifact.
5. Decode scratch byte layout per substream — outside role scope.
6. Single Apple build validated (27.0 26A428) — need second build per 03 R3.41.
7. onebyte-vs-half-vs-zm crash-probability mechanism — layout hypothesis, untested.

## Artifacts (this dir only)

encnull_probe.c, filedec.c, run_matrix.py, analyze.py, results.csv (456 evidence
lines), analysis.txt, out/*.bin (per-case bytes + flaky/determinism reruns).
