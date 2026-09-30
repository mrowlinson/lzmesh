# LANE-P17-CLOSE (p17-close; base 38c21888; CLOSER, 0 implement)

STYLE: caveman. wall: black-box + own-source only. THIRD Air
timing slot RELEASED unopened (nothing to time; serial discipline
held, zero gated load).

## 0. verdicts (numbers first)

- Implement: NONE. No >=10%-ceiling structural shape exists in
  closer territory on the whale (text-L9). All items bedded
  first-hand on Air merged tree, killed/parked with numbers.
- KILL: E3 (slow/u36/u36m 0/9), tc (calls 0/9). Fresh numbers on
  merged tree; p16 kills stand.
- PARK (stands, fresh numbers): S2-row K4 (e01 rows EXACT p16:
  tx 43655 w@1 34417 D3@1 974 exh@1 8155; mx 25878 w@1 5025
  tail 7>=33 incl 5>256; p99<=2, +3-6% e01-only NO-CLAIM),
  S2-cap DEAD (5 probes >256, any K<257 diverges), S2-chain
  (wants 1 call/enc 0 fires/6 bench; decline-scan cost pure
  overhead: e01 ~18% NO-CLAIM, whale ~4.2% <bar; predictor
  unfused), split2-skip (P0-stability off-agree 2/2 FULL-struct
  2/2 dis 0, sea9 0/2; skip needs O(ntok) arm-dead precheck for
  ~2-3% <bar), ALIGN (9/9 IDENT; parse mod32 base=20 al1=0,
  moved vs p16; timing-VOID curiosity), madvise (0.1-0.3%
  fresh profile), PGO-makefile (pack's lowest priority, no free
  slot), win256 (finder-routed per TRIAGE+LAZYIDX, mechanism-
  proven ~0.5-1% <bar, no slot; merge freebie candidate only).
