# COMPVERIFY-R21 — pair-provenance-replay pre-R12 + R12 skeleton (2026-09-17)

DUT: M36 tree (live portrepo == M36 pins: enc 5735/206343B, dec
1879/68842B). Fresh DUT rebuilt here via `make -B port_cli` in
round21/scratch-tree (exit 0, zero warnings, 109720 B). Oracle:
R11-frozen oracle_probe (sha 5bd4fef5...). Method: fresh script
(r21_redrive.py, this dir) + build+run only. No source edits. No
commits. No `make clean` on live tree.

WALL (sibling-only): LZMESH/ untouched (zero contact). Evidence
fabrication: none (all verdicts first-hand execs). Reads confined
to allow: COMPVERIFY-R20.md + Q8-ANSWERS.md + GAPLOG-u6y.md +
pair-prov record (audit-R28 T5, T5-section only) + its named pools/
recipes/pins (fuzzdec R10/R11 bins, pool jsonls, findings, vectors,
repros, redrive/char/drain/rev8/decfuzz scripts as recipe; NO
FUZZDEC verdict docs, NO other audits/rounds/lanes, NO u6z) +
M36-freeze (R20 bin-freeze + R11 bin) + lane decoder
(impldec/lzmesh_dec.c) + portrepo build files. Mailbox used ONLY to
locate the record path (no lane conclusions consumed).

## Task 1. PAIR-PROV-REPLAY: PASS 490/490 (F1/F2/F3 all green)

Record: audit-R28 T5 (cmp + fresh make -B + re-redrive 469+8+10+3;
expect 469 both-ok-equal + 8 both-refused + 10 ZA + 3 lineage-equal).

Step 1 (F1 oracle bit-copy): `cmp round10/bin/oracle_probe.frozen
round11/bin/oracle_probe.frozen` SILENT (34064 B each); sha256 both
= 5bd4fef5fccde465... == 5bd4fef5 pin. F1 PASS.

Step 2 (F3 fresh build): `make -B port_cli` from M36 tree in
scratch dir; `cmp` vs round11/bin/port_cli.frozen SILENT (109720 B,
sha 8fcc95b8... == M36 DUT pin); cross-pin: R11 frozen == R20
bin-freeze cmp-identical. Reproducible-build proof, no F3 note.
Port dec vs lane dec: 1 comment line differs (line 1317, wording
only, zero code delta) = u6y "1 comment residual" first-hand.

Step 3 (F2 re-redrive vs FRESH pair = fresh port_cli + frozen
oracle; DECODE_SIZE=raw_len+1024; `dec <sel>`; record classifier):

| pool | n | identical | diverge | record pin |
| 469 closure (R10-only) | 469 | 469 both-ok-equal (422 MUT + 47 VALID) | 0 | closure_r11.log EXACT |
| REV-8 regen | 8 | 8 both-refused (o=10 p=10) | 0 | rev8_r11.log 8/8 |
| ZA spot (10 smallest) | 10 | 10 ZA (o=0/len p=10, rows+order+lens EXACT) | 0 | char_r11.log 10/10 |
| R10 lineage R10R1/2/3 | 3 | 3 lineage-equal (31/64/63B EQUAL) | 0 | drain_r11.log EXACT |
| TOTAL | 490 | 490 | 0 | byte-identical verdicts |

Provenance extras (first-hand): mutant-byte regen from stable
seeds (seed_rng+mutate) == frozen R10 vectors 422/422, 0 diverge;
R10 repro sha16 3/3 + head24 3/3 match manifest (log's
"head=MISMATCH" = script sliced 23B vs 24B pin, checker artifact,
bytes pin-exact); symmetric R11-only rows = 0 (pin 0); R10/R11
finding counts 884/415 re-added EXACT. 0 crash/nondet/timeout in
~980 execs. Log: replay-r21.log. F2 PASS (zero verdict flips on
fresh DUT). Falsifiers F1/F2/F3: none fired.

Verdict task 1: replay CLEAN. Frozen-pair provenance holds on a
fresh M36 build: DUT sha<->M36 correspondence + oracle bit-copy
both proven first-hand, all 490 verdicts identical to record.

## Task 2. R12-SKELETON (PLAN ONLY — no run; u6z VERDICT gates R12)

Rescope (Q8 P1): oracle REFUSES frozen-count over-long on every
probed shape, M36 agrees -> R12 asserts REFUSE-EQUALITY
(port==oracle==REFUSE), NOT acceptance. Closes B2 as P1 (with
R21 task-1 provenance + u6z mechanism verdict).

