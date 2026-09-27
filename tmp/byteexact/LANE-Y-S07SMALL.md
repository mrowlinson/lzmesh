# LANE-Y-S07SMALL (wave-Y F1 solo s07-n4095 e09; branch lanes/y-s07small)

BASE: lanes/lane-4 @ c64ea926 (full-16/hold-7, tmp/verify-x/m8-*). WT tmp/wt-y-s07small.
STYLE: caveman. TAG: y-s07small. JOB: pin takes/divs/bytes across TC2N on/off;
bed DIV mechanism finder/schedule-rooted. NO veto-narrow/store-veto (dead 3x).
ARMS: o=oracle_probe, b=base port_cli, n=wt-x-tc2rework TC2N, t=n+VEB_TC=4.

## 0. SCORE (default env, base tmp/verify-x/m8-{full,hold})

- full-4sel 17 seeds (12784 cells, 529.7s): 16=16 NEW 0, byte-IDENTICAL (sorted
  diff clean vs m8-full findings). EVO 0 (bed-only, no port delta).
- holdout 4 seeds (3008 cells, 103.0s): 7=7 NEW 0, byte-IDENTICAL (sorted diff
  clean vs m8-hold findings). EVO 0.
- Port delta: NONE (bed-only lane; mechanism bedded, flip path named, no code).
- Gates: build 0 warnings; unit fail=0 (roundtrip 131/0, s3padsim 8/8).

## 1. PIN: takes/divs/bytes across TC2N on/off (y0_repro.py; memo-exact)

- o2395 da0f09b6 / b2397 48f66a19 / n2399 e647a58f / t2395 da0f09b6 IDENT-o.
- ntakes o686/b683/n684/t686. ndiv o-vs-b 573 fd[15,16,115..]; o-vs-n 511
  fd[115..]; o-vs-t 0. n-stock == b bytes EXACT (knob valid).
- #15: o(346,23,3,77)=n=t, b(347,24,3,109). #16 run-shift healed under n.
  #114 (1260,10,3,549) IDENT all. #115: o/t (1263,0,3,70) S=1193 vs b/n
  (1278,15,3,92) (15-lit cover of 1263..1277).
- TC2 DIV 2->4 = healed #15 re-codes tail: n-vs-b IDENT thru byte 86, div
  87..2398 continuous + LEN+2 (y4). Prefix d(n-b): 0 thru 800; -2 @1000
  (nd=0!); +2 @1263 (nd=0!); #115 fires (1263,1300], nd 4->511 by full.

## 2. #115 FINDER-VISIT BEDS (y1/y2; visit ALIVE, decline len-specific)

- Atlas Q1263 SOLE (3,70,1193); Q1261/62/64/65/66 EMPTY. lcp=3.
- Oracle @1263 from n in (1270,1300]; port NEVER @1263 11/11 prefixes, NEVER
  from S1193 anywhere. KO@Q + KO@S kill o-take 2/2; port noop 2/2.
