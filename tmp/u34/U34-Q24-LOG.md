# U34-Q24-LOG (probe hunter, DEF-2 consolidation round 24)

Wall: read Q23-log + SPECFINAL-v3 (S5.6/RULE-PADHI/R-058 context) + MAILBOX
tail only; oq black-box (docstring + trial runs, source never read); zero
port/evidence/main-LZMESH contact; writes q24/ + this file only; no commits.

## 0. Verdict up front

- Row (a) L00-path: CONFIRMED home x3 + away x3 (+mass). 30/30 listed lanes
  B-exact ((7,6)->32 x15, (7,7)->96 x14, (9,4)->8 x1); 178/178 unlisted lanes
  P=0. Zero misses over 26 tc1 cells (u128/u96/u160/u192/sk1).
- Row (b) distc=0 universal: refutation CONSOLIDATED. 6/6 new listed non-L00
  lanes non-emit (4 SMALL + 2 ZERO); combined Q23+Q24 17/18 non-emit, sole
  emitter f37 (B-emit rate 1/18; Q24 recurrence 0/6).
- New paydirt: (i) first (9,4)->8 B-exact (u192-f7 lane1) — row (a) extends
  past (7,.); first lastL=9 lanes; (ii) new small pads P=48, P=6 on (7,6);
  (iii) S codebook {3:6,4:1,7:11,8:26} reproduced 48/48 (same class as Q23);
  (iv) 42 new unlisted multi-token shapes (75-116); (v) lane0 listed on L00
  (u128-f2, u160-f3/f8, u192-f5) — listed locus is not lane-1-fixed.
- Machine: fresh decoder reimplementation; 73/73 replay byte-exact,
  raw_total=ds+2 universal, Kraft exact, slice-checks pass, det 73/73.

## 1. Probe design

| Series | Texture | Levels | n |
|---|---|---|---|
| home | uniform u=128 n=1770 f0-24 | e01 | 25 |
| away | uniform u=96/160/192 n=1770 f0-9 + u128 f25-49 | e01 | 55 |
| skA/skB | sk1 20:1 (7x200+37x10 u=44) f500-799 | e01 | 300 |

Total 380 oracle encodes, 380/380 rt-ok. Generators documented in sweep24.py
(Q24's own; Q23's m-labels differ but S codebook + class match exactly).

## 2. Sweep census (footers only)

- home: 25/25 single-HUF lit-only dc=0 (modes=10: lit-HUF/tok-REPEAT/
  len-RAW/dist-RAW); 21 tc1 + 4 tc2; litc=1770 (tc1) / 1768 (tc2).
- away: 55/55 same modes; 54 tc1 + 1 tc2 (u96-f9); litc as home.
- skA: 76/150 dc=0 single-HUF (tc 3-23); rest dc1-4. skB: 82/150 dc=0
  single-HUF (tc 1-24, incl one tc1 f734 + one tc2 f730); rest dc1-3.
- Row-(b) pool: 158 dc=0 lit-HUF cells; 110 tok-HUF multi-HUF EXCLUDED
  (lane C continues past lit section — mid-stream pads invalid); 48
  single-HUF decoded (46 multi-token + f734 tc1 + f730 tc2).

## 3. Decode: 73 cells TRUE-parsed (fresh implementation)

Index invert -> 8 lane payloads -> lane0 65b meta+bitmap -> meta Kraft-32 ->
used=8*popcount lengths round-robin (lane i%8) -> scatter ascending -> main
Kraft-1024 -> litc symbols round-robin from lane0. Aux [9..bo): tok const/
bytes + len bytes in fetch order (exact-consume asserted). Per lane: C,
lastL, k=(-C)&7, m=C&7, P sliced, listed=(lastL,k) in B-TAB. Wire bits
LSB-first accumulated MSB-first, shortest-first match (Q23 V3 rule).
- 73/73: Kraft exact both levels, slice-checks pass (last-code bits match
  canonical on all 584 lanes), det True, rt-ok.
- Replay 73/73 byte-exact (all-rep path, recents pinned d=1): raw_total =
  ds+2 universal (terminator clamp reconfirmed), lc_used==lc, lit_used==
  litc, selset={0} all. Modes: tok-REPEAT x55, tok-RAW x18 (len-RAW all).
- PAD1: 406/406 clean on tc<=2 (incl skewed f734/f730); misses ONLY tc>=3
  multi-token (103 lanes, tc 3-20) — Q23 tc/L00-scoping reconfirmed.

## 4. Row (a): L00-path home x3 + away x3 (+mass)

Home (U-u128n1770): f0 lanes 1+6 (7,6)->32 EXACT; f1 zero listed, all P=0;
f2 lanes 0,2,3 (7,7)->96 + lanes 5,6 (7,6)->32 EXACT.
Away: A1 u96-f1 lane4 (7,6)->32; A2 u160-f0 lane3 (7,7)->96 + lane7 (7,6)
->32; A3 u192-f0 lane4 (7,7)->96 — all EXACT, all other lanes P=0.
Mass: all u160 f0-9 + u192 f0-9 + u96 f0-1 decoded: every listed lane exact,
every unlisted lane P=0.
PAYDIRT u192-f7 lane1 (9,4) P=8=B EXACT: first B-TAB (9,.) hit, first
lastL=9 lane (maxl 9-10 cells: u160 all maxl9, u192 maxl9-10). lastL=10 as
lane-last STILL unobserved (maxl-10 cells end lastL 7/8). Unlisted (9,k):
(9,1) P=0, (9,0) k=0 — consistent (unlisted -> zero).
Tally: 30/30 listed exact, 178/178 unlisted zero, 0 misses, 26 cells.

