# LANE-Z-E09FINDER (wave-Z F1 e09 finder-rooted; tag z-e09finder)

base lanes/lane-4 @ f821837e (tmp/verify-y/m9-full 10 + m9-hold 7).
job: 8 e09 cells (s03-n16384al s04-n100000al s07-n4095al s07-n65535al
s09-n16384al s11-n4097al s12-n65536al s13-n65535al). No veto-narrow mechanisms.
wall: black-box + Apple/dist artifacts only. beds tmp/z-e09finder/b*.py.

## 0. score (SHIP batteries, default env, worktree binary)

FULL-SHIP (seeds17 off0, 12784 cells, 605s): base-10 -> 8, NEW 0, all ENC_DIFF.
Healed exactly s07-n4095 + s11-n4097 e09 (FLIPS, byte-IDENT). 6 e09 CONV
(p_sha == TC4-knob battery rows byte-exact). 2 e01 rows base-exact.
s08 + s09-sp wave-V flips hold (0 findings).
HOLD-SHIP (seeds4 off17, 3008 cells, 108s): base-7 = 7, NEW 0, all ENC.
5 rows base-exact; 2 e09 CONV: s17-n65537 38138->38120 (gap 21->3),
s18-n65536 38098->38054 (gap 45->1).
EVO 8 (6 full + 2 hold), ALL lane-SAME CONV, 0 LAT 0 DIV (takes-frame B7:
sdiv->ndiv s03 3161->1, s04 22965->4, s07big 14682->3383, s09 3443->2,
s12 15696->9, s13 14511->13963, s17 14281->8, s18 14161->13769; firstdivs
pushed 107->3215, 46->3592, 78->436, 229->2005, 94->2670, 225->319,
110->1463, 90->1186; all |gaps| shrink).
Per-cell bytes:
- FLIP s07-n4095 e09: 2397/48f66a19 -> 2395/da0f09b6 IDENT.
- FLIP s11-n4097 e09: 2397/21045803 -> 2393/12232b98 IDENT.
- CONV s03-n16384: 9396 -> 9389 (gap 7->0 len, diff bytes).
- CONV s04-n100000: 57817 -> 57791 (gap 29->3).
- CONV s07-n65535: 38124 -> 38106 (gap 17->-1).
- CONV s09-n16384: 9393 -> 9407 (gap -14->0 len, diff bytes).
- CONV s12-n65536: 37431 -> 37412 (gap 21->2).
- CONV s13-n65535: 38083 -> 38069 (gap 49->35); TC=0 -> 38035 (gap 1).
SHIP: default tc 6->4 (drop LIT-off2, keep take-start). 6->0 REJECTED:
TC0 marginal value = s13 gap 35->1 conv only (no flip); take-start leg kept
as wave-V-flip insurance (s08/s09-sp hold under 4, proven by battery).
full-NEW 0 (knob battery) / holdout-NEW PENDING ship battery / EVO PENDING
(6 e09 convs, expect all lane-SAME CONV, 0 LAT 0 DIV — verify takes-frame).

## 1. triage (b1_firstdiv.py + b2_window.py, f821837e, tbSAME 8/8)

Banked cover-class (Q-y-e09finder-1, base c64ea926) GONE: cover=None 8/8.
Banked "cover" = ABUTTING preceding take (end==oQ), not overlap.
UNDERFIRE 5 (oracle extra take, port lits through):
- s03 fd#107 oQ1027 (ml3,d395,S632,run0-abut) pQ1031; o#108 = b#107 (1031,3,343).
- s04 fd#46 oQ607 (ml3,d350,S257,run0-abut) pQ609.
- s07 fd#15 oQ346 (ml3,d77,S269,run23) pQ347; reconverge #16 (369,3,252) #17 SAME.
- s12 fd#94 oQ1025 (ml3,d5,S1020,run1) pQ1026.
- s13 fd#225 oQ1881 (ml3,d226,S1655,run2) pQ1884; o#226 = b#225 (1884,3,1058).
OVERFIRE 3 (port extra take, oracle lits through):
- s07big fd#78 oQ973; port-extra @942 (ml3,d654,S288,run0-abut); b#79 = o#78.
- s09 fd#229 oQ1693; port-extra @1691 (ml3,d665,S1026,run0-abut).
- s11 fd#157 oQ1376; port-extra @1370 (ml3,d808,S562,run5); b#158 = o#157.

## 2. root cause (b3_slotcensus.py + b4_knob.py, 10 knobs)