- ROUTE: none (qlink/QNULL, probe/MEMO, huf/T1+T2b, u19/close-A
  all shipped p16; extend-don't-duplicate respected).
- CLOSE-cites (no re-bed): k2 (triple-locked), FUSE HELD
  (-7.5/-11.7, never re-bed), fusion/store-micro/memset-floor/
  P1-oos/block-split (TRIAGE), W9 walk OFF (wprobes 0/9 here).

## 1. fresh profile (Air 38c21888, 8.4-11k samples/cell)

self% enc:

| func | e01tx | e01mx | e05tx | e05mx | e09tx | e09mx |
| parse | 30.3 | 25.2 | 21.3 | 16.7 | 31.3 | 29.0 |
| catchup | - | - | - | - | 25.3 | 29.4 |
| slot/s2 | 10.5 | 10.9 | 17.1 | 22.4 | 10.4 | 9.9 |
| k2 | - | - | 17.1 | 15.3 | - | - |
| split | 10.3 | 3.6 | 8.1 | 5.3 | 7.4 | 3.7 |
| memset | 0.9 | 2.7 | 0.6 | ~0 | 4.8 | 5.3 |
| u27 | 9.2 | 8.2 | 7.7 | 6.5 | 3.8 | 4.0 |
| h6 | 6.4 | 10.1 | - | - | - | - |
| probe | 5.8 | 4.5 | 4.5 | 2.3 | 2.5 | 1.7 |
| i5dir | - | - | - | - | 3.5 | 3.6 |
| h3multi-tot | 24.4 | 29.5 | 19.6 | ~15 | 9.7 | 10.9 |

Whale (e09tx) vs p16-close base: parse 32.0->31.3 / catchup
22.6->25.3 / slot 10.9->10.4 / split 5.8->7.4 / memset 4.7->4.8 /
u27 3.8->3.8 / i5dir 3.7->3.5 / probe 4.4->2.5 (MEMO halved) /
huf-tot 6.6/12.3->9.7/10.9 multi-tot (T1 shape changed).
3-way spread CONFIRMED again (split 2.2/5.8/7.4 across lanes):
beds gate, samples don't. Raw: prof/*.sample + parsed.txt.

## 2. beds (Air; bed==base IDENT every rig; 0 warnings all builds)

B-C (rig C, 31 anchors, 9 cells e01/e05/e09 x tx/mx/zx):

| cell | slow/u36/m | wprb | sprobes | win@1 | D3@1 | exh@1 | tail>=33 | sk5 |
| e01tx | 0/0/0 | 0 | 43655 | 34417 | 974 | 8155 | 0 | 0 |
| e01mx | 0/0/0 | 0 | 25878 | 5025 | 1211 | 19530 | 7 (5>256) | 0 |
| else | 0/0/0 | 0 | 0 | - | - | - | - | 0 |

Chain (wc=calls wf=fires; 0=u27 1=m6 2=mm 3=m35 4=u29 5=u30
6=u32 7=h6; u27lay=layout calls):
- e01tx/mx: wc 1/1/1/1/1/1/1/1, wf 0/0/0/0/0/0/0/1 (h6 veto),
  u27lay=1. e05tx/mx: wc 1/0/0/0/1/1/1/0, wf all 0, u27lay=1.
  e09tx/mx: wc 1/1/1/1/1/1/1/0, wf all 0, u27lay=1. zeros: all 0.
- Every want DECLINES on bench (0 fires); chain scans are pure
  overhead: whale ~= u27 3.8 + u29 0.2 + u30 0.1 + u32 0.1 ~=
  4.2% <bar. e01 ~= 18% but NO-CLAIM. Predictor = unfused
  remainder (verdict needs full layout). PARK stands.
tc: tcc=0 tcf=0 all 9 (KILL stands). splits: sp1=1 on 6/6
tx/mx, sp2=1 on 2/2 L9 (P0-stability site :17703, NOT the
re-parse loop :17782 which stays dead: p2n=0). sea5/1/9 = 0/9.

B-C2 (rig C2, 5 anchors, P0-stability agree, 9/9 IDENT):
p0ok=1 on 6/6 tx/mx (0 zeros); stab=1 pok=1 pfull=1 pdis=0 on
2/2 L9. Pass-2 (f1mid=2) == pass-1 FULL-struct on bench.
f1mid=2 vs 1 differ ONLY at sea9 arm (:16181; audited: :15797/
:16023 truthy-same, :16162 L5-only). Skip-correctness ⟺
arm-dead; arm-dead check is O(ntok) ~= split itself (~2-3%
net <bar). PARK stands.

B-ALIGN (-falign-functions=32): 9/9 IDENT. parse addr mod32:
base 0x...b4=20, al1 0x...40=0. Base moved off 32-alignment
vs p16 tree (was 0/0); still timing-VOID + <bar. PARK stands.

## 3. bar math (ceiling vs >=10% whale implement-bar)

| item | ceiling (whale) | verdict |
| S2-chain decline-elision | ~4.2% (needs predictor) | PARK |
| split2-skip | ~2-3% (needs O(ntok) precheck) | PARK |
| S2-row K4 | 0 (e01-only NO-CLAIM) | PARK |
| win256 | ~0.5-1% (finder-routed) | PARK |
| E3/tc/W9/cap | 0 | KILL/DEAD/MOOT |
| ALIGN/madvise/PGO-mk | moot/0.1%/pack's | PARK |
| flood/span/H1/L9DELTA | finder rigs (theirs) | NO-TOUCH |
| acc-n0/huf | pack split (theirs) | NO-TOUCH |

## 4. consumed / mailbox

- HINT-P16-FLOOD (S1/S2/S3 bed specs; finder-routed, not taken)
- HINT-P16-SPAN (S1/S2/S4; S5 qlink-cite consumed)
- HINT-P16-TAIL (T1a shipped-as-MEMO context; T1b pack's)
- HINT-P16-TRIAGE (discrepancy rule used; parks/closes cited)
- HINT-P17-L9TAX (gap -12.6%, L9-only inventory read; B-L9DELTA
  finder-routed) + HINT-P17-LAZYIDX (verdict guide read; S3
  non-goals respected; win256 route confirmed finder)
- LANE-P16-CLOSE (beds re-run: E3/S2/ALIGN/tc/W9 all stand with
  fresh numbers; bed_patch2 S-anchors verbatim-adapted)
- LANE-P16-PACK (T1/T2r shipped context; acc-n0 left to pack
  per their PARTIAL bed-split) + LANE-P16-FINDER (split2 kill
  reconciled: arm live-in-code, fires 0/2 bench; MEMO/QNULL
  shipped context) + PARTIAL-p17-pack (bed-split verified) +
  LANE-P16-PARENT (P17 queue; N1 noted, not chased)
- Filed: 0 QUESTIONs. Every item data-closed first-hand on Air;
  no Apple-behavior question arose (nothing blocked; p16-pack/
  p16-finder 0-Q precedent). Polled queries/ + answers/ +
  PARTIALs at open/bed/c2/align/final + sibling Air scratch
  (read-only, coordination only). 0 p17 answers exist to
  consume (memo note: L9TAX/LAZYIDX are HINT pushes,
  consumed above).
- Claim filed (THIRD slot), removed at close. No push.

## 5. gates (none owed — 0 implement)

- No port/ delta (branch touches tmp/ only). Byte-proof =
  bed==base IDENT: rig C 9/9, rig C2 9/9, ALIGN 9/9.
- FULL/holdout/fresh/unit/slot: NOT owed (nothing implemented;
  scheme gates attach to implements only). Air battery load
  contributed: zero (no FULL run; politeness to sibling slots).

## 6. timing (slot-3 RELEASED unopened)

- No smoke, no n=70 (nothing to time). Rail never touched.
  cmp.py verdicts: none (no comparison exists).
- If merge wants a freebie folded (win256): needs an
  implementer + FULL 0 NEW x3 + units + a slot — NOT this
  lane (below bar, slot released).

## 7. provenance / Air protocol

- Base 38c21888 via git-archive (md5 7709add8, 608KB: port +
  tests + Makefile); Air checkout ed9443a8 verified clean
  BEFORE + AFTER, never switched.
- Oracle gate FIRST: 24/24 IDENT sha 1e627ce5 (oraclegate.py +
  oracle-air.pinned from p16; oracle-air.new byte-identical,
  re-verified local cmp clean).
- Builds (rc=0, 0 warnings all, logs kept): base port_cli +
  bench + oracle_probe + prof_harness; bed/bed2/al1 port_cli.
  Timestamp-race sleep+touch used throughout.
- Air residue: NONE (all /tmp/p17close* incl tarballs REMOVED
  at close; air-state captured in commit msg trailer).
- Branch lanes/p17-close, local-only, never pushed.
- This dir: LANE + bed_p17_close.py (31 anchors) +
  bed_p17_c2.py (5) + run_bedC/C2.sh + align.sh + run_prof.sh
  + parse_sample.py + oraclegate.py + bedC/C2.txt +
  oracle-air.pinned/new + build-*.log x4 + align-out.txt +
  prof/ (6 cells .sample + .log + parsed.txt).
