# LANE-P15-PACK (p15-pack; base 2bcd907d; SHIP P1+P2+P5)

STYLE: caveman. wall: black-box + own-source only. FIRST Air timing slot.

## 0. verdicts (numbers first)

- SHIP P-pack (P1 lastL fusion + P2a memset x3 + P2b memmove x2 + P5
  u35_put word-RMW): n=70 1 SEP faster (text-enc L1 +2.7%:
  49.25 -> 50.58, bands 48.49-49.64 vs 49.82-50.97 disjoint), 23
  OVERLAP, 0 slower. Gap cell (was Apple +4.8%).
- Gates: FULL 57904 base=91/new=91 NEW=0 FIXED=0 (row-level),
  holdout 3008 3=3 NEW=0, fresh 2000-2003 3008 9=9 NEW=0, units
  1076/0 x4 (base+new, default+scalar), smoke 12/12 + 99 small
  fail=0, oracle 24/24 x-venue+P14 IDENT (sha 1e627ce5).
- Bed ceilings (Air, bed==ship 6/6 IDENT, repro EXACT): lastL walk
  18-79KB/enc (P1), payload-zero 20-82KB/enc (P2a), raw-copy 0-12KB
  (P2b), suffix 5-34K takes/enc sb<=14 (P5). g1_emit 0 calls bench.
- BUG caught by gate: P1 v1 wiped by lastL[k]=0 init (pos-check sat
  AFTER emit) -> 66 NEW + 10 FIXED, all 1-pad-byte alphabet diffs.
  Bisected locally (nop1==BASE; s02-n1025 e05 @747 0x90 vs 0x00).
  Fix P1c: init relocated before emit (both twins). Re-gate 0 NEW.
- KILLS/PARKS/HANDOFFS: P3 dbits-from-bitc PARKED (circular: mode-2
  cost-check needs data_bits before bitc exists); g1_emit + h3_multi
  suffix bit-loops UNTOUCHED (0 calls bench, cite bed); W10
  lengths-hist 0 mass gap cells (absent top-25; close corroborates
  W10 0); want-chain (u27 2-5% + h6 4-5% = ~10% e01 post-S1) HANDED
  to parse (contradicts S2 <=6% pre-S1 park datum; close
  corroborates 10%e01-only). s3/rank/sorts untouched (P13/P14 kills
  respected, no re-bed).
- Timing: slot1 smoke rc=0 2/2 PASS + SINGLE n=70 (RUNS=10 REPS=7)
  20/20 PASS, 0 refusals, load 1.62-1.65, pin taskpolicy-t0l0 both
  sides. cmp.py only. Local cmp + cmp-batt repros EXACT.

## 1. fresh profile (Air, post-S1 base, sample 18s/cell, ~54k samples)

- Pack-side (h3_huf_block tot% enc): e01 tx/mx 16.3/22.3, e05
  11.6/15.9, e09 5.0/7.2. Inside: u35_acc_put 1.0-4.1, u35_put
  0.3-2.5 (SOLE call site = h3 suffix loop), g1_build self ~2-6
  (s3+rank closed/held), huf-block self (bitc/misc) 1.0-4.4.
- Parse-side (not mine): parse-self 21-36, s2/slot/k2/i5 per level,
  h3_split 2-11, probe 1-7. Want-chain outside u37_build ~10% e01
  (u27_layout 4.9/4.4 + h6_fresh6 5.3/4.3; build tot 88.8/89.9).
