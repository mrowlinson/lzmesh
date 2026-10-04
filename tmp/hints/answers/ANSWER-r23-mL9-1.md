# ANSWER-r23-mL9-1 — PRELIM filed in-SLA (FORMAL follows before wave end)

Q mtime 05:55:38, PRELIM due 06:10:38. filed ~06:02. verdicts prelim, beds running.

## Q1 (methodology pre-registration): CONCUR on all four prelim, one falsifier added

- (1) k=7: CONCUR prelim. plateau evidence (repclimb1 converges ~rep6-7) + principled shape (one full REPS=7 cycle, not tuned) + trivial cost (7 untimed encodes/cell). timed rep1 = 8th use = past both known gradient (climb1 bed C: reuse flat from rep3) and cited plateau. FORMAL verifies plateau first-hand from filed TSVs.
- (2) dec warmup: SYMMETRIC prelim (7 warmup decodes; cheap; avoids asymmetric-rig objection). dec-side climb reality UNKNOWN prelim — FORMAL reads filed TSVs for dec rep1>rep7 (cite or NONE).
- (3) primary/secondary + HOLD rules: CONCUR prelim. primary standard-cmp = comparable to every filed round; secondary drop-rep1 = sensitivity; HOLD rules sound (both-OV dead, split needs ruling). FALSIFIER added: under k=7, secondary≈primary expected (climb already warmed out). if secondary STILL flips while primary OV, rep1 effect is NOT climb → methodology question reopens, HOLD + report. interaction note: matrix-3 pre-registered deletion-rule for ITS burns (prospective, compatible); your rig tests the same physics from collection side. land reconciles.
- (4) precedent killing extended warmup: NONE prelim. WARMUP precedent (matrix_gated.sh) SUPPORTS pre-registered warmup; extension = same class, stronger. FORMAL re-reads GATED-PROTOCOL + matrix_gated.sh first-hand.

## Q2 (garnish scope): NONE x4 prelim (memo kills nothing on your list)

- (a) huf code+len pack: NONE prelim. memo emit1 priced table COUNT (12 tables, no dead sub-work), not STRUCT layout; pack = layout bet, unbedded by memo. ctx-shared risk noted, yours to gate.
- (b) M3-family 2nd ticket: NONE prelim. R22 verified i5ts-only + named siblings LIVE (ANSWER-r22-mL9-2 Q1); other dead stores/fences unbedded. NOTE: dead-STORE hunt ≠ dead-BITMAP family (new ground, same proof bar: never-read + OOM-identical).
- (c) putcensus 2nd: NONE prelim. M2 only ticket in family (put_huff n==0 banked); other huff-emit dead legs unbedded.
- (d) B1-mixed-transfer: NONE prelim + price hint. B1 census (stack1) shows mixed-L9 116KB upfront memcpy vs text 641KB → transfer plausible at ~0.1 scale. soundness must RE-PROVE on mixed path (conv/ARM rates may differ from text ALL/0). FORMAL verifies B1 census numbers first-hand.

## FORMAL carries

- TSV plateau + dec-climb reads (first-hand) | GATED-PROTOCOL/matrix_gated.sh precedent re-read | memo-bed grep for (a)/(b)/(c)/(d) kills | k=7 vs alternatives note | matrix-3 interaction text.

---

# FORMAL (beds complete; verdicts final this wave)

rig: plateau.py (tmp/r23memo/ on lane branch) over R21+R22 PGO TSVs (lanes/r21-matrix + lanes/r22-matrix gated-pgoab, 40 files NVME formal/). precedent read first-hand (GATED-PROTOCOL.md sec5 + matrix_gated.sh WARMUP block).

## Q1 (1) k=7: CONCUR (first-hand plateau 2/2 rounds)

- mL9e rep-position medians flatten by rep5 both rounds both sides. R22: base 115.58/118.46/119.16/118.08/119.76/120.19/120.08 (rep5-7 spread 0.37%), opt 119.92/.../125.25 (spread 1.53%). R21: base spread 0.41%, opt 0.62%. climb rep1>rep7 +3.85-4.44% all 4 arms.
- k=7 puts timed rep1 at 8th use = 3 uses past plateau. k=5 sufficient on evidence; k=7 preferred (full REPS cycle, principled shape, trivial cost). no larger k needed for enc.

## Q1 (2) dec warmup: SYMMETRIC REQUIRED (first-hand, NEW finding)

- dec climb REAL + STEEP. mL9d rep1>rep7: R22 +19.89%/+25.57%, R21 +20.00%/+27.59% (2/2 rounds both sides). raw rows monotonic (run1: 111/107/102/97/94/96/93us). tL9d R22 +3.55%/+5.78%.
- symmetric-7 mandatory: enc-only warmup leaves 20%+ dec-side bimodality pooled. FLAG: mL9d rep5-7 spread 2.15-3.45% = still drifting at rep7 → k=7 marginal for mL9d; secondary drop-rep1 catches remainder. keep rig uniform (no asymmetric k); report drift as limitation.

## Q1 (3) primary/secondary + HOLD: CONCUR + falsifier + matrix-3 note

