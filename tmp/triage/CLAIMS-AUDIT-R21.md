# CLAIMS-AUDIT-R21 — Q6/u33 cross-verification (2026-09-17)

Scope: (1) Q6 rigor per-answer; (2) Q6<->u33 consistency; (3) Q6<->
census reconciliation; (4) u34-attack validity; (5) ONE refutation
experiment. Method: read_file ONLY (Q6-ANSWERS, GAPLOG-u33,
Q4-ANSWERS, HUF-CENSUS-R1, REFRESH20-NOTES, CLAIMS-AUDIT-R20,
MAILBOX tail). REFRESH21-NOTES ABSENT (ENOENT, no round yet). No
.c, no base search, no commits.

## 1. Q6 rigor (per-answer: measured vs inferred, budget, minting)

Budget: 2374 = 13+1049+300+389+279+75+264+5. Arithmetic VERIFIED
term-by-term. <=6000 MET with 60% headroom. Enc uncounted per Q3
precedent (carried honestly, stated). 0 crash/nondet incl D1
island re-run identical. Budget HONEST.

(a) R-081 edges e01/e05/e09: measured core UPHELD. 24-cell
byte-identity (L1==L5==L9, 8 u x 3 sel), sharp 1-step RAW->COMP
edges, e00-parity repro (u8 n65 RAW71/n66 HUF67 = Q4a exact),
lit-RAW at litc=14 AND 26 (q6a-u14/u26 m1=0) — all MEASURED.
"NOT the e00 table" consistent with Q4a (different lane/table).
FLAGGED: "first-HUF: NONE <=4000 in ANY cell" rests on a COARSE
grid (8..608 + 800/1200/2000/4000 extensions; step size unstated
in ANSWERS) — and Q6 itself discovers narrow HUF islands/holes
elsewhere ((c) u14 75..78/79..81; (e) @64/@68/@70). A coarse grid
can step over a narrow island. The non-existence claim is
grid-relative, but "Periodic never HUFs" is written universal.
DOWNGRADE: "no HUF on sampled grid <=4000" — dense-sweep proof
owed (§5 experiment). The R-081 datum (counts never gate
lit-HUF) stands regardless (positive attestation, not
non-existence).

(b) text classes: minima MEASURED (T2 75/76B all sels; T1
114/115B; T4 L1-84/85 vs L5-110/109; direct RAW->HUF flips, gap
windows pure RAW). Mechanism "match-finding delays lit-HUF
onset" is INFERENCE from tc1/dc0-vs-tc8/dc7 contrast — plausible,
count-supported, honestly presented as rule. Two overclaims:
(i) T3 "permanently RAW" from n<=264 + 400/600/800/1200 samples
— "permanent" extrapolates past 1200 unprobed; the entropy
argument (table > 8n always) is THEORY, not measurement.
DOWNGRADE -> "RAW at all probed n <=1200 (both seeds); permanence
inferred". (ii) "Minimal text-bearing ACCEPTED HUF: T2 n=75" is
min-over-4-minted-textures, fine as stated (no global word used).
UPHELD with (i) downgraded.

