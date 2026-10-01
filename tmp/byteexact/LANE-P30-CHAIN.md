# LANE-P30-CHAIN (W9 chain-delete SHIP + g6big/skipback DOUBLE-KILL)

lane: p30-chain | base: lanes/lane-4 @e4d30839 (tip verified, drift 0;
  main worktree carries unrelated staged deletions — worktree cut from
  the COMMIT, unaffected)
branch: lanes/p30-chain (port/ @5320b78e + evidence, this filing)
box: counts/beds LOCAL; byte gates + timing Air M1 (easy-ssh submit, serial)
TARGET: in-process text gap via (1) CHAIN-DELETE + (2) G6BIG adjudication.
style: terse, numbers-first. sizes/pins unchanged.

## 0. HEADLINE (ship/kill per step, Air-gated)

- CHAIN-DELETE: SHIP. Air n=70 vs base: 1 SEP (text-L5 enc +1.1%
  opt-faster), 23 OVERLAP, 0 slower (load 1.44-1.57, 0 refusals).
  FULL/HOLD/FRESH NEW=0 FIXED=0 x3; fresh findings byte-identical.
- G6BIG adjudication: KILLED twice (prize + safety). No diet built.
  Prize: bigint+sbint/enc = 0+0 text / 5+5 mixed / 0+0 zeros (<=150ns
  vs n=70 bands +-10-30us, 200-600x below resolution). Safety:
  ANSWER-p30chain-1 proves big-interior reads 24,806x strict h-wins
  w/ oracle transfer — skip is a fragile small-table cover bet.

## 1. Step 1: CHAIN-DELETE (verify-0 + delete + gate)

Verify-0 (LOCAL, tmp/p30chain/qpick_full.tsv): forced-QPICK=1 vs base
bytes 0/12784 DIV + 0 W9TAKE total on the FULL battery set (seeds
0..16 x e00,e01,e05,e09). Memo's 0/1883 zero holds at FULL scale.
Mechanism (structural): qlink never written since P23 V5
(w9_prev_record deleted; memset-EMPTY only) => walk loop body
unreachable by construction; qpick default 0 => unarmed path never
allocated qlink since P16 QNULL.

Deletion (port/src/lzmesh_enc.c +21/-140, one file): W9 walk block +
W9Q trace block + qpick/qtrace/taketrace fns + qlink field/alloc/
memset/frees + sprev threading (slot_best/u37_best signatures +
2 call sites). YF kept verbatim. Tombstone comments cite beds.
Default-path allocs + OOM shape identical (verified by inspection;
FULL gate decides). Confined: no W9 refs outside enc.c (grep);
nm: 0 W9 syms; __TEXT -1840B (-0.9%).

Byte gates (Air, all GREEN): oracle-gate 12/12 (pin-set P29);
builds rc=0 warn=0 x2; units 1076 PASS rc=0 x2 x {default,scalar};
FULL(17/0) 12784: base 0 / cd 0 fail; HOLD(4/17) 3008: 0 / 0;
FRESH(4/21) 3008: 5 / 5 (standing alphabet ENC_DIFFs, findings files
byte-IDENTICAL); newdiff NEW=0 FIXED=0 all 3 tiers. enc-sha16:
base 747384afb4b1282e (= P29 ship) / cd 17b62bddeb301b56.
Local pre-gate: chaindel vs base FULL 12784 DIV=0; big-12 12/12 IDENT.

Timing (Air gated n=70 = RUNS-10 x REPS-7, protocol v2, pin
taskpolicy-t0l0 both sides, 0 refusals, 120s cooldown, raw TSVs filed):
base-vs-cd (load 1.44-1.57): 1 SEP / 23 OVERLAP / 0 slower.
 text enc L0 -0.0 OVER / L1 -0.1 OVER / L5 +1.1 SEP / L9 +0.0 OVER.
 mixed enc L0 +0.0 / L1 -0.1 / L5 +1.5 OVER / L9 +0.8 OVER.
 dec all +0.0-1.0 OVER (untouched path). zeros-L5 +5.0 OVER =
 timer quantization (bands 2976-3125 both sides), not signal.
 Caveats: FULL-cd wall 1192s vs FULL-base 304s (Air box noise mid-run,
 load spike to ~3.9 with no competing job; bytes unaffected, timing
 phase quiet 1.44-1.57 with its own load gate). zeros-dec L0 n=67/66
 (filtered reps, OVERLAP, same as P29).

