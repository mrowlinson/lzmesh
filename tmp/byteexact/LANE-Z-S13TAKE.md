# LANE-Z-S13TAKE (wave-Z s13 take-start redundancy; tag z-s13take)

base 9e115089 (TC=4 default; full-ship 8 + hold 7). job: s13-n65535 e09
TC0-depth (TC4 gap 35 -> TC0 gap 1) without regressing wave-V s08/s09-sp
flips. wall: black-box + Apple/dist artifacts only. beds tmp/z-s13take/.

## 0. score (SHIP batteries, default env, worktree binary)

FULL-SHIP (seeds17 off0, 12784 cells, 1296s): base-8 -> 8, NEW 0 vs
BOTH 9e115089-full AND f821837e-full, all ENC_DIFF. 7/8 rows byte-SAME
as TC4 base; ONLY s13-n65535 e09 moves: 38069/f256d9c3 -> 38035/
8a47c7cf (gap 35->1 CONV). s08 + s09-sp wave-V flips hold (0 findings).
HOLD-SHIP (seeds4 off17, 3008 cells, 482s): base-7 = 7, NEW 0, all ENC,
7/7 rows byte-SAME as TC4 base.
EVO 8 new-default: ALL lane-SAME CONV, 0 LAT 0 DIV (takes-frame B7:
sdiv->ndiv s03 3161->1, s04 22965->4, s07big 14682->3383, s09 3443->2,
s12 15696->9, s13 14511->6, s17 14281->8, s18 14161->13769; firstdivs
pushed 107->3215, 46->3592, 78->436, 229->2005, 94->2670, 225->2671,
110->1463, 90->1186).

## 1. forensics (B0-B3: take-start leg = pure damage on s13)

B0 takes-diff (mb_takes, TC4 vs TC0 vs oracle): 867 differing Qs over
full stream (187 clusters gap60, Q2383-65067), verdict TC0-right 867,
TC4-right 0, NEITHER 0. ntakes tc0=oracle=14878 (tc4 14859, tc6 14842).
B1 VEBTCTRACE: 11388 skip rows / 969 uniq-i (direct3+flood3 paired).
B2 victim census: modeA (tc0/oracle reads skipped-i) 1998 rows; modeB
(tc4-only reads retained cur, e.g. i=1952/cur=562 -> Q2383 d1821) 1116
rows; innocent 8334. Separators tried: zero-pos / age(i-cur) / leg —
ALL FLAT (victim rate ~19% every bucket). No store-side conditional.
B3 coverage: tc4onlyQ=320, tc0onlyQ=339; rest = cascade reconverge
(run-only diffs). Damage = stale-cur reads + missing-S, both cascade.

## 2. redundancy (wave-V flips hold under TC=0)

Regen vectors via battery.corpus_for_seed (s08-n1025-alphabet seed8,
s09-n65536-sparse seed9) into tmp/z-s13take/vectors/.
Bytes: TC4/TC0/TC6 ALL oracle-IDENT on both (s08 626/c5d73667,
s09-sp 3308/105f0379). 7-knob bisect TC0 x SVISG x L9CUT: ALL IDENT —
subsuming change is always-on (not YF gates), commit unidentified
(open Q-z-s13take-2 ask-1). TCTRACE: s08 fires=0 (tiling moved on
since wave-V); s09-sp 327/58 = wave-V-exact count, fully inert.
Stock finder is head-only (slot_best: q=small[s], head_eq required);
wave-V spaut (s09-sp 9873 be0000 km=0 vs 9185 008700 km=1) reinterpreted:
skip removed a non-matching head; current query path resolves such
sites identically with/without the skip (bedded, mechanism open).

## 3. fix (port/src/lzmesh_enc.c, LANE-Z-S13TAKE section)