(c) litc sweep: u14 island/hole/upper (75..78/79..81/82+) FINE-
swept + D1 re-run deterministic — MEASURED, Q4a-u14 correction
honest and load-bearing (bisect caught upper edge only; lesson
for all Q4a rows: single-edge bisect ASSUMES monotonicity — other
u's re-checked CLEAN in D2, so contained). C2 (novel trail, RAW
to litc>=24) and C2b/D3 (cycling trail, HUF at litc15, match-
absorb R9+ to fixed 39B) MEASURED. k-gate MECHANISM ("lit-leg
DISTINCT count k, not litc, gates lit-HUF") is INFERENCE from the
C2-vs-C2b contrast — well-supported (same TIER point 47B as
Q4b-D2 corroborates the family identity; R6-vs-R7 skew detail
honest) but k is a correlational proxy for unpinned S5.5
bits>=8n accounting (Still-OPEN #3 admits this). UPHELD as
mechanism-PROBED, not mechanism-PROVEN. Rule-for-u33 ("gate on
(family,k), never litc alone") licensed as gating heuristic.

(d) HUF x rep-chain: D-leg1 60/60 COMP non-HUF MEASURED; D-leg2
4/4 + D-leg3 8/8 refuse MEASURED; ib-low3 SAME tolerance
MEASURED (extends Q4c-H1 to L5 shape). Overclaim breadth:
"Huffman changes NOTHING about TRAIL/TC1/TC2 acceptance",
"no cross-verdict exists", "mutually exclusive" — from 2 forge
bases + 1 rep family. DOWNGRADE universals -> "on tested
families/bases; disjoint zones attested, exhaustiveness not".
Still-OPEN list does not carry this caveat — ADD it.

(e) smallest HUF: 43B e00 floor (uniform + skewed u2/u3, F2 n41
RAW both) MEASURED over probed families; Still-OPEN #4 honestly
admits other textures unprobed below 42 — but the verdict line
"smallest HUF 43B global" drops the qualifier. DOWNGRADE
"global" -> "min over probed families (uniform + skewed u2/u3)".
Lane 63B (LCG-u8 n62, onset EXACT n=62 in all 6 cells, RAW@61)
MEASURED; oscillation holes MEASURED (4th family). "Lane min
63B" OVERSTATES against census (n52/n56 lane HUFs footer-
attested — §3). DOWNGRADE -> "grid min (LCG-u8/u12)". Golden
blobs (win63-e05 + win43-e00, full hex + src62 hex, RT-OK)
SELF-CONTAINED and constructible from the ANSWERS file alone —
this file is the wall-legible vector u33-B1 needed. UPHELD, highest
value in the batch.

Minting/wall-clean: fresh-harness/zero-prior-rig-reads/every-base-
RT-verified is CLAIMED in-header; probe scripts sit outside my
read-allow (same wall u33 hit), so minting hygiene is UPHELD-AS-
CLAIMED, not independently verified. Mitigating: the two golden
vectors need no trust — full input+output bytes in-file,
reproducible at the merge battery. No laundering signal visible
in-file (deterministic mint recipes named: ucycle/LCG/T1-T4).

### Task-1 VERDICT: budget HONEST; measured cores UPHELD across
(a)-(e); 5 DOWNGRADED labels (a-never, b-permanent, d-universals,
e-global, e-lane-min); 2 inferences held as PROBED not PROVEN
(b-delay-mechanism, c-k-gate). Still-OPEN list honest but
incomplete (missing d-exhaustiveness caveat). No fabrication
signal; overclaims are label-breadth, not data.

## 2. Q6 <-> u33 consistency (both directions)

Non-transfer CORROBORATED (u33 -> Q6 confirms). u33 Task-1
argued the e00 RAW/HUF edge is a no-match-parse artifact that
does not transfer to lanes, citing Q4b-C3 (low-u periodic ALL
COMP NON-HUF at n60/100). Q6(a) measures exactly this at
e01/e05/e09: periodic per-u table RAW->COMP(non-HUF) only, zero
HUF on grid <=4000, single-match parse pins litc==u, u<=26, 3
sels. u33's proof basis UPGRADES from Q4b-C3 (2 u x 2 n, L5
only) to Q6(a) (8 u x dense+extended n, 3 sels). The triple-
countermanded e00 rejection and the L0-COMP ticket (#26) stand
strengthened, not weakened.

Q6(a)-vs-Q4a "NOT e00 table": CONSISTENT. Different lane,
different parse (match vs no-match), different table. Q6's e00
parity repro (u8 n65/66 = Q4a exact) cross-validates both
batches' harnesses rather than conflicting.

litc/HUF-onset: APPARENT tension RESOLVED in u33's favor. u33
carried "true minima (u=2,n=42) e00 / litc=14 e05-fam" shorthand
(from Q4a inventory + Q4b-D2). Q6(c) shows litc=14 is HUF in
D2/D3 but RAW in C2 and q6a-u14, and litc=24/26 RAW attested —
naive "litc>=14 -> HUF" gating would MISFIRE. This CONTRADICTS
the shorthand but VINDICATES u33's operative reasoning: u33 never
built on litc=14 (B1 no-pick, EXACT-gate anti-extrapolation,
B4 gating-data-owed). Q6 proves B4 was NECESSARY — the gating
data u33 waited for (family-conditioned onset) is real and
nontrivial. Action: RETIRE "litc=14 e05" shorthand everywhere;
replace with Q6 rule (family, lit-leg k) + margin.

u33-B1 (no constructible in-lane cell): RESOLVED by Q6 for the
next round, not refuted for its round. u33 correctly reported
Q6-ANSWERS ABSENT and proceeded on Q4a; its B1 verdict was true
on its read-allow. Q6 now publishes the e05 n62/63B lit-only HUF
with full input+output bytes in read-allow — a measured-ACCEPT
in-lane constructible cell. u34 inherits no B1.

u33-B2/B3/B4: B2 (no packer, six subsystems) STANDS — Q6 builds
no packer. B3 (byte-identity unprovable in-wall) STANDS — Q6
vectors still need merge-battery oracle legs. B4 (sequencing +
owed gating data) PARTIALLY SATISFIED: higher-u onset (partial:
u<=26 periodic + text; u>26 formula still owed), texture
mechanism (k-gate PROBED; S5.5 per-substream accounting still
unpinned), H1/H2 split (extended to match-bearing HUF via
D-leg3 dc=2, but the dc=0-vs-dc=1 confound basis still open),
R-081 bisection 11..50 (Test4 lower edge sampled, not bisected),
tag-11 round-2 (UNTOUCHED by Q6 — not in Huffman-attack scope).
Packer-core-first sequencing STANDS.

### Task-2 VERDICT: Q6 CORROBORATES u33's negative (non-transfer
measured, B4 vindicated, B1/B2/B3 verdicts true-on-read-allow).
One shorthand retired (litc=14). B4 half-satisfied; tag-11
round-2 + S5.5 accounting + full bisection still gate general
emission. Zero contradictions on measured data.

## 3. Q6 <-> census reconciliation (78.5% HUF vs none-<=4000)

No contradiction: different textures, different bands. Census
lane HUF mass lives where Q6 did not probe non-existence:

- Bands: e01 36-100 band is 164/782 HUF (21%); 101-1000 292/491
(59%); 1K-16K 1158/1286 (90%); 16K+ ~95%. The mass is BIG-n
(1K+, multi-block/scheduler regime — census shapes 2/3 are
n>=1000 / n>=511-only). Q6(a) probed PERIODIC texture <=4000 —
the census's periodic/rep-like kinds AGREE with Q6: runs/runs-v1
0/337 HUF, edge-v1 ~0/215, mixed-v1 0, 24-35 band 0/305 lane.
Q6's no-HUF zone = census's 0-HUF kinds. RECONCILED.
- Kinds: census text ALL-HUF lane (772/772 etc.) matches Q6(b)
direction (text HUFs readily, minima 76-115B). Census "random
~all HUF" vs Q6 T3-u256 all-RAW: reconciled by Q6's own note —
census random-HUF cells are LOW-u random (litc-12 winners
n56..62), while T3 is max-entropy u256 (8.0/sym). Consistent,
and Q6(b)'s claim pins where to check (k-shape via payload
decode, still owed per census gaps).
- Small-n lane HUF, the ONE real tension: census attests e01
n=52 (s68 random-v1) and e05/e09 n=56 (s05 random, 0x042 litc12)
HUF-bearing — SMALLER than Q6(e)'s "lane min 63B" (LCG-u8 n62).
Caveats that do NOT rescue the label: census DUT is M28c-stale
(membership upper bounds) but the bytes are ORACLE bytes (footer
parse of oracle emissions), so staleness does not move oracle
HUF-ness; footer-only means k-shape unknown, not HUF-ness
unknown (modes m1=2 read from oracle footers, 0/16983 walk
errors). DOWNGRADE stands: Q6 "lane min" -> grid min. For u34
this is benign (golden need only be A winner, not THE min), but
never cite 63B as the lane floor — and note the census n52/n56
cells remain unconstructible (R6-pool bytes forbidden), so they
bound the label without supplying a smaller target.
- Untouched: tokc-11 vs S5.5-(13,14] tension STANDS (Q6 lit-only
per Still-OPEN #2); census shapes 2/3 (big-n t+l+d, all-four)
unprobed by Q6 — no conflict either direction; veto cross-check
(no collisions, shape-gate-not-count-gate) INDEPENDENTLY
ENDORSED by Q6(c) k-gate rule — two lanes converge on
family-keyed gating.

### Task-3 VERDICT: RECONCILED. Census HUF mass = big-n (1K+) +
text/low-u-random match-parses; Q6 no-HUF zones = periodic/rep/
small-n/high-k — the same families census shows 0-HUF. One
label casualty (lane-min 63B vs census n52/56). Two independent
convergences (family-gating; low-u-random HUF).

## 4. u34-attack validity (does Q6 license n52..64 lit-only?)

LICENSED as target, REDIRECTED as design. Q6 delivers what the
census attack order nominated and u33 found missing: smallest
winning in-lane lit-only with wall-legible bytes — e05 LCG-u8
s7 n62 -> 63B, m000a tc2 lc2 lic60 dc0, RT-OK, full src+blob hex
in-file. n62 sits inside the nominated n52..64 class; dc0 keeps
it suffix-free; shape is single-block lit-only (most provable
per census §3). u33-B1 does not recur.

Three binding constraints u34 inherits WITH the license:
(i) TARGET, not shortcut: Q6 licenses the first-shape pick only.
Packer-core-first sequencing (census order, u33-B2/B4) STANDS —
emitting the golden via bespoke fixed-table bytes is the
u31/u33-declined M31-class factory with a measured input this
time (better input, same defect class). u34 = packer-core round
first (S3.7+S3.8+S3.5+S3.3+S5.6+S5.5, VERDICT vs R-081 incl the
63B/43B goldens at the merge battery), THEN first shape.
(ii) EDGE-cell irony: the golden sits exactly ON the onset edge
(RAW@61/HUF@62) Q6(e) says to gate with margin, never at. Exact-
shape emission on n62 is FINE (measured ACCEPT); any threshold
generalization (n>=62 -> HUF) is FORBIDDEN by Q6's own
oscillation data (holes @64/@68/@70, parse-shifted TIER
crossings, e01s7-clean-vs-e05s7-holed on identical bytes).
Emission must be exact-shape-routed, not edge-gated. u34 brief
must carry this line verbatim.
(iii) GATE REDIRECT: litc-threshold gating is DEAD (litc=14/24/
26 RAW attested). u34 gates on (parse-family, lit-leg k) with
margin per Q6(c), with the veto-lane convergence (§3) as the
second witness. Detection of the LCG-random class (k
estimation / S5.5 tests) is u34-owned design work, still open.
e00 43B vector stays LANE-OUT until the L0-COMP ticket rules.

## 5. ONE refutation experiment (weakest claim)

Weakest load-bearing claim: Q6(a) "first-HUF: NONE <=4000 on
periodic at e01/e05/e09" — a universal non-existence from a
coarse grid, in the same batch that discovered narrow HUF
islands/holes (u14-e00 75..78/79..81; lane holes @64-70). The
grid that found islands elsewhere cannot certify their absence
here. (Lane-min 63B is weaker as a label but already bounded by
census n52/56 — no experiment needed; T3-"permanent" is weaker
still but load-free.)
- DENSE-ISLAND probe (oracle lane, q6 harness): step-1 sweep of
ONE Q6(a) cell (e05 u8, n 60..130 — covers the island-prone band
where e00-u14 and lane holes live) + e05 u14 n 60..130 (the
known-bistable u), all-else-fixed Q4a-identical texture (~140
decodes, inside Q6 precedent scale). Log tc/lc/lic/dc + m1 per n.
- Prediction if (a) holds universally: all COMP non-HUF, tc=1
dc=1 litc==u throughout (match-parse pin mechanism re-verified
densely).
- ANY HUF ACCEPT refutes "never HUFs" and converts (a) to an
onset-table-with-islands (same class as e00-u14); a clean dense
sweep upgrades grid-relative non-existence to dense
non-existence over the highest-risk band. Either outcome also
decides whether u34's (family,k) gate needs an island-margin on
the periodic family specifically.
- Secondary (cheap, same round): T3-u256 at n=2000/4000 x both
seeds (4 decodes) — ANY HUF kills "permanently RAW"; clean holds
the downgraded "RAW <=1200" without extending it.

## 6. Final verdicts

- Q6 rigor: budget HONEST (2374 verified); measured cores
UPHELD (a)-(e); labels: 5 DOWNGRADED (a-never->grid-relative,
b-permanent->inferred, d-universals->tested-families,
e-global->probed-families, e-lane-min->grid-min); 2 inferences
PROBED-not-PROVEN (b-delay, c-k-gate); minting UPHELD-AS-CLAIMED
(scripts outside wall; goldens need no trust).
- Q6<->u33: CORROBORATED (non-transfer measured; B4 vindicated;
B1/B2/B3 true-on-read-allow). RETIRE "litc=14 e05" shorthand.
B4 half-satisfied; packer-core-first STANDS.
- Q6<->census: RECONCILED (mass at 1K+/text/low-u-random; Q6
no-HUF = census 0-HUF kinds). Lane-min label casualty only.
Family-gating converged independently. tokc-11 tension STANDS
untouched.
- u34: LICENSED-target (e05 n62/63B golden, in n52..64 class)
with 3 binding constraints (packer-core first; exact-shape not
edge-gated; (family,k) gate, litc-threshold dead).
- Gaps (owed, not findings): dense-island probe (§5) + T3-4pt
secondary; S5.5 per-substream accounting; R-081 bisection
11..50 completion; tag-11 round-2 (Q6-untouched); tok/len/dist
R-081 edges; u>26 onset formula; island micro-mechanism;
packer-core round; L0-COMP ticket ruling; merge-battery legs for
both goldens (self + oracle-dec-port + port-dec-oracle +
byte-ident per u33 Task-3 bar).
