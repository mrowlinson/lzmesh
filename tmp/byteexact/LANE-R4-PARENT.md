# LANE-R4-PARENT (R4 land: decres + enc5 union; PROGRESS-SHIP)

verdict: PROGRESS-SHIP | base: lanes/lane-4 @88cda9ac1
branch: lanes/r4-land | worktree: tmp/wt-r4-land
style: caveman. fragments. numbers-first.

## 0. HEADLINE

- SHIPS (2): r4-decres (dec.c +162/-0, 5fa2dea5) + r4-enc5 (enc.c
  +49/-1, f4cc2699). union +211/-1, files disjoint, zero conflicts.
- Air union gate n=70: 4 SEP opt-faster, 20 OV, 0 SEP-slower.
  top-5: text L9/L5/L1 dec +16.0/+16.3/+15.3 SEP; mixed L9 enc
  +0.2 OV (no bet); mixed L5 dec +11.9 OV suspect-opt:run2 (no
  claim). text L5 enc +2.8 SEP (enc5 shows on text at n=70).
- Bytes: FULL base-vs-union direct 57904 NEW=0 (see sec3);
  smoke 1232/0; units 1076/0 x2 (default+scalar).
- KILLS at land: none (HOLDs carry, not killed). DROPS: enc9text
  (HOLD, 0 SEP), enc0 (HOLD, 0 SEP), enc9mix (never ran).
- Memo: NOT merged (bed-only, no merge recommendation; left on
  lanes/r4-memo, referenced here).

## 1. COLLECTION (committed-only; all worktrees clean, 0 uncommitted)

| lane | SHA | verdict | port delta |
|---|---|---|---|
| r4-decres | 29846af98 | SHIP | dec.c +162/-0 |
| r4-verify | 6e70c4583 | PASS (on decres) | none (evidence only) |
| r4-enc5 | 054e6db10 | SHIP-CANDIDATE (sec9) | enc.c +49/-1 |
| r4-enc9text | bd3929be1 | HOLD | enc.c +49/-12 |
| r4-enc0 | bf7f5e073 | HOLD | enc.c +9/-2 |
| r4-enc9mix | 88cda9ac1 | never ran (== base) | none |
| r4-memo | b321eab4a | beds, no merge rec | census flags (bed-only) |

- Worktree dirt audit 7/7 clean (status empty). enc9mix scratch
  tmp/r4enc9mix/ EMPTY (created, never used). Uncommitted: NONE.
- r4-c2push (b4b01c8e9, Q4-remine merges) out of R4 scope. ignored.

## 2. GATES (each SHIP-CANDIDATE, head-vs-base, first-hand)

### decres 29846af98: PASS

- union: 99 files +12633/-0, 0 deletions union-wide (numstat).
  dec.c md5 5fa2dea518009c8d8fd075109ccf2aaf EXACT; enc.c
  1cdcc2a9 untouched. matches LANE-R4-DECRES + LANE-R4-VERIFY sec1.
- verify PASS @6e70c4583 read first-hand: 11/11 gates PASS
  (union/hunk/n35/n70/units-x2-both-trees/smoke/failparity/
  FULL-setdiff/tier-math/0-slower). n35+n70 cmp byte-EXACT reruns;
  FULL 57904 NEW=0 FIXED=0 live-rerun both sides (timeouts
  resolved x6); mixed-L5 NO CLAIM adjudicated (n70 OV governs).
- prescreen (ship's Air n35/n70): 5 SEP (text dec
  +15.7/+15.9/+16.3, mixed L5/L9 +12.0/+13.7), 0 SEP-slower.

### enc5 054e6db10: PASS

- union: 151 files +28659/-1 (the -1 = enc.c arm delete).
  enc.c +49/-1 md5 f4cc2699542c45548918d829d67b01c3; dec.c
  1b83ad31 untouched. matches LANE sec9.
- FULL-attr PROVEN first-hand: enc5's committed 90 ENC_DIFF rows
  == verify's independent base-90 row-exact (canonical JSON
  sort-diff IDENT, incl s21-alpha-e05 p_sha 84f01ef2 = LANE
  spot). FULL NEW=0 by cross-branch evidence.
- HOLD 3008/0 PASS + FRESH 3008/0 PASS (committed summaries +
  holdfresh log, base-vs-new tier full). smoke 1232/0 PASS.
- units: 1076 ^PASS x2 (default + scalar), fail=0 (only XFAIL
  lines), warn=0. 4-metric R3 parity per LANE sec9.
