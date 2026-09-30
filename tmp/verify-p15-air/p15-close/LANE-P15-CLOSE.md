# LANE-P15-CLOSE (p15-close; base 2bcd907d; DONE NO-SHIP, 11 beds)

STYLE: caveman. wall: black-box + own-source only. slot3 RELEASED (no timing).

## 0. verdicts (numbers first)

- NO-SHIP. 11 beds, 0 implements: 6 KILL + 3 PARK + 2 ROUTE. All below
  >=10%-ceiling structural bar or owned elsewhere. Leg2: 11 closes.
- KILL: E1 (est 0 calls/6), W7 (owned 1/enc), W10 (lengths 0 gap cells),
  TC (0 calls default), W9-walk (0 probes, default-OFF), flood/span fuse
  (overlap 85% x hash-share ~8% x catchup 24% ~= +1-2%).
- PARK: E3 (slow 0/6), qlink (0.43-0.99M writes e09, ~1-2%, proof-bar),
  S2-chain (10% e01-only, fuse realistic 5-7% 1-cell <bar),
  S2-row (p99<=2 viable, +3-6% <bar), S2-cap DEAD (tail 12>=65),
  ALIGN (+2.7% curiosity <bar, IDENT 12/12, timing VOID load-15).
- ROUTE: F1 (reparse 42-49% parse-work, IDENT 6/6 conv@it0; P0 to parse).
- Gates: oracle 24/24 IDENT x2 sha 1e627ce5; bed==base IDENT 6/6 x4
  binaries (bed/bed2/bed3 + align 12/12); 0 warnings, 7 builds.
- Timing: NONE (nothing >=10%; slot3 released, no A/B owed).

## 1. triage (vs lane-4 @2bcd907d; gap: text L1/L5/L9 +5/+25/+117%, mx L9 +27%)

- Memo-routed (HINT-P15-TRIAGE, owns WINS-BACKLOG): W9-row/B2, flood/span
  overlap, tc fire-rate, qlink, P1-fine-conditional. All bedded except
  P1-fine (needs parse-lane B-M1a headroom; not shown; stays conditional).
- Memo-closed (cited, not re-bedded): E1-moot (concur 0 calls), store
  fusion incl g6 (concur), MICRO incl align (parked w/ own byte-proof).
- Memo-parked, RE-OPENED by pack handoff then re-PARKED first-hand: S2
  chain (pre-S1 <=6% datum stale post-S1; profile ~10% e01, pack-concur;
  fuse realistic 5-7% single-cell <bar).
- Brief-explicit: L5-align curiosity (ANSWER-p12-stores-1) bedded: layout
  flip (parse mod32 12->0) byte-ident 12/12; timing VOID (load 15.11,
  spread +-20% unquotable); parks on bar anyway (+2.7% << 10%).
- Untouched (owned): pack/emit (pack-1st), parse/M1-P0 (parse-2nd),
  fresh-5 (queued), dec-side W13 (NO-CLAIM scope).

## 2. profile (Air post-S1, prof_harness + sample 18s/cell, ~13k samples)

self% (tx/mx): build-tot 90/90 (e01), 95/95 (e05), 98/98 (e09).

| func | e01tx | e01mx | e05tx | e05mx | e09tx | e09mx |
| parse-self | 37.3 | 33.7 | 25.3 | 21.0 | 35.8 | 35.8 |
| s2_mx_best | 12.5 | 18.0 | - | - | - | - |
| slot_best | - | - | 18.8 | 25.2 | 16.8 | 15.6 |
| k2_drain | - | - | 18.1 | 16.5 | - | - |
| i5_catchup | - | - | - | - | 25.2 | 22.7 |
| i5_direct | - | - | - | - | 4.3 | 9.3 |
| h3_split | 10.3 | 3.9 | 8.7 | 5.0 | 3.1 | 1.7 |
| h3_probe | 6.5 | 4.3 | 5.0 | 3.3 | 1.8 | 1.0 |
| h6/fresh6 | 5.0 | 5.1 | - | - | - | - |
| u27_layout | 4.4 | 3.9 | 4.0 | 3.7 | 1.4 | 1.2 |
| extend | 3.3 | 2.7 | 4.1 | 3.2 | 1.7 | 1.4 |
| memset | 1.0 | 1.8 | 0.6 | 1.5 | 4.1 | 4.1 |
| chain (arm) | ~10 | ~10 | ~4 | ~4 | ~1 | ~1 |