- Raw: prof/*.sample + prof/parsed.txt + run_prof.sh + prof_harness.c.

## 2. beds (Air; rig: bed_p15_pack.py; counts only)

| cell | h3 | m2streams | m2n B | lastLn B | zero B | rawn B | suf takes | sufb b | sufmax |
|---|---|---|---|---|---|---|---|---|---|
| tx-e01 | 10 | 40 | 158368 | 79184 | 82079 | 0 | 34524 | 280171 | 14 |
| tx-e05 | 10 | 32 | 141086 | 70543 | 79546 | 4 | 32266 | 278283 | 14 |
| tx-e09 | 10 | 32 | 139778 | 69889 | 79010 | 4 | 31839 | 277611 | 14 |
| mx-e01 | 6 | 22 | 64800 | 32400 | 33166 | 926 | 5137 | 42718 | 13 |
| mx-e05 | 6 | 18 | 37028 | 18514 | 20624 | 12087 | 5864 | 47224 | 13 |
| mx-e09 | 6 | 20 | 59146 | 29573 | 31730 | 889 | 5742 | 46669 | 13 |

- g1=0, suf_g1=0, suf_h3m=0 all cells (single/RAW paths cold bench).
- lastLn = m2n/2: measure calls run bitc but skip emit (dst==NULL).
- bed==ship bytes 6/6 IDENT; bed.txt re-run counters EXACT.
- Pre-gate (local, correctness-only): base-vs-new differential over
  all alphabet/sparse/pox inputs, seeds 0-76+1000+2000, x4 selectors:
  26756 cells 0 diffs (diff-sweep.py; Air FULL is gate of record).

## 3. implementation (commits 98de068f + 69e7d9cb; +41/-40, 1 file)

- P1: lastL store fused into vals-emit loop (twins x2); separate
  lastL walk deleted (x2); lastL[k]=0 init relocated pos-check ->
  lane-init loop (P1c fix; no lastL read between lane-init and pads
  in either twin). Same stores, same (s,i) order.
- P2a: payload-zero byte-loop -> memset (twins x2 + h3_multi RAW x1).
- P2b: raw-copy byte-loop -> memmove (twins x2; memmove not memcpy:
  byte-loop == memmove under any aliasing, one-word proof).
- P5: u35_put per-byte loop -> masked 64-bit RMW (sole caller h3
  suffix; v-bits confined [sh,sh+n); overrun bytes OR 0; unaligned
  via memcpy; n==0 no-op + n>32 two-put preserve contract).
- impl_p15_pack.py reproduces shipped enc.c byte-EXACT from base.

## 4. gates (Air, oracle-gated 24/24 IDENT sha 1e627ce5)

- Buggy v1 (98de068f): FULL 145 vs 91 (NEW 66, FIXED 10), hold 5 vs 3,
  fresh 9 vs 9 (NEW 2 FIXED 2). batt-new.log kept as caught-bug ev.
- Fixed (69e7d9cb): FULL 91=91 NEW=0 FIXED=0 (per-shard
  0/0/17/13/24/11/17/9 = base), hold 3=3, fresh 9=9 (cmp-batt.py).
- Units 1076/0 x4 rc=0 (unit-pack.sh, AFTER batteries; port_cli +
  bench rebuilt default after scalar, RT-OK via smoke2).
- Smoke: 12/12 IDENT + 99 small 0 diff, fail=0 (smoke2.log).
- Local repros over pulled ev/TSVs: cmp-batt TOTAL 0/0 EXACT.

## 5. timing (Air slot1 23:43; cmp.py only)

- Smoke (RUNS=1 REPS=2 A/B): rc=0, 2/2 gate PASS, exit=0 rows=48.
- n=70 (RUNS=10 REPS=7): 20/20 gate PASS, 0 refusals, exit=0 x20,
  load 1.62-1.65, pin taskpolicy-t0l0 both sides, bz idle 0.0%,
  0 batt/build procs (slot announced ACTIVE in PARTIAL; close
  DONE/RELEASED; parse 2nd idle).
- cmp-n70.txt: 1 SEP faster (text-enc L1 +2.7%) / 23 OVERLAP /
  0 slower. No suspect-run flags. Closest OVERLAPs: text-L5 +2.1%,
  text-L9 +1.4%, mixed-L1 +1.3% (medians, unclaimed).
- Local cmp.py repro over pulled TSVs: EXACT (modulo 2 header lines).

## 6. consumed / mailbox

- Consumed: HINT-P13-PACK2 (B2a/B2b-HOLD + B2c/B4/H2-kill boundaries
  respected), HINT-P14-STRUCT (S3 parks + store-side CLOSED),
  HINT-P15-TRIAGE (pack scope + E1-moot + close routes),
  HINT-P15-FIXPT surface (pack NO-TOUCH line), PARTIAL-p15-close
  (W10-0 + S2-10%e01 corroboration).
- ANSWER-p14-struct-1 (P0 predicate): parse-side, routes to
  p15-parse SECOND slot -> why-none for pack (territory boundary).
- Filed: 0 QUESTIONs (nothing abandoned; every kill data-driven;
  memo lane closed 22:25). Polled answers/ at open/bed/impl/gate/
  slot/final; no p15 Q needed me.
- Claim filed 22:12 (oldest, FIRST slot), removed at close. No push.
  Air checkout ed9443a8 clean before+after, never switched; base via
  git-archive md5 5b86e807, new dbcb5f1e; /tmp/p15pack* removed.

## 7. provenance

- Base 2bcd907d; branch lanes/p15-pack; code 98de068f + fix 69e7d9cb.
- Air: /tmp/p15pack/{port,port-new,port-bed,oracle_probe,prof_harness,
  bed_cli,ev,ab-smoke,ab-n70,...} (removed at close).
- This dir: LANE + batt.sh/jobs-*/cmp-batt.py + oraclegate.py +
  oracle-*.pinned + smoke.sh + bed_p15_pack.py + impl_p15_pack.py +
  diff-sweep.py + run_prof.sh + prof_harness.c + prof/ + slot.sh +
  unit-pack.sh + batt-*.log + smoke*.log + build-new.log +
  unit-*.log x4 + bed.txt + ev/ + ab-smoke/ + ab-n70/ + cmp-n70.txt.