- prescreen (committed cmp.txt, Air n=6): 2 SEP opt-faster
  (mixed L1 +1.3, L5 +2.0), 22 OV, 0 slower. caveat recorded:
  L1 SEP sits on provably untouched arm (n=6 noise admits);
  L5 +2.0 weak. gate must confirm -> CONFIRMED at n=70 on
  text L5 enc +2.8 SEP (sec4). mixed L5 enc +2.7 OV run2
  (signal present, unclaimed).

### DROPS (HOLD, carry to R5; not kills)

- enc9text bd3929be1: F2 store-load-fuse +49/-12. bytes green
  (18800 DIV=0, units parity). Air n=15: 0 SEP / 4 OV (text
  L9 enc -0.8 OV). HOLD: correct, no effect. carry: F2 code
  + h1-demote kill (ANSWER-2 counterexample) + take census.
- enc0 bf7f5e073: C-ZERO zero-lanes delete +9/-2. FULL/HOLD/
  FRESH NEW=0 + units 4/4 + smoke x2. Air n=25: 0 SEP / 8 OV
  (prizes +0.2/+0.5 OV). HOLD: exact, prizeless at n=25.
  carry: C-ZERO + C-PUT fallback (pads 2-fire wrinkle) +
  keep-path census.
- enc9mix: filed QUESTION-r4-enc9mix-1, got ANSWER-r4-enc9mix-1
  (L9 takes differ ~13-15%, reach huge), never ran (branch ==
  base, scratch empty, claim stale). carry: Q/A + mixed-L9-enc
  (#4 gap, untouched by R4 ships).

## 3. UNION GATES (local, land worktree, first-hand)

- merge: `git checkout 29846af98 -- port/src/lzmesh_dec.c` +
  `git checkout 054e6db10 -- port/src/lzmesh_enc.c` onto
  88cda9ac1 (R3-land source-only precedent). disjoint files,
  no conflicts. staged md5s == ship md5s byte-exact.
  enc5 hunks @@11573 (h1only helper) + @@13151 (peek site):
  L5-scoped, L1/L9 arms untouched per LANE proof.
- build: rc=0 warnings=0 (-Wall -Wextra). base CLI (git-archive
  88cda9ac1 port/) rc=0 warn 0. scalar build warn 0.
- smoke (tier smoke vs fresh oracle): 1232 cells fail 0 PASS
  (43.5s).
- units: default 1076/0/6/6 (PASS/FAIL/XFAIL/XPASS) rc=0;
  scalar 1076/0/6/6 rc=0. exact R3 4-metric parity.
  (rebuilt default port_cli after scalar pass for gates below).
- oracle note: toolchain UUID deterministic per output basename
  (proven: `oracle_probe` basename -> 5bbada94 x3 independent
  builds; other names differ). land oracle 5bbada94 ==
  enc0's committed binary byte-exact, both fresh cc -O2 from
  committed 97-line dlopen probe (no port includes). valid.
- FULL base-vs-union DIRECT: 57904 cells, fail 0, buckets {},
  2108.2s, verdict PASS (--timeout 300, load ~74-183, zero
  timeouts, zero reruns). NEW=0 CLEAN. driver log +
  summary.json in tmp/r4land/ (findings.jsonl empty).

## 4. AIR GATE (union, n=70, gate remote, first-hand)

- claim: main tmp/CLAIM-air-slot.md held 04:17Z->pulled.
  prescreen claims: none. box idle (load 1.2, Backblaze procs
  present-but-idle). gate remote job finished(exit 0) before.
- script: port/bench/air/r4land/r4land-gate.sh (committed
  8a858da8f; r4ab.sh pattern + air_matrix guards: serial-slot,
  UNION pins dec 5fa2dea5/enc f4cc2699, BASE pins dec
  1b83ad31/enc 1cdcc2a9, corpus pins, builds warn-fatal,
  BINS-DIFFER-OK, quiet-wait + 60s cooldown, A/B RUNS=10
  REPS=7 all 3 corpora, cmp.py).
- submit pid 82010 exit 0. remote: SLOT-OK, PINS-OK,
  CORPUS-PIN-OK, UNION-BUILD-OK rc=0 warn 0, BASE-BUILD-OK
  warn 0, BINS-DIFFER-OK, quiet try-0 load1=1.35.
- GATE.log: 20/20 gate PASS, 20 exit=0, 20 rows=168,
  pin taskpolicy-t0l0 uniform, 0 EGATED/FAIL/TRIP (one
  "force=0" header match only). load1 1.22-1.28.
- cmp (remote) + local recompute from pulled TSVs: BYTE-EXACT
  (diff empty). evidence tmp/r4land/air/gate/ (20 TSVs + 20
  logs + GATE.log + build logs + cmp.txt). remote outputs
  surgically removed (ab/ + bench-base/bench-new); pushed
  tree + script left.
- verdicts: 4 SEPARATED (all opt-faster), 20 OVERLAP,
  0 SEP-slower anywhere.

ships table (uplift vs base @88cda9ac1, n=70/70, SEP unless noted):

| top-5 cell | regate gap | union uplift | verdict |
|---|---|---|---|
| text L9 dec | -83.3% | +16.0% | SEP (decres) |
| text L5 dec | -83.0% | +16.3% | SEP (decres) |
| text L1 dec | -82.0% | +15.3% | SEP (decres) |
| mixed L9 enc | -77.5% | +0.2% | OV (no R4 bet) |
| mixed L5 dec | -77.3% | +11.9% | OV suspect-opt:run2 (no claim) |

- non-top-5 SEP: text L5 enc +2.8% (enc5 C3 shows on text).
- mixed L5 enc +2.7 OV suspect-opt:run2 (enc5 prescreen
  SEP +2.0 unconfirmed at n=70; signal present, unclaimed).
- suspect-opt:run2 dissected (mixed L5 dec): opt run2
  146-167us vs opt runs 1/3-10 125-146us; base runs flat
  145-162us all runs. run2 = slow opt-side outlier widening
  the opt band down -> OV. 9/10 opt runs uniformly faster
  than base. real signal, rule OV, no claim. same shape as
  decres n70 suspect-opt:run1. mixed L9 dec (+13.4) + mixed
  L1 dec (+10.7) same run2 story.
- attribution clean by construction: text-dec wins = decres
  (enc5 cannot touch dec paths); text-L5-enc = enc5 (decres
  cannot touch enc paths).

## 5. GRADE

- rule: PROGRESS iff >=1 SHIP + >=5pp on a top-5 cell.
- ships: 2 (decres, enc5). top-5 SEP >=5pp: 3 cells
  (+16.0/+16.3/+15.3). 0 SEP-slower anywhere (24 cells).
- GRADE: PROGRESS-SHIP.

## 6. Q/A MAILBOX (10/10 filed + answered; force-added here)

| Q | need | A verdict |
|---|---|---|
| r4-decres-1 | replay census cross-check | lit-run owns (run<=1 94-99.6/78-95); rep dead <1.5%; mixed d1 44% bytes |
| r4-decres-2 | confirm load-bearers + PMU | ALL lane numbers CONFIRMED; PMU prices fast-loop ~46% branches |
| r4-enc0-1 | L0 census | keep-path 100% (10/10 HUF, TIER-2 margins 33-47%); decline spend 0; pads 2 fires mixed |
| r4-enc0-2 | oracle L0 blocks | oracle L0 IDENT port block-for-block; 0 COMP/RAW divergences; nowhere near RAW edge |
| r4-enc5-1 | C3 prize size | C3 prize CONFIRMED (kill==t5+t3 exact, 0 exc/37379; text 32k vs mixed 5.7k evals) |
| r4-enc5-2 | fallback sizing | C4 dead, K2 small, want-front dead; all weak; scope C3-variants |
| r4-enc5-3 | C5 cut-scan iters | C5 DOA (cuts==NULL always, prize 0); do not cut |
| r4-enc9mix-1 | mixed-L9 take census | L9 takes differ ~13-15% positional; oracle reach huge (52% past 4K) |
| r4-enc9text-1 | text-L9 take census | L9 takes differ ~12%; per-pos drain == per-take cost (8.1 B/take, no lit amortization) |
| r4-enc9text-2 | h1-demote safety | strict-cascade LOAD-BEARING; h1-demote unsafe blanket (winner flip proven) |

- consumed: decres-1/2 + enc0-1/2 + enc5-1/2/3 + enc9text-1/2 by
  their lanes (see lane files); enc9mix-1 UNCONSUMED (lane
  never ran) -> carries to R5 with the Q.
- Sep-24 files (LANE-R4.md, QUESTION/ANSWER-R4-1/2/3) untouched
  in main dirt, not landed here.

## 7. KILLS / CARRIES (SKIPPED.md entries landed alongside)

- KILL-at-land: NONE this round (no SHIP-CANDIDATE failed gates;
  HOLDs are carries, not kills).
- carry enc9mix kill-attempt: filed Q1, answered, 0 code, branch
  == base, scratch empty. reopen: staff mixed-L9-enc lane.
  source: main QUESTION/ANSWER-r4-enc9mix-1 (landed here) +
  lanes/r4-enc9mix (empty) + stale main CLAIM (removed).
- carry enc9text F2: bytes-green fuse, Air no-effect. reopen: a
  prize-bearing L9 mechanism (takes differ 12%; drain cost
  modeled). source: lanes/r4-enc9text @bd3929be1.
- carry enc0 C-ZERO/C-PUT: exact delete, prizeless at n=25.
  reopen: bigger L0 prize or finer timer. source:
  lanes/r4-enc0 @bf7f5e073.
- carry mixed-L5-dec SEP: +11.9 OV run2-outlier (9/10 runs
  faster). reopen: cleaner n=70 re-gate in R5. source:
  tmp/r4land/air/gate/ TSVs (landed here).
- carry mixed-L9-enc (#4 gap): 0 R4 bets. reopen: R5 flagship.
- nits (no action): decres LANE "seeds 0-77" off-by-one (0-76);
  enc5 LANE title says HOLD (sec9 SHIP-CANDIDATE governs);
  enc5 ship scalar log +3 echo lines (verify reconciled).

## 8. MEMO (lanes/r4-memo @b321eab4a: NOT merged)

- beds + rigs + run logs for 10/10 Qs. port/ delta +932/-60
  (census flags -DLZMESH_R4MEMO_CENSUS=1 /
  -DLZMESH_R4MEMO_DEMOTEH1=1 + env gates). flag-off FULL-ident
  12/12 claimed (commit msg) but NO merge recommendation in
  tmp/r4memo (grep recommend/merge/ship: 0 hits) and bed code
  is not ship code. rule: merge ONLY if zero behavior delta
  proven AND memo recommends -> NEITHER met (no rec).
- left on branch + referenced. census reusable for R5 via
  branch checkout. answers (derived beds+numbers) landed in
  tmp/hints/answers/ here.

## 9. LAND RECORD (fill at land time)

- land: FF lanes/r4-land -> lanes/lane-4 (lane-4 tip ==
  r4-land tip at land; SHA in land reply; README cites
  fold-evidence commit 774e0c7).
- files: port/src/lzmesh_{dec,enc}.c (union) +
  port/bench/air/r4land/{dec,enc}-base.c + r4land-gate.sh +
  tmp/byteexact/LANE-R4-PARENT.md (this file) +
  tmp/{queries,hints/answers}/ (10+10 wave files) +
  tmp/SKIPPED.md (R4 entries) + tmp/r4land/ (union gates +
  Air TSVs + fold evidence) + port/README.md (R4 fold).
- README: R4 fold (fresh n=70 union port + piped Apple +
  PGO re-measured; CURRENT numbers only). fold script
  r4push/foldr4.sh (foldr2.sh adapted, R4 pins) + evidence
  tmp/r4land/fold/.
- export: port/release/export.sh from tip twice-identical
  (tree-sha256 recorded) + public push (gh clone -> cp ->
  commit -> push; clone-verify TREES-IDENTICAL).
- public SHA: in land reply (mirror commit after push).
- cleanup: main tmp/CLAIM-r4-*.md + air-slot removed; main
  .easy-ssh.conf + tmp/AIR-OFFLOAD.md restored from tip;
  superseded main LANE-R4-ENC0/ENC5 + r4enc9text-RESUME
  removed (branch versions authoritative). R4 worktrees
  NOT pruned (R5 may adopt). all other main dirt + Sep-24
  files untouched.

## 10. NEXT (R5 seed)

1. mixed-L9-enc flagship (untouched #4, -77.5%): ANSWER-1s
   give take census + drain cost model; F2 dead, need fresh
   mechanism (take-identity 12-15% positional says L9 index
   work changes takes: price it, don't delete it).
2. mixed-L5-dec re-gate (clean run; +11.9 signal unclaimed).
3. enc0 L0: C-ZERO carried; keep-path 100% proven both
   sides; next bet needs >n=25 resolution or bigger prize.
4. memo census branch reusable as-is for R5 beds.