- Port litrun KO sweep [1263,1278]: 16/16 change bytes (+18/+19) — reads all.
- TR (S-side, Q intact): L4 port STILL NEVER; L5/6/8 port TAKES (1263,0,L,70)
  EXACT o-shape. Q-side L8 concurs. => finder queries 1263, serves len>=5
  from S1193. s05-SCHEDULE-GAP DEAD here. Global floor DEAD (#114 len3 taken).

## 3. #115 SLOT-STATE (y3/y5; SHADOW-shape, 9 lifts)

- Exhaustive port lift-scan KO@[0,1263): 9/1263 reveal o-shape EXACT
  (1263,0,3,70): [563,564,565] [810,811,812] [1188,1189,1190]. Memo 10th (854)
  NOT reproduced (None 3/3 b + n). Narrow arm: same 9/9.
- Value-indep 3/3 all 9 (presence). Edges sharp (562/566/809/813/1187/1191
  None 2/2). lcp(holder,1263)=0 all 9 (cannot verify => D3-stop shape).
- Roles: 563-5 litrun@M566, 810-2 litrun@M836, 1188-90 match@M1188(3,378).
  S1193 = lit-off2/run6@M1197 (V-lit). o/b takes IDENT at all holders.
- Q1 verdict: (a) SLOT-SHADOW favored (servable-behind-holders + TR5-outrank);
  (b) TWO-PATH formally open (len5-bypass mechanism = memo ask + generality).

## 4. CASCADE BOUND + ROOT2 @1918 (y6/y7/y8; chain, not noise)

- Fix-arms KO563 == TRL5 exactly: #115 fixed all arms, fd->220/221, ndiv
  o-vs-b 573->437, o-vs-n 511->337. #115-cascade BOUNDED (~105 takes #115-219).
- Root2: port (1918,4,3,1638) S=280 vs oracle 11-lit cover. OPPOSITE direction
  (overfire). On BASE input too (b#219; cascade-masked, not KO artifact).
- Atlas Q1918 SOLE (3,1638,280); neighbors EMPTY. Oracle NEVER@1918 6/6
  prefixes; port @1918 from n in (1925,2000]. KO causal port-side 2/2.
- Dist-cap DEAD (oracle len3 to d3983; top-6 IDENT both sides).
- Oracle lift-scan KO@[0,1918): 3/1918 reveal p-shape EXACT (1918,4,3,1638):
  [715,716,717], value-indep 3/3, lcp 1/0/0, litrun@M720. => ORACLE-SLOT-SHADOW
  self-bedded (Q2 ask-a CONFIRMED; duel/floor/skip dead).
- TC4-IDENT heals ALL incl @1918 => stores-only suffices; duel/skip secondary.

## 5. MECHANISM VERDICT (bed-precise; flip path named, not coded)

- s07-n4095 e09 tail = ROOT CHAIN: #15 (healed by TC2N) -> #115 underfire
  (W1193 shadowed; 9-lift map; TR5 outrank) -> ~105 cascade -> @1918 overfire
  (oracle-side 715-7 shadow; port takes what oracle's slot blocks) -> ...
- Bytes-div root: takes-rooted at every n where plen differs (y4 curve); +2
  TC2 DIV = partial-rule re-code, mooted by full stores (TC4 IDENT).
- Flip path: full bit2 rule (store-more incl V-lit; TC4 end-state demoed
  byte-IDENT). NOT veto-narrow (banned + falsified). Rule-coding = memo-grade
  (HINT-TC4FULL-M1X); lane codes no store change per finder/schedule mandate.
- Open (memo): Q1 len4/5-boundary law + 257/632 generality; Q2 segment census
  (#221/#282/#314/#548/#557/#564/#581/#682 classes).

## 6. MAILBOX

- Filed: QUESTION-y-s07small-1 (TR4/5 split: slot-rank vs finder-path) +
  QUESTION-y-s07small-2 (@1918 oracle-decline reason). Quota 2/2. PARTIAL 5x.
- Consumed (inspected): A-x-tc2rework-1 (8-row table, veto MOOT), -2 (V-lit
  257/632/1193 STORE 3/3 + TC4-heal), -3 (3216 moot, proxy 6th-kill, companion
  refuted), A-x-pins-2 (tail-cascade, narrow==o thru 1263), A-w-consume-1
  (con1 recipe), A-x-e09bulk-1/2 (shadow holders H1348/H550, s05 virgin),
  b_s05/b_s07small/b_shadow banked beds (m2tail-x).
- No ANSWER-y-s07small-* at commit (async); answers/ re-checked <=15min +
  pre-commit. Q1-partially + Q2-ask-a self-bedded (append on ANSWER arrival).

## 7. REPRO

make -C tmp/wt-y-s07small/port -j4  # 0 warnings
make -C tmp/wt-y-s07small/port unit  # fail=0
for f in y0_repro y1_visit y2_tr y3_lift y4_divattr y5_holders y6_fixarms y7_root2 y8_olift; do python3 tmp/wt-y-s07small/tmp/y-s07small/$f.py; done
battery: port/tests/battery/battery.py --oracle <abs>/tmp/portrepo/oracle_probe --port tmp/wt-y-s07small/port/port_cli --out tmp/wt-y-s07small/tmp/y-s07small/bat-full --seeds 17 --seed-offset 0 --selectors e00,e01,e05,e09 --tier full
holdout: same --seeds 4 --seed-offset 17 --out .../bat-hold
