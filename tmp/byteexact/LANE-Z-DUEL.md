# LANE-Z-DUEL (wave-Z F1 e09 duel-rooted; tag z-duel)

base 9e115089 (z-e09finder TC6->4; full-8 + hold-7).
job: s09-n16384 e09 dist-duel #2005 + diagonal class s03/s04/s07/s09/s12 e09
16 divs (o=(Q,0,4,d)/p=(Q+1,1,3,d)). No veto-narrow mechanisms. s13-e09 left
to z-s13take (verified untouched: firstdivs + takes-neutral).
wall: black-box + Apple/dist artifacts only. beds tmp/z-duel/b*.py.

## 0. score (SHIP batteries, default env, worktree binary)

FULL-SHIP (seeds17 off0, 12784 cells, 731s): base-8 -> 3, NEW 0 vs BOTH
9e115089-full AND f821837e-full (mandatory fulldiff), all ENC_DIFF.
Healed exactly s03/s04/s07/s09/s12-n*-alphabet e09 (5 FLIPS, byte-IDENT).
Residue 3: s12/s13 e01 base-exact (out-of-lane) + s13 e09 lateral EVO
(same len 38069, sha f256d9c3->d211a6e0; takes: 11 J4 reshuffles in
divergent zone, healed 0 broken 0, firstdivs [319,320,471..] unchanged).
HOLD-SHIP (seeds4 off17, 3008 cells, 235s): base-7 -> 5, NEW 0, all ENC.
Healed s17-n65537 + s18-n65536 e09 (2 holdout FLIPS). Other 5 rows
byte-identical to base.
EVO 1 (s13 e09 full): lane-SAME LATERAL, 0 DIV 0 broken (sec4). No other EVO.

## 1. root V1: s09#2005 = U3 imm over-store (b1-b4)

Port (8926,0,5,1) = hash-NEW (T4TAKE isn=1; NOT rep-cur; Q1-ASK1 rep-dump
MOOTED: both sides rep0!=1). Sole leg 1/14 knobs: U3_IMM=0 flips port to
o-shape (8926,0,5,2157), takes-before #2000-2004 SAME, after #2006-2008 SAME
(single-take DIFF). Mechanism: pre-take #2004 (8923,0,3,471) len3<=K dist>19
-> imm catchup stores span-pos 8925 before query@8926 -> phantom d1-len5
keymatch-youngest wins. Oracle: KO@8925 5/5 noop (never reads 8925);
KO@6769 5/5 nothing@Q (d1 never proposed). Q3-ASK1: STORE-gap (port
over-stores via imm). s10-n63 raison retest @9e115089: imm0==stock==oracle
11/11 (imm unneeded post-TC4). Rule ZDUEL-IMM0: default 3->0 (opt-out =3).

## 2. root V2: diagonal 16/16 = L9-J4-backext (b5-b26)

Port query@Q misses (young-diff, W9Q: S in chain 13/16 first-verifier d1-2,
3/16 deeper (s03/s04-12387/s12-12785 mid-len3 first)) + L9 J4-backext at Q+1
FAILS (raw-back1-only rejects back>=2) -> lit -> diagonal len3@Q+1.
Oracle takes (Q,0,4,d). KO@S oracle-side 5/5: nothing@Q + port-shape@Q+1
(no mid fallback: not a walk rule). Discriminant = BACKWARD EXTENSION at
(Q+1,S+1): divs 16/16 back2-3 vs TW 46/46 back1 (port J4-fires, agree-take
SAME shape 46/46). 17 query-side axes dead before root (youngclass/depth/
len/run/role/age/loss/litrun/S-order/landed-flags/dist/n4/drain...);
run-blind census bug found+fixed en route (TW=J4-back1 agree-takes, not
query-hits; LT-false=overfire knock-on from oracle-M frontier bug).
Rule ZDUEL-J4LIT1: L9 litrun==1 + back>=2 -> back-1 (run0 len4 take).
S4-R748 litrun2+ stays stock (R748/R760/U32 beds 9/9 ndiv-unchanged).
(Q3 (a)/(b)/(c): (c) KILLED by s03 (newer len3 skipped for older len4 S);
(a)/(b) MOOTED (no walk rule; J4 law instead).)