Chain (e01mx encode kids): try 89.9 + u35m6 5.1 + u27~3.9 + u29 0.5.
Raw: prof/*.sample + parsed.txt + run_prof.air.sh (iters x2 post-S1).

## 3. beds (Air; bed_patch{,2,3}.py; Air copies only, port/ untouched)

B-A (22 anchors): owned/lengths/est/slow/u36/F1/takes/parse-timers/
m6/mm/m35/u27-timers/qlink/tc. IDENT 6/6, 0 warn.

| cell | own | len | est | slow | f1(it/conv/tid) | parse1 | reparse | m6 | u27 | qlink_w | tc |
| e01tx | 1 | 0 | 0 | 0 | 1/1/1 | 1850 | 1770 | 784 | 296 | 0 | 0 |
| e01mx | 1 | 0 | 0 | 0 | 1/1/1 | 1021 | 747 | 429 | 107 | 0 | 0 |
| e05tx | 1 | 0 | 0 | 0 | 1/1/1 | 2639 | 2555 | - | 292 | 0 | 0 |
| e05mx | 1 | 0 | 0 | 0 | 1/1/1 | 1122 | 1016 | - | 106 | 0 | 0 |
| e09tx | 1 | 0 | 0 | 0 | 1/1/1 | 10478 | 9642 | 1 | 294 | 994842 | 0 |
| e09mx | 1 | 0 | 0 | 0 | 1/1/1 | 14807 | 5996 | 0 | 249 | 426432 | 0 |

(times wall-us, loaded box; shares only. mm/m35/u36/u36m/f1fail/tdiff
all 0/6. e05 m6n=0 by arm order L5-first-TRY. qlink L9-only.)
reparse/(parse1+reparse): 49/42/49/47/48/29% (mx-e09 29% load-wobble).
METHODS NOTE: streaming-scan timers inflate under bandwidth contention
(pack 8-way batt concurrent): S2-timer share 23% vs sample share 10%.
Samples + pack corroboration rule: chain ~= 10% e01.

B-B2 (10 anchors, P9-B2): W9/S2 depth bins + win extend-lens. IDENT 6/6.
- W9: wprobes=0/6 incl e09 (walk default-OFF: w9_qpick_on()=0 stock;
  header comment "default 1" stale, code is truth). F2-cap-W9 + F4-W9
  MOOT (0 ceiling on ship path).
- S2 e01tx (sprobes 87310): win@1 68834, win@2 214, D3@1 1948,
  exh@1 16310. p99 = 1-2 links.
- S2 e01mx (sprobes 51756): win@1 10050, @2 32, @5-8 178, @33-64 2,
  @65-256 2, @257+ 10; D3@1 2422; exh@1 39060. Deep tail 12>=65
  (backlog W9-concur: 36>=65) => S2-cap DEAD (any K<257 diverges).
  F4-S2-row viable (p99<=2, overflow keeps takes-ident) but +3-6% <bar.
- S2 win lens: tx 6-7:45648 8-15:23346 16-31:54; mx +32-63:190 64+:432.
  sk5=0/2 (K5 fallback never fires bench).

B-OVERLAP (3 anchors): span-calls/flood-calls + per-pos bitmaps. IDENT 6/6.
- e01/e05: spans=floods=0 (i5 L9-only).
- e09tx n=262144: spans 459018, floods 604, floodit 524270;
  both 229509 (87.5%), sonly 0, fonly 32626, neither 9.
- e09mx n=131072: spans 216258, floods 1016, floodit 262138;
  both 108129 (82.5%), sonly 0, fonly 22940, neither 3.
- Cross-check: spans/floodit = EXACTLY 1/2 pre-S1 (f2sites 918036/
  1048540 = 2 builds; post-S1 single build confirmed).
- Fuse math: coverage 85% x hash-share ~8% x catchup 24% ~= +1-2%,
  phases separated (tables mutate between) => KILL.

B-ALIGN: -falign-functions=32 vs stock (parse mod32 12->0; align4 = same
layout control). IDENT 12/12 (e00/e01/e05/e09 x 3 corpora) = takes-proof.
Timing VOID: load 15.11, 3x3 rough spread +21/-22% (unquotable, kept in
align-void/). Parks on bar: +2.7% curiosity << 10% + memo MICRO-park.

## 4. bar math (ceiling vs >=10% structural implement-bar)

| item | ceiling | realistic | cells | verdict |
| F1/P0 skip | +60% x fire | parse beds | 4 gap | ROUTE (parse-2nd) |
| S2 fuse | 10% e01 | +5-7% | text-L1 only | PARK |
| S2 row K4 | +6-9% e01 | +3-6% | e01 | PARK |
| flood/span | +1-2% | ~0-1% | e09 | KILL |
| qlink del | ~1-2% | traffic | e09 | PARK (proof-bar) |
| align | +2.7% | fragile | L5 obs | PARK |
| E1/E3/W7/W10/TC/W9 | 0 | 0 | - | KILL |

S2-fuse sketch (next wave): fuse u35m6_want + u27_want streaming scans
(is_run/p12/p18/fresh6/h6-plan + layout) into one pass; verdicts
byte-proved per want; FULL battery gates. S2-row sketch: newest-K row +
overflow pointer, K=4 ladder, S2 first (D3-stop short walks).

## 5. consumed / mailbox

- ANSWER-p14-struct-1 (P0 proof + B-M1a design; routed-not-mine; F1 bed
  corroborates: reparse ~45% parse-work, IDENT 6/6 conv@it0).
- HINT-P15-TRIAGE (owns WINS-BACKLOG; all 5 routed items bedded except
  P1-fine-conditional; closed items cited incl g6 never-re-bed).
- HINT-P9/P10-MF-L9 (B2/F2/F4 spec; B2 first-hand: W9 moot, S2 tail).
- Pack PARTIAL (S2 ~10% e01 handoff; corroborated then parked w/ data).
- Memo DONE before my Qs; no p15 Q filed (no approach blocked: every
  item bedded directly; Q-bar N/A). Polls: open/mid/final + per-batch.
- Filed: PARTIAL-p15-close (PENDING->BEDDING->DONE/RELEASED).

## 6. timing

NONE. No implement => no smoke/n70 owed (f2sites precedent: release).
Slot3: RELEASED at close (pack-1st/parse-2nd unaffected; no load taken
during any ACTIVE window -- pack stayed PENDING through my Air work).

## 7. provenance / Air protocol

- Base 2bcd907d (md5 45833463547bc135cb1c20669dac4f5e) via git-archive;
  Air checkout ed9443a8 verified clean BEFORE + AFTER, never switched.
- Oracle gate: 24/24 pinned IDENT sha 1e627ce5 x2 (fresh builds) +
  local cmp IDENT. Beds valid. No local benching (syntax + cmp only).
- Builds: base/bed/bed2/bed3/al1/al2, 0 warnings all. Timestamp-race
  note: cp+make same-second no-ops make (hit 2x); sleep+touch+make.
- Air residue: /tmp/p15close* + tarball REMOVED at close (verify clean).
- This dir: LANE + bed_patch{,2,3}.py + p15-oraclegate/prof_harness/
  parse_sample/run_prof.air + oracle pins + build-*.log + bed{A,B2,O}.txt
  + prof/ + align-void/ + air-state.log.
- Branch lanes/p15-close, local-only, never pushed. port/ diff: NONE
  (beds lived in Air copies; dry-run copies in /tmp only).
