# APIFUZZ-R2 — STAGE-6 API/ABI re-fuzz on round4 build (M1 full-only + u6b/u6h dec + u10/u11 enc)

## Verdict: GREEN on contract, M1 full-only boundary PASS

1158 keys, 2316 worker procs (child-proc per case). Port crashed 0,
hung 0, smashed dst canary 0, mutated src 0, touched errno 0,
nondeterministic 0. All 311 raw DIVERGE root-caused: 289 M1
bare-reject boundary-correct + 17 known-functional (full-id raw-vs-comp)
+ 3 Apple-UB (bare lvl -1 trap range) + 2 port-more-capable (reclass
PORT-ONLY-OK). No new port defect.

## Counts

| battery | keys | MATCH | FAIL-CLOSED-OK | PORT-ONLY-OK | DIVERGE (raw) |
|---|---|---|---|---|---|
| B1 null-gates | 189 | 80 | 102 | 4 | 3 bare-reject |
| B2 caps/trunc | 480 | 310 | 0 | 0 | 170 bare-reject |
| B3 alias/overlap | 70 | 16 | 0 | 0 (+2 reclass) | 54 (52 bare-reject + 2 port-capable) |
| B4 garbage/levels | 111 | 109 | 0 | 0 | 2 apple-UB |
| B5 align/scratch | 78 | 26 | 8 | 0 | 44 bare-reject |
| B6 det/past/walker | 82 | 9 | 0 | 57 | 16 bare-reject |
| B7 threads | 2 | 2 | 0 | 0 | 0 |
| B8 scratch sizes | 14 | 9 | 0 | 0 | 4 bare-reject + 1 apple-UB |
| B9 full-id matrix (NEW) | 132 | 106 | 9 | 0 | 17 known-func |
| total | 1158 | 667 | 119 | 61 (+2) | 311 (289 + 17 + 3 + 2) |

Zero-class: PORT-CRASH 0, PORT-OOB 0 (dstcan 1 every case),
PORT-ERRNO 0 (5->5 held), PORT-SRCMUT 0 (src suffix only 0/-1),
PORT-NONDET 0 (D_DET/D_PAST MATCH, hammer 2x3600 mism 0), TIMEOUT 0.
Apple crashed 119 (B1 102 NULL-gate SIGSEGV + B5 8 tiny-scratch SIGKILL
+ B9 9 full-id NULL-gate SIGSEGV) — all caller-bug traps, port ret0.

## Boundary verdict: M1 full-only PASS

B9 27-id matrix x3 (E_ID len1/len4 + S_ID = 81 keys):
- bare 0,1,2,3,4,5,6,7,8,9,10,100,1000: 39/39 MATCH, both ret0. Reject OK.
- valid full 0xE00/0xE01/0xE05/0xE09: enc-1B MATCH (both 7, EQ bytes),
  enc-1K known-func D (port 1030 raw vs apple 628/81 comp),
  scratch 4/4 MATCH (323468/1372044/1388428/8728460).
- near-miss full 3586/3588/3592/3599: 12/12 MATCH, both ret0. Reject OK.
- wide 65536/7685/1052165/2147487237: 12/12 MATCH, both ret0. Reject OK.
- neg full-id -1/INT_MIN/INT_MAX: 9/9 MATCH, both ret0. Reject OK.
  (distinct from bare lvl -1 = alg 0xDFF trap range, still apple-UB.)
B9 48 full-id edge keys: M1 gate preserved under full ids —
E_ND_CAP_F 3585 len1: cap 0/1/5/6 MATCH ret0, cap >=7 FAIL-CLOSED
(Apple SIGSEGV, port ret0, same 6-ok/7-trap boundary as R1 bare);
E_NS_LEN_F len0 MATCH ret1 (srcNULL-legal-iff-len0 holds), len>=1
FAIL-CLOSED. E_CAP_F/E_EXTRA_F/E_INPLACE_F/E_OVL_F: MATCH on trunc,
known-func D (1030 vs 81) on full output only.

## Contract matrix vs R1

- M1 NULL-gate: boundaries unchanged (enc 6-ok/7-trap len1,
  dec cap>=1). Full-id gates added, same shape. Port ret0 no crash
  on all 119 Apple-trap keys.
- Truncation: B2 decode-side MATCH 310 (port decodes Apple streams now);
  encode side vacuous-bare (port 0). No prefix violations observed.
- M8 alias: encode in-place/overlap bare → port reject (was corrupt-raw
  in R1). Decode overlap: D_OVL-104 ±64 NEW — port 1024 EQ (copy-safe
  on COMPRESSED streams) vs Apple 0 fail-closed. Port more capable,
  correct bytes; reclass PORT-ONLY-OK, no finding. D_OVL-104 ±7/0 MATCH 0.