## 5. Row (b): refutation consolidation

6 new listed non-L00 lanes, ALL non-emit:

| Cell | m | tc | lane | lastL | k | P | B-TAB | Class |
|---|---|---|---|---|---|---|---|---|
| S-sk1f619 | 980 | 10 | 1 | 7 | 7 | 1 | 96 | small |
| S-sk1f679 | 967 | 10 | 2 | 7 | 7 | 1 | 96 | small |
| S-sk1f686 | 967 | 4 | 4 | 7 | 7 | 0 | 96 | ZERO |
| S-sk1f728 | 965 | 20 | 5 | 7 | 6 | 48 | 32 | small |
| S-sk1f728 | 965 | 20 | 7 | 7 | 7 | 0 | 96 | ZERO |
| S-sk1f796 | 968 | 12 | 7 | 7 | 6 | 6 | 32 | small |

- Combined Q23+Q24: 17/18 listed non-L00 lanes non-emit (6 exact-0 + 11
  small); sole B-emit f37 (7,7)->96. f37 recurrence 0/6 this round.
- Non-L00 same-(lastL,k)->different-P grows: (7,6)->{0,1,3,6,16,48}
  (NEW 6, 48), (7,7)->{0,1,65,96}. Gate NOT a pure function of
  (lastL,k)+block-dc off L00 — reconfirmed with 2 new P values.
- 42 new unlisted multi-token dc=0 shapes (75-116, incl 7 all-zero-pad);
  nzpad 0-7. 12 listed-vs-unlisted split cells total now (Q23 12 + Q24 6
  listed lanes; pads==B-TAB-vs-0 comparison reached twice: f37 B-side,
  Q24 ZERO-side x2 new).

## 6. DEF-2 draft-row text (hunter draft; DEFS owned by apply lane)

DEF-2 row (a) [SELECT — L00-path gate]: "On the single-token path (tc==1)
with distc==0, a lane whose (lastL,k) is in B-TAB MUST emit P==B-TAB(lastL,
k) exactly, and a lane whose (lastL,k) is outside B-TAB MUST emit P==0."
Evidence: Q24 30/30 + 178/178 (26 cells, 5 textures) + Q23 8/8 + clean-zero.
Covers (7,6),(7,7),(9,4). Listed locus: any lane incl lane0.

DEF-2 row (b) [REJECT as universal — distc==0 gate]: "distc==0 alone MUST
NOT imply B-TAB emission. Off the L00 path (tc>1), listed (lastL,k) lanes
decline (P==0) or smear (small P not in B-TAB row); observed non-emit
17/18 (6 zero + 11 small), sole emit f37 (7,7)->96 at 1/18."
Refutation shapes: 67 (Q23 8-74) + 42 (Q24 75-116) unlisted multi-token
dc=0 cells; (7,6)->{0,1,3,6,16,48}, (7,7)->{0,1,65,96} non-functional.

Selectable-row language for spec: SELECT row (a) with path guard tc==1
(L00); REJECT row (b) universal; carry f37 as 1/18 residue — no gate
refinement without recurrence-rate data (Q24 adds 0/6).

## 7. Gaps / next-hunt input

1. B-TAB rows (9,5/6/7),(10,4/5/6/7) untested on L00 (lastL-10 lane-last
   never observed; lastL-9 only as (9,4)/(9,1)/(9,0)). Hunt: larger n or
   alphabets pushing maxlen-10 with late long codes (u192 maxl-10 ends 7/8).
2. f37 recurrence: 1/18 overall, 0/6 Q24. Needs more (7,k) non-L00 samples
   (S seeds 800+, other 20:1-family shuffles).
3. Small-pad origin still open (speculative tok-HUF bytes vs writer-set);
   new values 48/6 join {1,3,16,65}. Packer-side visibility needed.
4. 110 multi-HUF dc=0 cells excluded: pads there need chained-substream
   (tok-HUF continued-offset) C — decoder extension, not hunter math.
5. Q23 m-label vs Q24 outlen mismatch (2000/2100 vs ~975 same class):
   generator detail differs; class pinned by codebook 48/48 + footer shape.
   No impact on adjudication (pads are per-lane, generator-agnostic).

## 8. Files

q24/: sweep24.py run24.py batch24.py decode24.py pool24.txt
sweep24-{home,away,skA,skB}.json res_q24.json (183 rows: 73 single-HUF
decoded w/ out_hex + 110 multi-HUF excluded) res_q24_probe.json (last probe
batch, superseded by res_q24.json).
Primary x3: U-u128n1770-f2 (L00 5-listed) / U-u192n1770-f7 (first (9,4))
/ S-sk1f728 (double-listed non-emit P=48/0) — full 73 filed.
