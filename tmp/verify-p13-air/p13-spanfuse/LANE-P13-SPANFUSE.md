# LANE-P13-SPANFUSE (p13-spanfuse; base 0199f229; PENDING)

STYLE: caveman. wall: black-box + own-source only.

## 0. verdicts (numbers first)

- GATES PASS (timing pending pack1 slot-done): V1 direct-fuse + V2 span-fuse,
  each FULL 91=91 NEW=0, holdout 3=3 NEW=0, fresh 9=9 NEW=0, unit 1074/0
  default + 1074/0 scalar (+pm-diff 100134-case sweep 0 mismatch).
  Oracle 24/24 IDENT sha 1e627ce5 both venues.

## 1. kills (inspection + bed)

- F1 cross-loop identical store: DEAD. span loop covers [span_lo,end) with
  span_lo = chal_win ? m : m+1 (enc.c:13152); win2 loop covers [ins,m-1]
  (first op --i from m, :12292). Ranges disjoint always => same-i co-store
  impossible. Bed (f1bed.py, 6 cells): cofire=0, spanw=918032 text-e09
  (matches p12 sp3 census 918036), win2w=0 text / 3320 mixed. Bed IDENT 6/6.
- F3 span heq CSE: MOOT. 3 of 4 heq sites gated by ho_f2/ho_f3/ho_tc, all
  default OFF (env-gated 0); only r5-joint heq live 1x. Nothing to CSE.
  Corroborated: p12 D5c bed kd/f3/ns/tc 0 all legs; V2 asm shows clang
  already reuses src-side 3B halves across joint heq.
- F4 query side: closed per memo (cited, not re-bedded).

## 2. live lead: F2 load fusion (asm-verified, Air)

- V1 direct-fuse (spanfuse commit 1): 3B+5B+7B @pos -> 1 ld64 + masks,
  tail stock. Asm: hot path 1 `ldr x27,[src,pos]` + ubfx/and; cold tail
  keeps ldrh/ldrb. fn 339 -> 373 instr (cold dup).
- V2 span-fuse (span-only): same @i for h3/c2/h2/h1 legs. i5_span inlined
  into catchup; hot loop: per-iter i+8 check + 1 ldr + masks.
- (gates + timing TBD)

## 3. gates (Air, oracle-gated 24/24 IDENT sha 1e627ce5, same as p12)

- Base side (shared, run once): per-shard 0/0/17/13/24/11/17/9 = 91 (matches
  p12 base exactly), holdout 3, fresh 9. ev2/ev3 (V1def/V2) carry copies.
- V1-scalar (port_cli relinked scalar after unit; superseded): FULL 91=91
  NEW=0 FIXED=0, holdout 3=3 NEW=0. ev-scalar/. Bonus signal only.
- V1-default (SHIPPED-CANDIDATE tree = V1 commit): FULL 91=91 NEW=0 FIXED=0
  (per-shard identical), holdout 3=3 NEW=0, fresh 9=9 NEW=0. ev2/.
- V2 span-only (tree = V2 commit): same 91=91 / 3=3 / 9=9 NEW=0. ev3/.
- Unit: V1 1074/0 + 1074/0 scalar; V2 1074/0 + 1074/0 scalar (46/46 bins,
  incl p11 6 + p3n1 36 alt-format; pm-diff 100134 cases 0 mismatch).
- batt.sh mid-run overwrite (mine) broke run-1 tail with EOF error AFTER all
  16 shards DONE: no data lost (rerun rig clean for ev2/ev3).

## 4. timing (Air, second slot after pack1 PARTIAL slot-done; cmp.py only)

- (TBD)

## 5. consumed / mailbox

- Consumed: HINT-P12-SPANFUSE (F1 bedded/killed, F2 pursued per-site,
  F3/F4 closed cited).
- (QUESTION status TBD; answers poll log TBD)

## 6. provenance

- Base 0199f229; V1 = direct-fuse; V2 = span-only (V1 in history).
- Air: base via git-archive md5-verified, trees port/ port-new/ port-bed/
  port-new2/ under /tmp/p13span; oracle_probe built on Air from
  port/tests/battery/oracle_probe.c.
