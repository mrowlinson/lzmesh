# APIFUZZ — STAGE-6 API/ABI contract fuzz verdict

## Verdict: GREEN on contract (0 port crash/OOB/errno/srcmut/nondet)

1026 keys, 1991 worker procs (child-proc per case, 25 s timeout,
150 s hammer). Port crashed 0, hung 0, smashed dst canary 0,
mutated src 0, touched errno 0, nondeterministic 0. All 161
ret-diverges root-caused: 150 known-functional (port raw-only
encoder/decoder vs Apple compressing oracle) + 11 Apple-UB
(caller-violating inputs where Apple traps/returns junk and
port fails closed). No new port defect.

## Counts

| battery | keys | MATCH | FAIL-CLOSED-OK | PORT-ONLY-OK | DIVERGE |
|---|---|---|---|---|---|
| B1 null-gates | 189 | 83 | 102 | 4 | 0 |
| B2 caps/trunc | 480 | 414 | 0 | 0 | 66 known-func |
| B3 alias/overlap | 70 | 48 | 0 | 0 | 22 known-func |
| B4 garbage/levels | 111 | 102 | 0 | 0 | 7 known-func + 2 apple-UB |
| B5 align/scratch | 78 | 25 | 0 | 0 | 45 known-func + 8 apple-UB-crash |
| B6 det/past/walker | 82 | 15 | 0 | 57 | 10 known-func |
| B7 threads | 2 | 2 | 0 | 0 | 0 |
| B8 scratch sizes | 14 | 13 | 0 | 0 | 1 apple-UB |
| total | 1026 | 702 | 102 | 61 | 161 |

Zero-class check: PORT-CRASH 0, PORT-OOB 0, PORT-ERRNO 0,
PORT-SRCMUT 0, PORT-NONDET 0, TIMEOUT 0 (either target).

## Contract matrix vs Appendix C

- M1 NULL-gate: Apple crash boundaries reproduced exactly —
  enc cap>=needed (empty: >=1; 1B input: 6->7; 7B: 8 ok/16 trap;
  1K: 40 ok/1030 trap; level-independent), dec cap>=1 all
  streams. srcNULL legal iff len0 both targets (enc ret1 =
  0xff byte; dec ret0). Port: ret0 + no crash on every
  NULL-violation (102 FAIL-CLOSED-OK, Q11 satisfied).
- Truncation: undersized decode cap returns exactly cap with
  correct prefix, no error — port 64 TRUNC-OK + 46 EQ, apple
  80 TRUNC-OK + 52 EQ, 0 prefix violations. Exact-cap safe
  both dirs (E_EXTRA 28/28 EQ both targets).
- M8 alias: NEVER-alias confirmed. Encode in-place/overlap
  corrupts raw paths on BOTH targets; Apple single-comp
  in-place IDENTICAL (reproduces F5/F10 line); port raw-only
  always corrupts in place. Decode overlap copy-safe on raw
  streams (D_OVL sid14 7/7 EQ both); Apple fails closed
  (ret0) decoding COMPRESSED streams into overlapping
  buffers — "framing may fail, check ret" reproduced.
- M3 scratch: undersize = caller bug, both survive-or-trap
  lawfully. Apple: 1/16 B enc scratch -> instant SIGKILL;
  1024 B -> correct bytes + 64 guard bytes smashed (silent
  OOB + correct output, worst kind, reproduced); req-1/half
  -> correct, no OOB. Decode: raw streams need ~0 scratch
  both targets; compressed + 1 B scratch -> correct + 5 B
  OOB on Apple. Port: scratch effectively unused (oob 0 at
  every size, correct bytes) — robust, no finding.
- M2/Q24 residue: informational only. Apple enc clobbers
  0/5/8 past-ret bytes, deterministic (resdet 1/1 all 32
  runs). Port clobbers 0 always. Decode past-ret: 0/0 both.
- M9 threads: 8x450 = 3600 ops, per-thread scratch AND
  NULL-scratch variants, port + Apple: mism 0/0/0/0.
- Errno: preset EIO preserved on every call, both targets,
  success and ret0 paths. Src bytes: 0 diffs globally.
