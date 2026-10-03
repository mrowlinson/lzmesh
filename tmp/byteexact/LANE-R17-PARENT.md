# LANE-R17-PARENT (land: 1 SHIP + 1 HOLD + ranking + memo 2/2 + bus; verdicts first-hand)

branch: lanes/r17-land | base: lanes/lane-4 @5ec2d5d4d | style: caveman. numbers-first.
grade: A (every filing re-derived first-hand incl 24-cell cmp recomputes x6 + DIV md5 + bank md5 + id-epoch ack audit + land bytes re-gates; 0 voids; comms bar PASS).
ships: tL9 D20 (tL9e +6.0 SEP, 0 slower n=35, c9f8cefd, MERGED). holds: mL9 union (4/5 SEP flagship, banked 0e5d9667, NOT merged).

## 1. VERDICTS (bar: 0 SEP-slower + >=5 rel-pts SEP flagship, rel + gap-pp)

- SHIP tL9 D20 (lanes/r17-tL9 @5b706d879, MERGED, enc c9f8cefd):
  YF-helper (take consumed-mark via noinline outline helper, wide stores
  <=16B covering 99.8% takes avg 9B, memset tail-call fallback; parse
  perturbation 1 bl) + drain-prefetch (peek-h1 prefetch in existing L9-only
  drain arm, 0 new L1/L5 branches, 65c window).
  Air ab1 n=35 D20-vs-tip: 1 SEP / 23 OV / 0 slower: flagship text L9
  +6.0% (82.54->87.47, bands separated); tL1e +0.1 / tL5e +0.2 / mL1e +0.7 /
  mL5e +0.7 / mL9e +2.3 OV; dec + zeros OV. sizes 79169=79169 (text L9 x35).
  gap-pp vs R17 ranking (fixforward conv (U-T)/A): tL9e +2.2 / mL9e +0.8 /
  rest +0.0-0.3. Kills banked on lane: STACK1 (L1/L5 SEP-slower), D11,
  inline-YF shapes (systematic L1/L5 codegen), D18 (prefetch-guard toxic),
  flood leg-skips (memo FORMAL), rep-alias dedupe, D14/D12/D13.
  bytes green D20-vs-tip (FULL/HOLD/FRESH/d77 NEW=0 + units x2 IDENTICAL +
  smoke oracle x2; land re-ran all on merged tip, sec3).