GATE (u6z VERDICT must file first): (i) name R12 DUT (M36 if no
fix cut / M37 if cut + predicted deltas); (ii) disposition the
u=18 spot (document-diverge vs gate-equal); (iii) reconcile the
30-count (§B pins 29 visible legs vs Q8 "30/30" — runner freezes
list in R12 FLUSH1); (iv) pin-hygiene: M35-T5 12/12 NEVER pins
accepts on frozen-count ol (refuted-testable); R19 M35-accept
record stays question, not pin.

Battery (fuzzdec lane, R11-lineage):
A. Campaign rerun: SAME pools (shard0X.pool.jsonl) + SAME seeds
(seed_rng/OPS/muts=48/layers=1) + pinned oracle (5bd4fef5,
R21-proven bit-copy, run-only) + DUT per gate. Expect (DUT=M36):
findings == R11 415 carried set EXACT (drain-identity both ways),
added_r12 EMPTY (0-NEW GATE — any added row FAILS R12), sanity
109760, agree 27787/81558 EXACT, 0 crash/nondet/DIFF/REV. (DUT=
M37: u6z predicts deltas; provenance pre-gate re-runs first.)
B. B2 refuse-equality census (bytes pinned in q8/*.json):
6 replica-ol (FLIP u=04 + u19n24 u=02, x e01/e05/e09) + 12
twin-ol (FLIP-pos0 u=2,3,4,18 x3 sels) + 5 spot-ol (u=0,1,5,27,
254 e05) + 1 litpos-ol + 1 n44-ol (u=08) = 25 unique ol shapes
(+ 4 Q8 redrive legs; reconcile to "30" per gate) -> assert
port==oracle==REFUSE (rc 10/10) EVERY leg. Controls (must hold):
7 natives ACC byte-exact (FLIP/u19 x3 + n44) + tw4-twin ACC
EXACT + tw2/tw3-twin ACC INEXACT w/ pinned 31B outputs.
C. u=18 twin spot (1B minimal form, hex pinned in twins.json,
x3 sels): RECORD port vs oracle, gate NOTHING. KNOWN DIVERGE:
port ACC (R20) vs oracle REF (Q8 §e) — fail-open direction,
lane-owned; also bounds S4.4 C17 clamp (+14 no-clamp).
D. REV-8 standing: regen 8 via rev8_r11 recipe -> 8/8
both-refused (4th leg R9->R10->R11->R12; any open FAILS R12).
E. Pre-gate: pair-prov-replay (task 1) PASSES on R12 DUT before
campaign (DUT=M36: this R21 result carries; DUT=M37: re-run +
re-pin DUT sha + re-verify oracle cmp).

Procedure/pins: DECODE_SIZE=raw_len+1024, `dec <sel>` contract,
classifier = decfuzz_r11.classify (rc0 ok / rc10 refused).
Logs mirror R11 names (campaign/closure/drain/added/char/rev8).
Oracle budget: local frozen binary (~223k execs + ~100 B2 legs;
Q8's 200 was Q8-task-scoped, not a campaign quota).
NOT in R12: CC-legal accept battery (u6y lenc+=4 6/6 stays impl
lane; possible R13), (floor,cap) sweep (confirmatory carry),
M35-T5 re-measure (bases out-of-wall).

Verdict task 2: skeleton COMPLETE, R12 not run (gated).

## Task 3. VERDICT-LINE

Replay clean? YES — 490/490 verdict-identical, 0 diverge, F1/F2/
F3 all PASS, 0 crash/nondet. R12-ready? READY-TO-RUN modulo gate:
skeleton complete, provenance pre-gate GREEN on M36, pools/seeds/
oracle/DUT all pinned — but R12 must NOT run until u6z VERDICT
files (DUT naming + u=18 disposition + 30-count reconcile owed).

Gaps (lane-owned): u6z VERDICT (gates R12); Q8 30-count recon
(29 legs visible in jsons); u=18 fail-open root-cause (port ACC/
oracle REF minimal-form); R19 M35-accept record question; M35-T5
12/12 revision (refuted-testable); CC-legal accept battery (R13
candidate); (floor,cap) sweep carry; T5-FROZEN hygiene carry.

VERDICT (R21): PAIR-PROV-REPLAY PASS 490/490 pre-R12 + R12
refuse-equality skeleton filed, gated on u6z.
