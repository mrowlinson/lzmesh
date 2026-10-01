# LANE-P29-PARENT (matchfinder MSH-shape SHIP A1+A2+A3; runskip + narrow-peek KILLED)

verdict: PROGRESS-SHIP (stack text-L5 +7.6 / L9 +4.4 / L1 +2.4 SEP,
mixed-L5 +5.9 SEP, 0 slower; FULL/HOLD/FRESH NEW=0 FIXED=0 x9; Q/A 2/2;
B dead twice: own knob + oracle-transferred memo)
base: lanes/lane-4 @25236985 (tip verified, drift 0)
landed: lanes/p29-mf @64be5748 + lanes/p29-memo @332d9800 (0 conflicts)
box: counts/beds LOCAL; timing + byte gates Air M1 (easy-ssh submit,
serial) | variants built: 4 (base/a1/a12/a123) | Air submits: 1 (~2h)

## 1. Ship arm (A1+A2+A3 stack, Air n=70 = RUNS-10 x REPS-7, v2 protocol)

- A1 QUERY-FUSE: SHIP. 4 SEP / 20 OVERLAP / 0 slower (load 1.54):
  text-L1 +3.3 / L5 +4.0 / L9 +3.9, mixed-L5 +3.0.
- A2 TIER-FUSE: SHIP as stack. 2 SEP / 22 OVERLAP / 0 slower (load
  2.41 warm): text-L5 +4.2, mixed-L5 +3.0. INCREMENTAL NOTE: A2-vs-A1
  unmeasured (cross-run base medians drift ~3%, warm-run bands
  widened) — ships on 0-slower + 192,048 recomputes/enc gone
  (P4-bedded 192048/192048 exact text-L5), not on an incremental delta.
- A3 STORE-INLINE: SHIP as stack. 4 SEP / 20 OVERLAP / 0 slower
  (load 1.47): text-L1 +2.4 / L5 +7.6 / L9 +4.4, mixed-L5 +5.9.
- STACK headline: text-L5 +7.6% SEP, L9 +4.4% SEP, L1 +2.4% SEP;
  L0 clean (max 0.2%, no P7-style layout regression); dec controls
  clean (+-1.2 OVERLAP, untouched path); zeros-L5 -4.8 OVERLAP = timer
  quantization (bands 2976-3125 both sides), not a regression.
- Mechanism (nm-verified, zero-behavior-change by construction):
  slot_best x2 / mx_best x2 / extend x6 / i5_direct x10 / k2_drain x5 /
  h1_store_visit x4 outline calls ALL 0; mf_head_eq x1 cold outline;
  miss path call-free except extend-on-hit. i4_tier DELETED (sole
  caller). Port cascade was already single-slot (G6); MSH delta taken
  = call-free legs + tag-gate probes + single w8 across rep+cascade.
- port/ diff vs base: 1 file, +94/-69 (a43362f7); merge result
  byte-identical to ship tip (sha256 747384afb4b1282e...f7d9fd).

## 2. Kill arm (B runskip DEAD twice + L9 narrow-peek DEAD)

- Own B knob (removed after): bench-12 N=8:6 N=32:3 N=128:3 N=1024:2,
  N=65536:0-vacuous; full-2seed N=8: 52/1504 DIV.
- ANSWER-p29mf-1: T-ladder every rung DIVs (T2 558 -> T4096 4/1883,
  never 0); no byte-safe threshold <=4096. Witness run1-L48-pair
  oracle-transferred (port==oracle bytes, take flips identically).
  Per-path @T2: direct 234 / span 335 / flood 340 / skipback 2 /
  g6 26 / g6big 0 (+758). Positive rules surviving: g6big-only 0/758,
  skipback 2/758 (lane FULL-gates before ship; P30 pointer).
- ANSWER-p29mf-2: L9 n1 peek FULL-CASCADE. k1 323 / k3 136 / k5 309 /
  k8 605 DIV (1679 cells); tier5-win clean 187, tier3-win clean 14,
  both-tiers 122, 7B-wins 285; proving cells port==oracle bytes
  (s30-n50 tier5-win, s55-n49 tier3-win). L5 7B-only does NOT
  transfer; no size-conditional (max-n DIV 262144). Do NOT re-bed 7B.

## 3. Memo arm (HINT-P29-MFCHAIN: chain dead + LWW + MSH discriminators)

- Chain-removal ALREADY DONE: forced-walk vs base 0/1883 DIV,
  W9TAKE 0 total; walk code provably dead, SAFE TO DELETE under a
  FULL gate (P30 pointer). P9 B2 + P10 F2 MOOT — no more chain beds.
- LWW checks: every take from slot heads (0 walk takes); dropping
  run-interior overwrites breaks direct/span/flood/g6 (only g6big +
  skipback droppable); stale shape is LAG not stale-reads.
- MSH discriminators (468 cells): IDENT 401 (all run/periodic steady
  states); DIV 67 <=> EMBEDDED periodic (L>=512 54/54; L128 13/18;
  L32 18/18 IDENT). Diverge ONLY at random->periodic boundary duels
  L>=128 (take-start placement). Any skip needs duel-cover proof.

## 4. Byte gates (Air, all GREEN; parent re-verified from filed JSONs)

- oracle-gate 12/12 pinned (pin-set d7075235d80a7316; Air clang
  21.0.0, macOS 27.0.1).
- builds rc=0 warn=0 x4; units 1076 PASS rc=0 x4 x {default,scalar}.
- FULL 12784: 0/0/0/0. HOLD 3008: 0/0/0/0. FRESH 3008: 5/5/5/5
  (standing alphabet ENC_DIFFs, findings files byte-IDENTICAL).
- newdiff NEW=0 FIXED=0 all 9 cells. Local: smoke-12/12 base-ident,
  RT 12/12, smoke-20 1280/0 PASS.

## 5. Filing + merge proof

- Merges: 2 real merges (--no-ff), 0 conflicts (disjoint sets).
- Filing: QUESTION-p29mf-1/2 + PARTIAL-p29-mf force-added,
  cmp-identical to disk. ANSWER-p29mf-1/2 arrived via memo merge,
  cmp-SAME vs main-disk copies. Q/A 2/2 closed.
- port/ merge result cmp-identical to lanes/p29-mf ship bytes.

## NEXT (P30, per close-pointers)

1. SHIP-CANDIDATE: W9 chain-walk deletion (dead 0/1883 + 0 takes,
   FULL-gated) + g6big-only 0/758 / skipback 2/758 skip adjudication
   (FULL-gated; diet-shaped, prize-unknown crumb).
2. MEMO BACKFILL on ASK: boundary matrix (prefix-len x L pinning the
   32/128 + d257 edges) + oracle take-source decode on 1 emb DIV
   cell; peek-winner tier histogram + rep-vs-hash split + PMU by lane.
3. Do-NOTs (all bedded dead): no 7B-only re-bed, no runskip re-bed
   (threshold dead to T4096), no chain beds (B2/F2 MOOT). Remaining
   peek-cost bets keep full cascade semantics: duel-compare shave
   (V4 legs), skip-ahead (takes-gated).