## 2. Step 2: G6BIG adjudication (prize-size; build iff real) — KILLED

Prize bed (LOCAL, tmp/p30chain/{mkp30prize.py,prize_full.tsv}; counter
probe, T2-interior = full runlen>=2): skippable stores/enc on the
GATED corpus: text-256k 0+0 / mixed-128k 5+5 / zeros-64k 0+0
(bigint+sbint). FULL-wide (6392 e05+e09 cells): big 632/112722
(0.56%), sb 38567/8332645 (0.46%); max cells off-corpus
(s15-n262144-alphabet: bigint 161 e05, sbint 5998 e09).
Probe validated: text g6int=3684 = ANSWER-p29mf-1 T2-interiors.
Side findings: e09 never calls G6 stores (tables via i5 paths);
zeros: zero stores of any kind.
Verdict: prize <= ~150ns/enc vs enc times ~ms and n=70 band
half-widths ~10-30us => unmeasurable at any gate. No diet built
(check cost on 830 mixed big-calls alone exceeds the 5-store prize
~40x). Kill stands on prize alone; safety unbedded-at-FULL (moot).

Safety triangulation (ANSWER-p30chain-1, consumed): big-table
interior residents CONSUMED 24,806x strict h-wins w/ oracle transfer
(witness s03-n53-alphabet-e05 take#3; 320,942 IDENT tier-plausible).
g6big-skip 0/758 survives only via small-table cover over 320k+
takes. Boundary-duel take-cover: 1 hit (rc-per-d16-L8192-emb-e09
DIV, port-side). Memo NEEDS: N1 FULL gate honored (step-1 gated;
step-2 unbuilt); N2 PMU no-PMU noted.
ANSWER-p30chain-2 (skipback-2 transfer) OPEN at finalize (record-only;
kill stands on prize + ANSWER-1).

## 3. Mailbox

- QUESTION-p30chain-1 (g6big take-source decode) -> ANSWER-p30chain-1
  (consumed sec2). QUESTION-p30chain-2 (skipback-2 transfer) -> OPEN
  (record-closing; parent routes on arrival). Re-checked answers/
  <=15min through finalize (Q/A 1/2 closed, 2nd non-blocking).
- NEEDS honored: N1 FULL gates; N2 PMU unavailable noted.

## 4. Files

- port/src/lzmesh_enc.c (+21/-140).
- tmp/p30chain/{qpick_full.py,qpick_full.tsv,cmp_full.py,mkp30prize.py,
  prize_full.py,prize_full.tsv} + air/{air-run.log,cmp-base-cd.txt,
  oracle-pins.txt,out/...} (20 raw TSVs + summaries).
- tmp/byteexact/LANE-P30-CHAIN.md (this file). Mailbox: Q-p30chain-1/2
  + PARTIAL-p30-chain (main tmp/, parent force-adds at land).

## 5. Repro (Air)

job dir p30chain-job (base/ + cd/ port trees, diff = enc.c only,
cd-enc cmp-identical to lane file; oracle_probe.c built on Air;
vecfixtures/ explicit ship — vectors/ is rsync-excluded): easy-ssh
submit "cd p30chain-job && sh run_air.sh >air-run.log" (~1.5h wall:
oracle-gate + build/units x2x2 + FULL/HOLD/FRESH x2 + n=70 x1),
pull air-run.log + out/ + GATE.log, remote cleaned. Job pid 4591
rc=0 (first submit pid 81642 killed: staged trees lacked unit
fixtures — vectors/ is rsync-excluded; fixed via vecfixtures/
explicit ship). Load: batteries noisy (~3.9 spike, no competitor);
timing quiet 1.44-1.57.

## 6. APPLIED-HINTS

- HINT-P29-MFCHAIN sec1 (chain-dead 0/1883+0 takes; deletion pointer).
- ANSWER-p29mf-1 sec3 (g6big 0/758 + skipback 2/758 crumbs).
- ANSWER-p30chain-1 (big-interior reads proven; cover-bet reading).