W9Q @oQ (underfire 5/5): young occupant head-neq (yv=0), chain win NONE 4/5
(s12 win=10 wrong-pos depth2). S IS written to the slot but AFTER the query
(young pos < S: 155<632, 110<257, 228<269...). s07 S269: direct3TC + flood3TC
(TC-skipped early, stored late). Overfire 3/3: NO W9Q line => take not via h3.
B4 takes-frame bisection: VEB_TC bit2 (LIT-off-EXACTLY-2, ts_near i-2) = SOLE
leg 8/8. VEB_TC=0 and TC=4 heal o-shape EXACT 5/5 + kill over-take 3/3;
TC=2 (= bit2 only) = stock; T4_LAG=0 / T4_PEEK=0 / U3_IMM=5/0 / SVISG=0 /
L9CUT=0 all = stock (no effect).
MECHANISM: TC-bit2 skips an h3 store; skipped=S => underfire (5 cells);
skipped=shadower => overfire (3 cells). Same leg, both directions.
FALSIFIED from code alone: loss caps (L3 d<4096/L4 d<65536/L5 d<1M: all
residue o-takes pass). FALSIFIED by bed: T4-lag/U3-imm envelope (U3_IMM=5/0
no effect at any oQ); YF source-gate (SVISG=0 no effect); L9CUT (no effect).

## 3. fix (port/src/lzmesh_enc.c, LANE-Z-E09FINDER section)

CODED: lzmesh_veb_tc() `static int init = 0, tc = 4;` (was 6) + block comment
(LIT-off2 removal rationale + beds + battery + LZMESH_VEB_TC=6 restore).
2-line functional diff (1 code + comment). L9-only (TC legs live in i5 path).
Direction note: this REMOVES a store-skip (heals underfire by storing S),
opposite of the dead veto-narrow direction (adding skips, TC2N falsified 3x).
Framed as falsified over-broad leg, not a new veto.

## 4. gates (ALL GREEN, this run)

- make -C port -j4: 0 warnings (grep warn|error empty).
- make -C port unit: all fail=0 (roundtrip 131/0, s3padsim 8/8, + m31/m32/
  mtf/p2/q2 suites green; xfails pre-existing).
- full-ship + hold-ship (sec0): NEW 0/0. stock-binary equivalence: TC=6 knob
  reproduces stock takes exactly (B1 fd#s 107/46/78/229/94/225 match B7 sdiv).
- DIV-SHIP NOTE (parent/divcase lane): s07-n4095 IDENT under this lane moots
  the wave-Y divexp +2B DIV debate for s07 (2397->2399 TC2N artifact is GONE;
  the +2 was the bit2 skip, healed by removal). divcase should rebase pricing
  onto lanes/z-e09finder.

## 5. mailbox

filed Q-z-e09finder-1..5 (cover triage / unmapped census / s13-lift+soft /
cascade-tier / S-in-chain+bisection). lane updates appended to Q-z-1/2
(cover moot, tuples measured, root found). consumed: A-y-e09finder-1/2/3,
A-y-s07small-1, A-y-divexp-1/2, Q-y-e09finder-1/2/3, Q-y-divexp-1/2,
Q-y-s07small-1. z-answers received: NONE in-wave (checked <=15min throughout
+ before finalizing; memo lanes never answered z-* threads). Quota cited via
consumed wave-Y answers (above) + lane self-bedded all 5 threads (B1-B7):
Q-z-1 ask-1 SUPERSEDED by b2 (lane update filed), Q-z-2 ask-1 SUPERSEDED by b1,
Q-z-3/4/5 asks answered lane-side by B3/B4 (W9Q census + knob bisection).

## 6. repro

git worktree list # tmp/wt-z-e09finder on lanes/z-e09finder @ f821837e
make -C tmp/wt-z-e09finder/port -j4 && make -C tmp/wt-z-e09finder/port unit
python3 tmp/z-e09finder/b1_firstdiv.py  # triage table sec1
python3 tmp/z-e09finder/b4_knob.py      # root-cause table sec2
python3 tmp/z-e09finder/b5_bytes.py     # knob-preview bytes sec0
battery: port/tests/battery/battery.py --oracle tmp/portrepo/oracle_probe \
  --port tmp/wt-z-e09finder/port/port_cli --out <dir> --seeds 17 \
  --seed-offset 0 --selectors e00,e01,e05,e09 --tier full
holdout: same --seeds 4 --seed-offset 17