- M3 scratch: R1 Apple worst-kind (1024 B OOB64) still apple-side only;
  port scratch unused (oob 0 all sizes). B5 8 tiny-scratch SIGKILL keys
  now FAIL-CLOSED-OK (port bare-reject, no touch).
- M2/Q24 residue: E_DET bare vacated (16 D all port-0); D_DET/D_PAST
  9/9 MATCH incl sid104 (compressed det + past-ret parity NEW).
- M9 threads: hammer 2x3600 ops mism 0/0 both targets. Same.
- Walker (port-only): 57/57 same as R1.
- Scratch sizes: valid-full 4/4 MATCH Apple; bare 4 now D (port 0 vs
  apple table) — boundary-correct, was MATCH in R1.

## Repros (from tmp/apifuzz/round2/)

- Worker: `cc -O2 -std=c11 -Wall -Wextra -Ibuild/include
  -o af_worker_r2 af_worker.c build/liblzmesh.a`
- Any battery: `python3 apifuzz.py B1` (B1..B9); logs in logs/Bn.log
- Bare reject: `./af_worker_r2 port E_ID 5 4` (ret0) vs R1 worker ret38.
- Full-id raw-vs-comp: `./af_worker_r2 port E_ID 3585 4` (1030) vs
  `./af_worker_r2 apple E_ID 3585 4` (81).
- Port-capable overlap: `./af_worker_r2 port D_OVL 104 64` (1024 EQ) vs
  `./af_worker_r2 apple D_OVL 104 64` (ret0).
- Full-id M1 gate: `./af_worker_r2 apple E_ND_CAP_F 3585 1 6` (ok) vs
  `... 7` (SIGSEGV); port both ret0.

## Delta vs round1 (1026 keys, 1991 procs)

- Keys +132 (B9 new). Procs 1991 -> 2316 (+325).
- MATCH 702 -> 667 (-35): bare-enc MATCH converted to boundary-D
  (expected under full-only); decode MATCH up (B4 102->109, B6 det 9 incl
  compressed parity).
- FAIL-CLOSED-OK 102 -> 119 (+17): B5 8 crash-keys (was apple-UB-crash D)
  + B9 9 full-id gates.
- PORT-ONLY-OK 61 -> 63 effective (+2 B3 reclass).
- DIVERGE 161 -> 311 raw: R1 150 known-func (bare raw-vs-comp) vacated
  into 289 bare-reject boundary-correct; 17 new known-func (full-id
  raw-vs-comp only); apple-UB 11 -> 3 (B5 8 -> FAIL-CLOSED; B4 2 + B8 1
  bare-lvl--1 remain); +2 port-capable.
- R1 limit #6 CLOSED: compressed-stream decode cases live —
  D_CAP/D_OVL/D_PAST/D_DET-104 exercise port decode, B4 garbage/flip/trunc
  now MATCH (u6b+u6h parity). R1 limit #7 (port_cli dec-no-selector quirk)
  untouched, CLI not API lane.
- Zero-class holds both rounds. No regressions.

## Unresolved / limitations

1. Same as R1 #1-5 (footer hi-bits, 0xd00 trap range, SIGKILL mechanism,
   E_OVL -7 UB, UNAL dst-canary) — unchanged, out of lane.
2. Bare-level encode behavior now unobservable on port (reject-all);
   raw-vs-comp encode comparison lives only on full ids (B9).
3. B1 E_NS_LEN bare len0: port rejects (0) where Apple returns 1 (0xff).
   Stricter-than-oracle on legal-ish input; intended by full-only,
   flagged for spec (SPECFINAL M1) not as defect.
4. Sibling rebuild race seen mid-run (lib md5 b5bd31d6 -> 5b35394a);
   R2 built in round2/build/ copy, frozen md5s pinned (see below).

## Build state

- Port: round4 merge (M1-revert full-only + u6b/u6h dec + u10/u11 enc).
  `make all` in round2/build/ exit 0, zero warnings. Live lib md5
  5b35394a29cfd7482cce7995ffbec941 == frozen prebuild (stable at end);
  port_cli 4d477d98 both. frozen/liblzmesh.a.r2 built from copied
  sources (dec 739622b9, enc 38e5e7d4, cli 47fdb62a md5-match live tree
  at copy time). Worker af_worker_r2 vs r2 lib.
- Harness: round2/af_worker.c (G_fullid direct-id flag, LEVELS->full,
  8 new _F/_ID cases) + round2/apifuzz.py (LOGDIR round2/logs, B9 132
  keys). R1 files untouched.