- HOLD mL9 (lanes/r17-mL9 @9f7838f42, NOT merged, bank 0e5d9667 re-affirmed):
  R16 union verbatim (tip + runscan-v2 19 + drain 3; enc.c md5 0e5d9667,
  dec untouched db4ae6b7). R16 ab1 stands (land re-recomputed IDENTICAL):
  4 SEP faster (mL1e +9.5 / mL5e +5.5 / tL1e +4.7 / tL9e +1.0) / 20 OV /
  0 SEP-slower; 5th SEP (mL9e +3.7 OV, run-medians SEP, rep-noise OV) NOT
  hunted down. R17 adds: layout-perturbation gate PASS (union-vs-union+pad
  n=35: 0 SEP / 24 OV, |u|<=0.3 flagship, prize is CODE; land recomputed
  IDENTICAL) + mechanism NAMED (memo pmu2/3/4: codegen-shape fetch/decode
  win, spill-store delta, rule-2 amendment #2) with NO in-wave code lever
  (no 4th runscan/drain iteration per S33 + lottery-band discipline) =>
  hunt EMPTY => HOLD (precedent: R13-R16 sub-5 SEP sets).
  gap-pp BOTH convs: R17 +3.6/+2.1/+2.0/+0.4 (R16 SAME, fixforward conv).
- RANKED matrix (lanes/r17-matrix @d1125e75f, merged pins-only + evidence):
  fresh n=70, 23 SEP / 1 OV (same floor cell zL0d n=63/70, zero flips).
  top-5: mL9e -64.6 (#1) / tL9e -63.6 (#2) / mL5e -62.3 (#3) / mL1e -62.3
  (#4, tie-break swap) / tL1e -57.2 (#5). all deltas vs R16 within +/-0.2pp
  (noise; R16 shipped nothing => no CONFIRM section).
  HOLD 2/2 UNCHANGED (mL9e +0.3% / tL9e -0.1%, overlap, medians inside) +
  UNMOVED 22/22. PGO 6 SEP / 18 OV, 0 slower (8th straight round), same 6
  cells (tL1e +7.5 / tL5e +2.6 / tL9e +2.8 / mL1e +8.6 / mL5e +6.5 /
  mL9e +4.9). L0 ~0 again (4/4 PGO L0 OV). tL9d OV sliver persists (PGO
  +4.9; matrix touch 739.64 exact). DIV md5 5d68b09c == R12-R16 EXACT.
- MEMO (lanes/r17-memo @7b21e6f5b, merged beds+Q/A+drops+LANE, 0 port diff):
  Q/A 2/2 FORMAL CLOSED (diff 0). ANSWER-tL9-1: NO >=5 path in flood (Q1 NO
  skip condition bedded+principled; Q2 micro exhausted, SIMD ~1-2% only;
  Q3 span OPEN; 1 PRELIM correction issued with cause) — credited DECISIVE
  in D20 SHIP (flood exclusion). ANSWER-mL9-1: memop-work superadditivity
  NAMED both cells (ld INTER -1.7/-4.3 dose-response) + spill-store delta
  (L1 st<0 win / L5 st>0 cost, misses flat; rule-2 amendment #2) + R18
  carry (outline-helper drain hunt + jointly-dead census). 6 drops stand;
  beds 99 xctrace (recon EXACT, 1 OOM void replaced) + 13 loopers warn 0 +
  9 flood beds + asm trio + 439-cell sweeps. both PRELIMs inside 15-min SLA.
- DISPATCH (lanes/r17-dispatch @289c6a1bd, merged log): boot shift only
  (daemons dead the rest of the wave): 18/18 msgs+Q+drop tripled, ack<15s
  18/18 = 100% (slowest 1.984s pre-BUS-UP announce; land recomputed all
  via id-epoch/mtime). hunters self-routed after (claim-poll + direct
  yields; tL9 assumed-CONFIRM with cause, serial intact).

## 2. FIRST-HAND VERIFICATION (every filing re-derived, not trusted)

- tL9 D20 ab1: base-tree cmp.py over branch TSVs => CMP-IDENTICAL (24/24
  values+verdicts+bands, 1 SEP tL9e +6.0 / 23 OV / 0 slower). rows 840/840,
  csize-identical all rows, text-L9 79169 x35. staged enc-new == tree
  (c9f8cefd), staged base c5ed7082, builds warn 0/0, GATE all-PASS load
  1.20-1.26. -S: prfm 0->1, helper outline present, memset bl 8->7
  (tail-call fallback shape), +34 lines.
- mL9 layout: CMP-IDENTICAL (0/24/0, |u|<=0.3) + csize-identical 840/840.
  bank md5 0e5d9667 CONFIRMED (file md5 of union enc.c, not a commit);
  layout-pad 790077a0 CONFIRMED; dec db4ae6b7 untouched. R16 ab1 vehicle
  re-recomputed IDENTICAL (4 SEP as filed, 0 slower) => HOLD stands.
- matrix: MATRIX-CMP-IDENTICAL (base cmp.py, branch order) + PGO-CMP-
  IDENTICAL (6/18) + DIV datalines md5 5d68b09c EXACT R17==R16 (recipe:
  grep -h DIV bytes/run*.tsv | md5) + stability recompute 0/24 MOVED
  (HOLD rows EXACT: mL9e +0.3 / tL9e -0.1, inside) + recompute17.py md5
  1c2551f3 verbatim + oracle-now.bin md5 cc1e7e4b + row-audit 20/20x168.
- memo: Qs behavior-only; both ANSWERs carry PRELIM (inside 15-min SLA)
  + FORMAL verdicts with beds; cells.csv 445 lines present; drops 6/6
  present (= branch); firewall intact (derived beds+numbers, no transcribe).
- dispatch: 18/18 triples present; id-epoch/mtime latencies re-derived
  MATCH filed (tol 1s); 18/18 sub-15s; slowest 1.984s confirmed. branch
  ack-log 59 = 41 old (all in lane-4 105) + 18 new => merged as UNION
  (r16's 44 preserved, no clobber).
- drops: hunters filed 0 on-branch; 20 live in main tmp (memo 6 ==
  branch copies, hunter 14 uncommitted) => all read + merged by land.
- Q files: 2 live uncommitted in main tmp/queries => force-added by land
  (S16 precedent).

## 3. LIVE GATES ON LAND TIP (land-ran, tmp/r17land/)

- venue: Air batch pid 64398 (idle M1 27.0.1/clang 21; local box load
  ~350 => Air per serial protocol: no CLAIM-air-slot, idle 1.42, batch
  remote; bytes-only, cool-down N/A). base-vs-new on merged tip (cli-base
  c5ed7082 + cli-new c9f8cefd). local attempt killed pre-complete (single
  first-hand source = Air).
- builds: cli-base + cli-new + default + scalar port_cli, rc=0 warn 0 all.
  md5 enc c9f8cefd / dec db4ae6b7 (== SHIP, merge intact).
- FULL 12784/0 (310.4s) + HOLD 3008/0 (71.3s) + FRESH 3008/0 (72.5s) +
  d77 57904/0 (1411.1s), NEW=0, e00,e01,e05,e09.
- units default 1076/6/0 rc=0 (PASS-lines IDENTICAL lane D20) +
  TRUE-scalar 1076/6/0 rc=0 (50 scalar cc lines, -B rebuild). warts: first
  runs 1067 (port_cli unbuilt => 9 cli edges skipped) + e00 fixtures
  unsynced (vectors/ easy-ssh-excluded) => fixed (fixtures shipped,
  port_cli built, -B) => final x2. XPASS 6 both (comp vectors, by design).
- smoke 1232/0 PASS default + scalar (oracle_probe Air-runnable: enc e05
  -> 17B pre-check).
- port selftest OK (loopback PASS + sabotage FAILs as expected).

## 4. LAND RULINGS (flagship base; inbox tail triaged; no Air)

- flagship base: INCREMENTAL (R13-Q1 ruling stands). D20 staged base==tip
  bins (in-band: ab1 base tL9e 82.54 vs R17 matrix port 82.41, +0.2%
  inside); mL9 staged base==tip (in-band). SHIP stands on its own A/B.
- no union re-measure: single ship (mL9 HOLD unmerged) => no union exists.
  mL9 "union re-measure mandatory on merge" carry is CONDITIONAL on a
  future merge, recorded in S34.
- YF-helper precedent: outline-noinline + wide-store idiom isolates u37
  codegen (spills IDENTICAL-or-better, L1/L5 clean) — memo cites as the
  R18 drain-hunt template (same function, same codegen class). future L9
  take-mark work still shows -S delta first (datum #3 stands).
- drain-x-L1 mechanism CLOSED as hunt input: codegen-shape fetch win NAMED
  (spill-store delta, rule-2 amd #2); carries NO lever by itself. R18
  levers: outline-helper drain hunt + jointly-dead census (memo carry).
- PGO-stack: PRICED-HOLD again (8th straight 0-slower round; build-only,
  unneeded this wave).
- no land Air: all Air evidence carries by byte-identity (staged pins +
  in-band bases) + land TSV recompute; Air idle all land shift (claim-poll:
  no holder post-RELEASEs; cool-down respected by design).
- inbox: r17-land drained every turn (own LAND-UP only). post-dispatch-wrap
  tail 26x msgs + 1 Q + 19 drops land-triaged (r17-dispatch 9 + dispatcher
  5 + r17-mL9 8 + r17-matrix 2 + r17-tL9 1 + own boot 1): contents match
  final commits, serial intact (matrix->mL9->tL9->FREE, no collisions;
  tL9 assumed-CONFIRM with cause stands, moot). memo closing drop-count
  self-inconsistent (says 5, names 6, files 6/6 rule). no action.
- bank-name datum: mL9 "bank 0e5d9667" is a FILE MD5 (union enc.c), not a
  commit — future banks cite both or say md5 explicitly.

## 5. COMMS-PROOF (ack<15s distribution from triples; bar verdict)

- sources: tmp/comms/ack-log.jsonl (base 105 + dispatch 18 + land 47 +
  2 live = 172; 67 R17 over base) + ack/*.json receipts.
- method: e2e = ack_ts - id-epoch for msgs, mtime-method for Q/drops
  (dispatcher convention); late/tail flagged by cause.
- dispatcher 18 (land recomputed): 18/18 sub-15s. slowest 1.984s
  (pre-BUS-UP announce). steady sub-1s.
- land-append 45 (EXCLUDED with cause): post-wrap tails 26x msgs (e2e
  990-14080s, arrived after dispatch wrap, acked at land ackd boot;
  contents land-triaged, serial intact; same class as R16's 11x tail) +
  19x drops (mtime-e2e 1150-13907s, same class).
- Q-r17-tL9-1 e2e 5s (watcher pre-stamp 03:25 adopted by land into triple;
  route memo, answered FORMAL).
- land live 3/3 sub-1s: LAND-UP e2e 0.777s + batch-DONE e2e 0.191s +
  LAND-DONE triple e2e 0.107s.
- live-shift combined: 22/22 sub-15s (dispatch 18/18 + Q watcher-stamp +
  land live 3/3). bar: PASS. COMMS-grade: A (bus worked while staffed;
  hunters self-routed clean after (0 lost, serial intact); land
  finish-route clean).
- bus state: already merged on lane-4 (r13-land); dispatch branch correctly
  parented pre-land, merged log-only (union, no clobber).

## 6. MERGES (this branch; HOLD rule: drops-only, lanes stay readable)

- c68a73932 tL9 SHIP D20 (port/src + staged bench + LANE, 45 files).
- e032636d3 matrix RANKED+PGO+R16-HOLD (pins-only + evidence, 821 files).
- 4380d1d87 memo beds+Q/A 2/2 FORMAL+drops x6 (bed-only + LANE, 0 port diff).
- 1896875c0 hunter drops x14 (mL9 2 + tL9 10 + matrix 2).
- c1714282c dispatch log (LANE + ack-log 18 + land-tail 47 + heartbeat).
- this parent: LANE + SKIPPED (S33 closed, S34) + land-gates1 drop + README
  R17 fold + tmp/r17land/ + LAND-DONE ack line.
- conflicts: 0 across all merges.
- NOT merged (HOLD, banked on lane): mL9 union 0e5d9667 (lanes/r17-mL9
  @9f7838f42; port/bench/air/r17mL9 + enc.c delta stay on branch). drops
  carry the verdict.

## 7. CITATIONS (every drop read)

- DROP-r17-mL9-air1/bytes1: USED (layout 0/24/0 + bytes recipe + HOLD frame).
- DROP-r17-tL9-shape1/drill1/census1: USED (shape artifact + D4 lead + kills).
- DROP-r17-tL9-air1-6/gate1: USED (STACK1 lottery band + D11/D16/D18 kills +
  D20 arc + gate numbers, all recomputed).
- DROP-r17-matrix-1-matrix: USED (RANKING frame, DIV md5, gap-pp apples).
- DROP-r17-matrix-2-pgo: USED (PGO 6/18/0, closer, sliver watch).
- DROP-r17-memo-pmu1-4/flood1-2: USED (mechanisms NAMED + R18 levers + kills).
- DROP-r17-land-gates1: LAND (this shift's live-gate record).

## 8. HYGIENE (with attribution)

- land wrote: NVME waves/r17-land/ only (gates.sh + airgates.sh + gates/
  + airgates/ + vfy scripts + TSV extracts + logs; WIPED post-push with
  all waves/r17-*/) + repo tmp/comms/heartbeats/STATUS-r17-land.md
  (record, allowed) + ack/triage runtime (ignored dir) + this branch.
  every shell exported TMPDIR=NVME.
- land did NOT write: /private/tmp (0 land files; present lzmesh* all
  pre-date shift: Oct 1-2 strays + R16 lzmesh-pub/r16*.txt/deadletter
  symlinks, untouched), darwin user tmp (11 stray .o Oct 1-2, untouched),
  NVME root (5 ws dirs, 0 loose files), repo tmp/ outside records.
- Air: batch payload (synced tree + land/ scratch); land/ + job logs
  removed post-pull, Air idle 1.13; synced tree left (workspace, no secrets).
- merges touch: tmp/ records + port/src SHIP + port/bench staged +
  port/README + air_matrix.sh pin only.
- prune (post-FF): r17 hunter worktrees (wt-r17-dispatch/matrix/memo/mL9/
  tL9) + wt-r17-land + waves/r17-{dispatch,matrix,memo,mL9,tL9,land}/ +
  dangling tmp symlinks. lane branches KEPT (HOLD bank + SHIP source).

## 9. CARRIES (see S34)

- banked union 0e5d9667 (5th-SEP hunt via memo R18 levers) + layout gate
  BEFORE any ship claim (standing rule now, proven cheap).
- YF-helper outline idiom (drain-hunt template) + jointly-dead census bed.
- flood-SIMD (~1-2%) + span bed OPEN + datum #3 (-S fold-check gates Air).
- tL9d OV sliver (PGO +4.9; matrix touch 739.64 exact) + PGO-stack closer.
- R18 matrix re-ranks onto D20 tip (ship landed).