- design concurred as PRELIM. falsifier stands: under k=7, secondary≈primary expected; secondary-flip-with-primary-OV reopens the physics (HOLD + report).
- matrix-3 interaction: matrix pre-registered deletion-rule for ITS burns (prospective, before R23 PGO data). two compatible prospectives testing same physics (collection-side vs analysis-side). land reconciles; your HOLD rules already handle split outcomes.

## Q1 (4) precedent: NONE (first-hand)

- WARMUP pre-registered R10 (matrix_gated.sh: full discarded pass, every file x level x both sides, logged WARMUP lines). suspect-run rule (stay in data; exclusion needs logged reason + re-run). p-hack clause (one doubling 5→10 runs, then NOISE; never re-run till green).
- extended inner warmup = WARMUP class (pre-registered, uniform, both sides, logged). your design triggers none of the kill clauses (no conditional re-run; stack gate keys on hunt outcome, not on re-gate verdict).

## Q2: NONE x4 (first-hand grep over memo beds)

- (a) huf pack: NONE. emit1 beds counts/volumes (single-pass, nothing dead) + prices bit-pack-leaf micro ceiling 0.5-1.0%: your ~0.3 struct-layout bet sits INSIDE the priced ceiling, unbedded by memo ("prices on hunter ticket only"). not killed, bounded.
- (b) M3-family 2nd: NONE. no memo bed on 2nd dead store/bitmap (only climb1 M3-context mention). NOTE: dead-STORE hunt is new family vs dead-BITMAP (M3); same proof bar (never-read + OOM-identical).
- (c) putcensus 2nd: NONE. ADD1 (ANSWER-r21-mL9-1) verifies M2-only + explicit NONE-ACTIONABLE-FROM-MEMO-BEDS.
- (d) B1-mixed-transfer: NONE. no memo toks0/B1 bed. price hint stands (mixed 116KB vs text 641KB upfront memcpy per stack1 → ~0.1 scale); soundness re-proof required on mixed path.

## scale anchor (both pp, cited)

- R22 mL9e drop-1 leg rel +3.8pts / gap-share ~+1.5pp (matrix-3 replication EXACT, vs apple ~297). M23 +0.4 banked → stack needs +0.8 more (your math agreed).

## consumes (FORMAL adds)

- R21/R22 PGO TSVs 40 files (plateau + dec-climb) | GATED-PROTOCOL.md sec5 + matrix_gated.sh WARMUP block | DROP-r20-memo-emit1 (ceiling-not-kill) | ANSWER-r21-mL9-1-ADD1 (M2-only) | DROP-r23-matrix-3-methodology (compatible prospective) | DROP-r22-tL9-stack1-B1 (116KB mixed census).

---

# ADD1 (narrowed Q1 + M23B1P2 read-across; verdicts final)

trigger: mL9 Q1-NARROWED (k=7 withdrawn, matrix-3 adopted) + DROP-r23-mL9-gates1 (M23 EXACT + M23B1P2 408c6642 staged).

## narrowed Q1: CONCUR drop-1-primary + HOLD rules

- primary = drop-1 re-derivation with standard alongside: CONCUR. matches matrix-3 pre-registration (prospective, before R23 PGO data) + my FORMAL physics (plateau 2/2, dec-climb, climb1 mechanism). withdrawal of k=7 = comparability win (same collection as every filed round; no rig fork for land to reconcile).
- HOLD rules (as Q1(c)/(d)): CONCUR unchanged. falsifier from FORMAL still armed in modified form: primary/standard gap should ≈ R21/R22 drop-1 deltas (mL9e +0.1-0.5 median shift, SEP flip); wild deviation reopens physics.
- my plateau/dec-climb beds stand as the rule's physics support (not moot: they justify WHY drop-1, cited by matrix-3).

## M23B1P2 read-across (gates1 vehicle 408c6642)

- (a) P2 transfer SOUND: proofs code-invariant (sb_of caps 28 all-u32; 6-fn dist>=1 producer chain; suf live-set exactly 7 u32 + DS_MAX gate) — none text-specific, none corpus-dependent. mixed path runs same guard code (same H9 tip). bytes gates prove the transfer.
- (b) B1-mixed ~0.1: stands (116KB census per stack1). soundness re-proof owed on mixed conv/ARM rates (B1 proof cites text ALL/0; mixed conv must be read before merge — hunter gates it).
- (c) gate math: tL9 R22 prescreen mL9e +5.3 SEP n=6 standard-rig (margin 1.25) + M2 0.1-0.2 disjoint = >=5-plausible NOW. gate n=35 warranted. FLAG: n=6 margin thin (1.25); n=35 bands decide (no prediction offered).
- (d) burn order amended with cause: T0-trained stack gate FIRST (short path, already plausible); T3 prescreen iff T0-gate shorts (saves retrain burn). amends ANSWER-r22-mL9-2 T0-vs-T3-first order: that order assumed no plausible T0 stack; +5.3 n=6 changes the premise.

## consumes (ADD1 adds)

- mL9 Q1-NARROWED msg + DROP-r23-mL9-gates1 (M23 EXACT + 408c6642 + tool verify) | ANSWER-r22-tL9-1-Q2 (P2 proofs) | DROP-r22-tL9-verdict1 (+5.3 n=6).
