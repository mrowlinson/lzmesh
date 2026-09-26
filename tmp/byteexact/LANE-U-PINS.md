# LANE-U-PINS (wave-U F1 convergence pins, 2026-09-25). SHIP: h3 legA removal (1 flip, 1 EVO, NEW 0).

branch lanes/u-pins @ tmp/wt-u-pins. base d413b46c (full 33, holdout 8). style: caveman.

## 0. score

- full-4sel 12784 (seeds 0-16): 33 -> 32, FIXED s03-n262144-alphabet e09 (o76943 sha 52aba28ae87281d4; base p76944 5c7ceb6d14f51642 -> IDENT), NEW 0.
- holdout seeds 17-20 (3008): 8 = 8, NEW 0, EVO 0.
- EVO 1, converging, mine-only (no interaction: single change): s06-n65536-alphabet e09 19830 a1baa97b4b37f6b0 -> 19830 dfe3451beaeb5d2c (take-divs 2 -> 1: t84 healed, t326 same-shape).
- build 0 warnings; unit roundtrip 131/0 + s3padsim 2/2; default env.
- knob: LZMESH_UPINS_LEGA=1 restores legA (s03 -> base 76944/5c7ceb6d14f51642, s06 -> base 19830/a1baa97b4b37f6b0, REVERT-OK 2/2).

## 1. fix (port/src/lzmesh_enc.c, h3 span rule-5: delete C2EMPTY joint arm)

- Port-side root cause (I5SLOT, wall-clean): legA skipped span stores the oracle makes. s06-362: span3D 355 STORED, span3SKIPD 362 SKIPPED (i=362 tm360 tend366 tlo361 td7 tlen6 cur355 c2EMPTY legA=1); oracle reads 362. s03-18: legA skips i=16/17/18 (tm14 td13 tlen6); slot held init-0 at Q=45 -> port read src0 (len3 d45) vs oracle 18 (len4 d27).
- c2==EMPTY BOTH sides (s06: 0 5B writers of d[362:367] in d[:362]) => state-divergence DEAD; joint overfires.
- All L4/M3 TRUE-skip pins moot at tip (legA-off byte-identical): s04-n46, s02/s14-n512, s00-n128 e09 (all IDENT).
- M3-mirror rejected: h2-td8 lower bound does NOT transfer (s04 needs h3-skip at td1; td inverted). Full removal battery-safe instead.

## 2. falsify (MRU-dist/duel SHIP dead on 2 more rows)

- s06-@372 (M1t datum-2 / ADD1 anomaly-3): NO duel exists either side. Port never holds 362 (span3SKIPD proven) => single-candidate read of 355; oracle single-candidate read of 362. MRU-dist tiebreak cannot fire (nothing tied in either table). ADD1 SHIP verdict falsified-as-mechanism here (extends t-consume's s10 falsification).
- s03-@45: port reads init-0 (slot EMPTY, cur=0) vs oracle 18. No duel; pure UNDER-store.

## 3. pin transitions (bedded, not flipped: memo-owned mechanisms)

- s06-t326 @1610 (EVO remainder): textbook Q7-CLASS pair. ext(1544,1610)=4 (oracle HIT) / ext(1604,1610)=0 (port holds diff-key younger 1604: flood3, MISS@1610) / ext(1545,1611)=3 (remedy@1611). Needs Q7 STORE-COND/read-path (memo NO SHIP per A-lane-4-7). Store-side legA proven uninvolved (same-shape under NOLEGA).
- s11-n257 e09 (Q-u-pins-1): oracle NEW (174,0,58,102, src72=t2 take-m) vs port (174,2,56,1,REP0 self). Onset (180,190]. Lane-side: shape-path (pre-u37 dispatch, T4-silent; no T4TAKE/I5SLOT). Oracle-behavior beds with memo.
- s00-n4096 twins e05+e09: takes IDENT 4/4, fdiv=1911 nd=3. Pads locus (A-t-s06veto-2). No take lever; pads-owned, untouched.
- s05-n65537 pair: e05 div t2 (oracle NEW d38 vs port REP, blk-split); e09 div t0 (oracle (1,1196,3,1027) vs port (1,16384,2,1) blk0 take-poverty). Phase-lean per A-lane-4-8; unmoved by legA (path-disjoint).

## 4. mailbox (quota: 2 Qs, own tag/sequence)

- Q-u-pins-1 (s11 UNDER-store: oracle behavior + boundary + KO/KP/transplant beds). Q-u-pins-2 (s06 joint overfire: slot-356..371 reads + td/coding census + transplant bed).
- consumed (read; framed + killed leads): A-t-s06veto-1/2, A-lane-4-6/6-ADD1/7/8, A-t-consume-1/2, A-U7-1, LANE-T-CONSUME/T-S06VETO/T-MERGE4/L4/M3. No ANSWER-u-pins-* at commit (answers/ rechecked <=15min + pre-commit).
- PARTIAL-u-pins touched throughout; no CLAIM (no queue contention).

## 5. beds (own, first-hand; wall-legal: enc-only + takedec3 + input bytes + own-port traces)

- tmp/upins_probe.py (6 pin cells: takes + first-div + base-sha match), inline prefix/KO-shape/lcp/exhibit probes (in LANE record above).
- tmp/upins-nolega{,-hold}/ (ablation batteries: 32/8), tmp/upins-final{,-hold}/ (ship batteries: 32/8).
- per-site ablation (temp knobs, since removed): EXCEPT=362 heals t84 (dfe3451b), EXCEPT=363 == base bytes; t326 pre-existing in base (full-scan: base take-divs exactly t84+t326).

## 6. repro

make -C tmp/wt-u-pins/port -j4 # 0 warnings
python3 tmp/wt-u-pins/tmp/upins_probe.py # pins (default env)
battery: port/tests/battery/battery.py --oracle tmp/portrepo/oracle_probe \
  --port tmp/wt-u-pins/port/port_cli --out <dir> --seeds 17 \
  --seed-offset 0 --selectors e00,e01,e05,e09 --tier full # 32 = 33-1 NEW 0
holdout: same --seeds 4 --seed-offset 17 # 8 = 8 NEW 0 EVO 0
knob-restore: LZMESH_UPINS_LEGA=1 # s03+s06 revert to base bytes
