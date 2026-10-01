# HINT-P28-LAZYSLOT (LAZYPRE slot1x knob: 4 pins + per-site + stale census + LWW)

CONSUMES: PINCELLS + SPANPIN + SLOT1X + s47 + guard VOID + h1-clobber
+ lz-gate 706 (never re-derived). TARGET: P28 LAZYPRE-slot1x diet.
Box local, ZERO timing. BEDS: tmp/p28memo/{mkp28.py (LZSLOT1X
knob),lzslot1x.py,lzslotfrag.py,lzslot1x-1475.tsv,lzslotfrag-1475.
tsv,lzslotfrag.tsv,lzfrag-fill.py,lzfrag-fill.tsv,gate706.txt,
lzroster1475.txt,roster1072.txt} on lanes/p28-memo. GATES:
knobs-off probe==cli IDENT 1475/1475 + 1072/1072; gate xcheck 0
mism (6160/854); knob-vs-sim prize 1417/1475 exact (54
diverged-IDENT + 4 DIV, delta -159, mechanism bedded s03-n53:
bytes IDENT, st2 36->21).

## 1. VERDICT: LAZYPRE slot1x NEARLY HARMLESS (4/1475 DIV — ALIVE, narrower than SPAN's 12)

x7 DIV 4, all small-n alphabet: s20-n54 s21-n52 s32-n59 s73-n55
(-e09; n 52/54/55/59). 4/4 INSIDE the SPAN-slot1x 12-pin set (LZ
pins are a subset, not a new surface). Per-leg: x3 1 (s32) / x2 0
/ x1 1 (s73); s20+s21 DIV only under global (multi-leg
interaction, mirrors SPAN 5/12). Prize x7 9,893 live (sim 10,052, delta -159). Per-leg live x3
1,935 / x2 1,962 / x1 6,118 vs sim per-site 1972/1972/6108
(deltas -37/-10/+10: triangulated, no inflation). Text/mixed
IDENT (text prize 0, as predicted).

## 2. Per-site split (PROV replay, gate 706)

Prize partitions EXACT: h3 1972 / h2 1972 / h1 2216 (=6160; h1
36%, h3/h2 32% each). Frag: h3 222 / h2 138 / h1 251 (sum 611 <
854: 243 fragile reads need multi-site skips). Frag>0 cells: h1
247 / h3 183 / h2 115. Site attribution small-anchored (every
direct call emits h3 first; same-pos repeat calls observed),
badruns 0 on 706 and 1475. Knob-DIV ==> site-frag>0 holds 2/2
(s32 s-h3 frag 2; s73 s-h1 frag 1); site-frag without knob-DIV
occurs (duel absorption). Full-1475: slot1x 10052/854/706 EXACT
vs filed; per-site prize h3 1972 / h2 1972 / h1 6108 — the 3,892
dead-read prize is 100% h1 (h1 carries 61% of prize but 29% of
frag; knob x1 6,118 triangulates).

## 3. Liveness discriminators

DIV ⟺ alphabet ∧ n<=64 (4/260; 0/1215 elsewhere). No exact n cut
(DIV at 52/54/55/59, gaps at every other n 18..64). No
input-legible exact rule (same verdict shape as PEEK/SPAN/SLOT1X
hunts). Band rate 1.5% vs SPAN-slot1x 4.1% (12/294) — LZ pins are
the harder-narrower subset; any conditional cover for the 12
covers the 4 for free iff it includes them (check, don't assume).

## 4. LWW checks

DIV ⟹ frag>0: 4/4 (frag 4/1/5/2). Frag underpredicts as usual
(706->4; roster-1072 slice: 224->4). Base writer 706/706 cls-2
(mirrors SPAN 303/303 cls-8); base site h1 467 / h3 161 / h2 78.
Stale: flood 319 / void 226 / pos0 92 / skip 52 / span 14 /
drainpm 3. Cheap serve/clobber tell: void-stale 226 (serve-loss)
vs pos-stale 480 (mask shape, flood-dominated).

## NEEDS

N1: lane holds FULL gate on any 4-pin variant (memo knobs predict,
never ship). N2/N3' stand (0 Air). Staged: take-join drill on the
480 mask-shape cells (dec-DUMP attribution) + conditional-cover
hunt for the 4 (input/duel features) on ASK.