- Walker (port-only): 35/35 valid-frame sizes EQ incl
  Apple-compressed streams; 10/10 garbage R0; 11/11 trunc
  R0 (+1 full-stream clamp 1024, correct); NULL any-len
  ret0 no crash.
- Scratch sizes: 65536 + all 4 enc sizes MATCH Apple
  (323468/1372044/1388428/8728460). Garbage levels: port 0;
  Apple 0 except lvl -1 (alg 0xDFF, trap range) -> bogus
  10907568 (scratch) / junk 108/17-byte encodings.

## Repros (from tmp/apifuzz/)

- Rebuild worker: `cc -O2 -std=c11 -Wall -Wextra
  -I../portrepo/include -o af_worker af_worker.c
  ../portrepo/liblzmesh.a`
- Any battery: `python3 apifuzz.py B1` (B1..B8); logs in
  logs/Bn.log + logs/Bn.summary.txt
- M1 enc boundary: `./af_worker apple E_ND_CAP 1 1 6` (ok)
  vs `... 7` (SIGSEGV); port: both ret0.
- M1 dec boundary: `./af_worker apple D_ND_CAP 1 0` (ret0)
  vs `... 1` (SIGSEGV); port: both ret0.
- M3 worst-kind: `./af_worker apple E_TSCR 1 4 1024`
  (oob64, ret81); SIGKILL: `./af_worker apple E_TSCR 1 4 1`.
- Single-comp in-place: `./af_worker apple E_INPLACE 1 4`
  (EQ) vs `./af_worker port E_INPLACE 1 4` (DIFF, raw).
- Hammer: `./af_worker port T_HAMMER 0` (3600 ops mism0).

## Unresolved / limitations

1. "Ignore footer hi-bits" unprobed: last-byte flips hit the
   0xff end marker (both strict, MATCH). Footer field not
   isolable black-box; needs framing map (out of lane).
2. Apple 0xd00-0xdff trap range not isolated: enc returns
   junk sizes, scratch query bogus, sweep saw SIGSEGV in
   the E/D chain (decode-side suspected). Not LZMESH ids;
   out of scope.
3. Apple tiny-scratch SIGKILL mechanism unprobed (instant
   signal 9, ~6 ms; no crash-report read per lane rules).
4. E_OVL -7 on 32 B input: both ret38, port bytes clean,
   Apple bytes corrupt. UB input, no contract winner.
5. UNAL dst-canary unchecked (dstcan hardcoded; geometry
   bounds-checked by construction, not canary-verified).
6. Compressed-stream decode cases vacuous for port (ret0
   always): D_OVL-104 / D_CAP-104 / D_PAST-104 EQ/MATCH on
   zeros. Re-run when port decodes compressed blocks.
7. `port_cli dec` without selector arg silently emits
   nothing, exit 0 (CLI quirk, not API contract).

## Oracle + build state

- Oracle: Apple libcompression via dlopen (public
  compression_*_buffer only). SDK lacks COMPRESSION_LZMESH;
  found by black-box alg sweep 0x000-0xFFF (logs/
  sweep_full.txt): LZMESH = 0xE00/0xE01/0xE05/0xE09 for
  levels 0/1/5/9 (dec scratch 65536, empty enc -> 1x 0xff).
  Cross-validated (logs/xcheck.txt): scratch 5/5 MATCH,
  52/72 byte-MATCH (20 diffs = Apple compresses, port raw),
  Apple decodes all port streams, port walker sizes all
  Apple streams.
- Port build: `make all` clean rebuild 04:28, Apple clang
  21.0.0, liblzmesh.a md5 9870b740 (backup pre-rebuild
  131ca165 differs by ar mtime metadata only; port_cli md5
  identical 9cc6c80e -> same code). macOS 27.0 26A428.
- Harness files: af_worker.c (single-case worker),
  apifuzz.py (driver), oracle_probe.c, alg_sweep.c,
  xcheck.c (+ binaries, logs/Bn.log, logs/sweep_full.txt,
  logs/xcheck.txt). Three harnes
...[truncated 190 chars]