CODED: lzmesh_veb_tc() `static int init = 0, tc = 0;` (was 4) + block
comment (redundancy numbers + s13 cost + LZMESH_VEB_TC=4 restore).
Framed as falsified over-broad leg removal (e09finder bit2 precedent),
not a new veto. L9-only. (H-LONGEST bed knob tried + falsified 3 ways
during the run, REMOVED from tree; sec 5.)

## 4. gates (ALL GREEN, this run)

- make -C port -j4: 0 warnings (grep warn|error empty).
- make -C port unit: fail=0 all suites (roundtrip 90/0 + m-suites green;
  xfails pre-existing).
- full-ship + hold-ship (sec0): NEW 0/0 vs BOTH bases. all-ENC.
- stock-binary equivalence: LZMESH_VEB_TC=4 knob reproduces base takes
  exactly (B0 TC4 frame = 9e115089 default; s13 bytes 38069).

## 5. duel follow-up (s13 TC0-residual; PARKED, not in this ship)

B4: 6/6 PERFECT diagonal-duel pairs o=(Q,0,4,d)/n=(Q+1,1,3,d) same-d
(Q12498/34231/40660/41754/46942/52348); gap stride-1 lifts at firstdiv
[12497=Qo-1, 9495=So-1] = A-y-divexp-2 signature EXACT. lcp4@Qo/lcp3@Qo+1
all 6 => diagonal forced by content; root = Qo proposal rule only.
B5 I5SLOT chain census: oracle S = NEWEST HOLDER OF MAX LCP among
keymatches 6/6 (Q34231 33544-lcp4 over newer 33965-lcp3 + older
16119-lcp4; full-list maxlcp holders verified).
B6 KO-CROSS @12498/12499: KO@So -> oracle FALLS BACK to p-shape (both
propose both; RANK decides; not HINT-S13DUEL hard-reject class).
Takes-from census: 5 newer-lcp3 keymatches + 3 youngs = NONE both
sides (store-vs-rank undecided by census; cf wave-W F5).
H-LONGEST FALSIFIED 3 variants (bed knob, REMOVED from tree; beds kept
in tmp/z-s13take/b7_h3long.py): V1 blanket argmax-lcp s13 ndiv 6->14874
(all 8 e09 cells explode); V2 yv0-only longest SAME 14874; V3 yv0 +
len4-floor 14510. Oracle is NOT argmax-lcp (not even at yv0+len4).
Select effect: residual S = longest locally, rule global = other
(suspects: h3-key/hash mismatch hiding blockers, or duel-cost law).
PARKED for z-duel/next-wave (1B residual, 3 falsifications in hand).

## 6. mailbox

filed Q-z-s13take-1 (victim census; SUPERSEDED lane-side B0-B3) +
Q-z-s13take-2 (subsuming change + residual duel; ask-2 answered
lane-side B4/B5/B6 + falsifications, ask-1 open). consumed:
A-z-e09finder-3/4/5, A-y-divexp-2 (sec 5 + PARTIAL), A-z-duel-1/2/3
(E3-override class, lift predict-0, serve-from SPLIT + duel-pair
reframe), HINT-S13DUEL-M1Y (KO-CROSS asymmetric class; my B6 differs:
oracle falls back to p-shape). z-answers to my threads: NONE
(checked <=15min throughout + before finalizing; memo lanes answered
z-duel/z-e09finder threads, never z-s13take).

## 7. repro

git worktree list # tmp/wt-z-s13take sparse (port+tmp/byteexact+tmp/z-s13take) on lanes/z-s13take
make -C tmp/wt-z-s13take/port -j4 && make -C tmp/wt-z-s13take/port unit
python3 tmp/z-s13take/b0_s13diff.py # sec1 B0
python3 tmp/z-s13take/b4_resid.py   # sec5 B4 (default-TC0 binary)
battery: port/tests/battery/battery.py --oracle tmp/portrepo/oracle_probe \
  --port tmp/wt-z-s13take/port/port_cli --out <dir> --seeds 17 \
  --seed-offset 0 --selectors e00,e01,e05,e09 --tier full
holdout: same --seeds 4 --seed-offset 17