## 3. fix (port/src/lzmesh_enc.c, L9-only, default-ON + opt-outs)

- lzmesh_u3_imm_k(): default 0 (was 3) + LANE comment (LZMESH_U3_IMM=3 stock).
- J4 block: L9 litrun==1 + j4back>=2 -> j4back=1 (was: !=1 -> 0) + helper
  lzmesh_zduel_j4lit1_on() (LZMESH_ZDUEL_J4LIT1=0 stock) + LANE comment.
- 30+/4- total. Temp bedding traces (chain census/drain-mask) REMOVED.
- Restore-env (J4LIT1=0 + U3_IMM=3) 8/8 byte-exact vs base findings.

## 4. takes-verify (ship binary, default env)

- 17/17 duel sites healed (J4LIT1 16/16 diagonal, IMM0 1/1 #2005; clean split).
- s03/s04/s07/s09/s12 e09 takes-IDENTICAL (sdiv 1/4/3384/2/9 -> 0).
- s06/s11 e09 0/0 green hold. s18-holdout 13771->0 takes-identical.
- s13 e09 lateral-neutral (11 J4 takes reshuffle in divergent zone, healed 0
  broken 0, firstdivs [319,320,471..] unchanged; z-s13take unaffected).
- s12/s13 e01 base-exact (L9-only rules). Bytes preview: 5 IDENT-FLIPs
  (s03/s04/s07/s09/s12 e09).

## 5. gates (ALL GREEN, this run)

- make -C port -j4: 0 warnings (grep warn|error empty).
- make -C port unit: all fail=0 (roundtrip 131/0, s3padsim 8/8, comp-rt
  90/0; xfails pre-existing).
- full-ship + hold-ship (sec0): NEW 0/0 vs both bases + holdout base.
  stock-binary equivalence: restore-env (J4LIT1=0+U3_IMM=3) 8/8 byte-exact
  vs base findings (b-probe sec3). R748/R760/U32 S4-beds 9/9 ndiv-unchanged.
- DIV-SHIP NOTE: none (no DIV framing touched).

## 6. mailbox

filed Q-z-duel-4 (imm root + (a)/(b) census [ASK-2/3 MOOTED by J4 law]) +
Q-z-duel-5 (J4LIT1 2nd-method + R748/S4 collision + imm-clone hunt); adopted
Q-z-duel-1/2/3 (prior run; Q1-ASK1 MOOTED lane-side, Q3 (c) KILLED/(a)/(b)
MOOTED). consumed: A-y-divexp-2, A-z-e09finder-1..5, HINT-S13DUEL-M1Y,
HINT-DUEL-R1, LANE-W-E09BULK (F2 confirmed @TC4 then superseded by J4 law;
wave-W drain-timing redirect tested 0/17 dead). z-answers received: 8
(A1/A2/A3/A4 + 4 ADD1s, all corroborating: A1 proposal-asymmetry + length
gates; A1-ADD1 rep IDENT 7/7; A2 cover-moot + s13-lifts healed; A3 (a)/(b)/
(c) dead + (d) newest-proposed + s06 stale; A3-ADD1 s09 store-gap; A4 imm0
2/2 clean + (a) agreed-duel law + extent 11 = lane 16/16 identical).

## 7. repro

git worktree list # tmp/wt-z-duel on lanes/z-duel @ 9e115089
make -C tmp/wt-z-duel/port -j4 && make -C tmp/wt-z-duel/port unit
python3 tmp/z-duel/b1_duel.py   # repro + serve-from census
python3 tmp/z-duel/b2_knob.py   # 14-knob sole legs (imm0 / W9)
python3 tmp/z-duel/b24_back.py  # backext split 16/16 vs 46/46
python3 tmp/z-duel/b25_verify.py # ship takes-verify (17/17 + residue)
python3 tmp/z-duel/b26_s4.py     # S4 R748/R760/U32 collision 9/9 clean
battery: port/tests/battery/battery.py --oracle tmp/portrepo/oracle_probe \
  --port tmp/wt-z-duel/port/port_cli --out <dir> --seeds 17 \
  --seed-offset 0 --selectors e00,e01,e05,e09 --tier full
holdout: same --seeds 4 --seed-offset 17
