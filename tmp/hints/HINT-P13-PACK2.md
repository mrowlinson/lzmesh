# HINT-P13-PACK2 (p13-memo, post-W8 Huffman round 2 — theory + next beds)

BUILDS ON: HINT-P12-PACK1 (H1/H2/H3 + T3/T4) + LANE-P12-W8 (shipped
skip-solve) + LANE-P12-STORES beds. New: W8 INVERTED the priority
(PM now fallback-only; s3_huff + rank_assign are the always-run
path) + s3 micro-shape finds + fallback census that decides H2.
Sibling p13-pack1 OWNS H1/H2/H3 execution (CLAIM-p13-pack1) — this
memo is theory + follow-up beds, zero overlap. Refs @0199f229. Wall:
own source + committed beds + public literature. No Air, no port/.

## B0. BINDING NUMBERS (why this lane exists)

Gap (README @0199f229, Apple pipe-floor understates): enc text
L1/L5/L9 +77/+126/+314%, mixed L5/L9 +27/+140%. 5 cells SEPARATED.
Mixed L1 flipped port-higher = no-claim. W8 shipped timing (Air n35
+n70 SEP both): mixed-enc L0/L1/L5/L9 +60/+27/+21/+8%, text-enc
L0/L1/L5 +5/+5/+4%. Text-L9 +1.6% OVERLAP noise. W8 census (bench):
336/336 solves limit=10, hfit=100% (s3 maxlen<=10 every solve),
tryq 1.0 solves/call, h3sym 1.0-1.1. lim5=0. Re-profile (pre-W8
base): pack1_solve self 41.6/18.8/7.7 mx-e00/e05/e09, rank_assign
6.8/2.4/1.5 mx-e00/e05/e09.

## B1. THE INVERSION (H2 ceiling collapsed, H3-rank now top)

hfit=100% => PM fallback rate ~0 on bench: H2 linear-merge now pays
ONLY on corpora where s3 declines (binding/degenerate/overflow).
H2 is SUSPENDED until the B5 fallback census shows mass — do not
chiseling compares on a ~0-call path. Unchanged by W8 (run per
tryq regardless): s3_huff_ord base sort + rank_assign sort + canon
+ gather + meta + layout. H3-rank ceiling STANDS (rank self up to
6.8% mx-e00) and is now the #1 sort item. Theory (P12 T1) still
binds: legal speedups = (a) fewer compares per solve, (b) fewer
solves per encode; output-optimality bets stay byte-FORBIDDEN.

## B2. S3-HUFF MICRO-SHAPE (:13968-14074, always-run)

Two-queue Huffman, textbook van Leeuwen 1976 (O(n) on sorted input;
sort dominates — Wikipedia "Huffman coding" + arXiv 1204.5801,
fetched 2026-09-29): insertion O(n^2) by freq ASC stable on sym-ASC
base (:14005-14013) + linear merge loop (:14027-14058) + parent-walk
depths with early fail (:14060-14072).
- B2a base-sort swap: stable ASC-freq = unique permutation (same
  argument as H3) => msort-in-file (:6898) reproduces q1 EXACTLY.
  n<=256 (32K cmp worst). Battery-gated.
- B2b DEAD STORES (grep-VERIFIED): chl/chr declared :13976, init
  :14017-14018, stored :14048-14049, NEVER read (depths walk par[]
  only :14063). DELETE both arrays (~2KB stack + n stores/merge).
  Write-only removal = zero behavior risk; FULL battery confirms.
- B2c zero-init loop (:14014-14019, 512 x 4 arrays incl 2KB fw):
  shrink to touched range [0, nsym+n1)? Behavior-null ONLY if every
  read is covered — prove fw[q2]/par-chain coverage first, else skip
  (init is O(512) vs sort O(n^2); small either way).
- B2d qq-floor tie mass: floor lifts counts => repeated weights;
  insertion is O(n) on ties (strict-< shifts only). Worst case =
  freq DESCENDING in sym order. Bed inversion count, not assumed.
Ceiling: s3 replaces pack1_solve self on mixed (up to 41.6% e00);
sort share of s3 TBD by profile-after-W8 (no post-W8 profile exists
yet — FIRST bed before sizing B2a).

## B3. RANK_ASSIGN (:8233-8275, always-run, H3-rank detail)

Insertion by (freq desc, sym desc) = TOTAL order = unique
permutation => msort swap output-identical by construction. Key is
ORIGINAL freq (s3 sorted qfreq) => no shared work with B2a; two
independent swaps. Guard arms (:8244-8250 unsolved/not-solved
leave-untouched) keep exact. Ceiling: rank self 6.8/2.4/1.5% mx.
Note: runs once per tryq even when PM fallback fires (post-solve).

## B4. N==2 ANALYTIC (open since P12 T3, still unbedded)

n==2 => Huffman {1,1} forced (limit>=1); PM@10: take=2n-2=2, both
leaves take 1 => {1,1}. IDENTICAL. rank_assign no-op (both L=1).
Skip BOTH s3+PM + keep downstream verbatim. Bed n==2 rate first
(W8 census has hmax, not n-dist — 1 bed). If ~0, kill without code.

## B5. PM-FALLBACK CENSUS (decides H2 life/death)

Count over FULL battery (takes-IDENT rig): s3-decline / overflow /
degenerate / qq-doubling rebuilds per solve-site (u35_tryq :8487,
g1_build twin, lit_huff_bits speculative :7779/:7793 — direct-lens
callers KEEP PM per W8 proof boundary, never touched). If fallback
~0 everywhere => H2 DEAD, kill merge lane with data. If mass on
alphabet-like cells => H2 lives there, scope it. 1 bed, no code.

## B6. BOUNDARIES (cite, do not cross)

- u35_lengths 63.7% tx-e00 self (W8 re-profile) = W10 lengths-hist
  item, out of brief. Anomaly note: parent-frame self that high
  smells of inlined-child misattribution — W10 beds first.
- lit_huff_bits + header PM callers: W8 proof covers q-floor sites
  ONLY (rank_assign reassigns all). No skip-solve there, ever.
- Stack: solve frame ~50KB (P12 T3 note) now mostly COLD (PM rare);
  s3 frame ~6KB is the new cache-pollution floor.

## ORDER

1. Post-W8 profile, 6 cells (splits s3 vs rank vs canon/gather/meta;
   sizes B2a/B3; no pre-W8 number substitutes).
2. B5 fallback census (FULL battery; kills or greens H2).
3. B4 n==2 bed (1 bed; analytic iff rate >0).
4. B2b delete + B2a/B3 swaps (each own diff, FULL 0 NEW, Air
   alone per P8 rule; sibling p13-pack1 executes H1/H2/H3 — this
   memo's swaps coordinate, never double-bed).
Expectation: B2a+B3 30-60% of their sort-self; combined 1-5% mixed
enc, less text. B2b ~0-1% (traffic). B4 ~0% unless n==2 mass.
