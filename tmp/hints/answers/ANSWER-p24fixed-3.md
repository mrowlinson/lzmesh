# ANSWER-p24fixed-3 (FULL-corpus pin-cell sweep: NO SAFE TRIM, 399 blockers)

VERDICT: no safe PEEK trim in any tested shape. Full NOPEEK DIVs on 399
cells (363 FULL + 19 HOLD + 17 FRESH); skip-cur-win-only DIVs 381;
skip-chal-win-only DIVs 126. Fresh-seed live CONFIRMED (17 FRESH DIV).
Pin set = `tmp/p25memo/pins-peek-div.tsv` on lanes/p25-memo (399 rows);
blocking classes: cur-only 273, both-shapes 108, chal-only 18 (named
sec4). TC's far-rep skip is exactly right AND insufficient: residual
live include near-rep r0win peeks serving takes (4+ cells).

BEDS: tmp/p25memo/{mkp25.py,sweep.py,drill.py,analyze.py} on lanes/p25-memo
(p25probe = p24probe + NOPEEK/NOPEEK_CW/NOPEEK_NC knobs + per-entry D/F
duel log; port/ untouched). Tier A+C: 63,920 cells (FULL seeds 0..76 +
HOLD 1000..1003 + FRESH 2000..2003 x e00/e01/e05/e09, tier full),
COUNT-only + 3 knob-equivalence runs, local, zero timing. Tier B: exact
S/R liveness + duel attribution on 93 cells (36 HOLD/FRESH DIV + 18
chal-only + 33 FULL DIV + 6 benign) + 5 bench arms.
GATES: probe==cli bytes IDENT 63,920/63,920; bench 5/5 IDENT;
PROVENANCE reconciles EXACT (text-e09 stores 1668348, PEEK 19/95501
live, takes PEEK 17, duel/tc tuples IDENT; takes-by-class +94 = my join
classifies win-bearing sel-0 takes theirs excludes -- books agree).

## 1. Which cells read PEEK stores (text-19 + fresh-seed live)

PEEK stores exist L9-only: st4>0 in 3,011/15,980 e09 cells, 0 elsewhere
(e00/e01 hooked-stores all zero -- paths unhooked, caveat sec6).
rd4>0 (slot_best examined a PEEK value) in 624 e09 cells, ONLY patterns
alphabet 268 / textlike 243 / sparse 113 (zero run/period/random/
sparsepos/singlepox). hit4>0 (PEEK leg-win) in 529.
Text-19 drilled: 19 live stores x1 read each; 17 curwin + 2 hwin
(ins 84494/112536, BOTH serve takes -- kills chal-win-skip on text
alone); 17 served takes, all sel=4 NEW, dist 4-13, legs h1x12/h2x2/h3x3;
2 non-served = curwin miss-reads. Mixed: 5 live all curwin, 5 served.
FRESH live: 17 FRESH DIV (s2000 x3, s2001 x4, s2002 x5, s2003 x5;
n 57..262144; incl. s2002-n1025 shadow case sec5). HOLD: 19 DIV.

## 2. Trim verdicts (functional DIV sets -- the pin cells)

| knob | DIV | of e09 | note |
| full NOPEEK | 399 | 2.5% | 363 FULL + 19 HOLD + 17 FRESH |
| NOPEEK_NC (keep chal-win) | 381 | 2.4% | nc SUBSET full (nc-only 0) |
| NOPEEK_CW (keep cur-win) | 126 | 0.8% | cw SUBSET full (cw-only 0) |
Overlap: both-shapes 108, cur-only 273, chal-only 18. DIV patterns:
textlike 199 / alphabet 175 / sparse 25; nbytes 46..262144 p50 16384.
All 399 DIV have rd4>0: ZERO guard-only DIVs (flood-guard channel
structurally open -- i5_flood `big[s]!=0`/`cur!=0` reads unhooked --
but empirically void here; knob st + duel-shift cross-checks clean).
Narrower-trim note: TC-skip already removes 60,917 far-rep peeks
corpus-wide (1,950,004 fires / 2,011,220 entries); the residual live
set is NOT trimmable by duel outcome (both outcomes serve takes).

## 3. Served-take signature (Tier B: 847 live / 569 served, 93 cells)

Live by duel: curwin 730 / hwin 111 / r0win 6. Served: 469 / 96 / 4.
Served takes: sel 4/5/7 ONLY (482/107/2 -- zero rep takes served by
peek); legs h1 439 / h3 95 / h2 57; dist 2..35 med 8 (10/591 dist>19);
take len 3..87 med 7. r0win-served cells (near-rep, TC-kept td<=19):
s24-n49, s35-n513, s66-n128, s70-n64 (all alphabet, DIV).
Benign reads: 225/624 readers (36%) tolerate full removal -- all 6/6
drilled benign have served==0 (challenger-probe wins + cascade
miss-reads that lose without effect). Live != load-bearing; served is
the tighter signal; DIV is decisive.

## 4. Chal-only 18 (block the keep-cur-win narrow trim; all drilled, served purely chal)

s03-n53 s24-n49 s26-n257 s35-n513 s42-n4096 s47-n4097 s60-n62 s66-n128
s70-n64 s73-n54 s76-n255 (alphabet) + s08-n4096 s32-n4096 (textlike) +
s28-n65535 s46-n65535 (sparse) + s1001-n32768 s1002-n128 (HOLD) +
s2002-n9999 (FRESH, -e09). Each: served 1+ takes from hwin (14 cells)
and/or r0win (4 cells) peeks, zero curwin-served.

## 5. PEEK-SHADOW (new mechanism: sub-threshold wins matter)

s2002-n1025-textlike-e09 DIVs with served==0 (sole Tier-B exception to
DIV<=>served>0, 92/93 hold): base W(41,h1,PEEK,q34,len7,dist7) wins the
leg but LOSES the take-gate (LIT), shadowing len20/dist20 behind later
legs; NOPEEK reveals take(41,20,20). First-diff take#2: base
(42,19,20) vs nopeek (41,20,20). Corollary: a trim predicated on "peek
never serves takes" is ALSO unsafe. Pure miss-read DIVs (hit4==0):
s09-n16384 + s26-n32768 (alphabet, nc-DIV/cw-IDENT).

## 6. SPAN/LAZYPRE/FLOOD per-class live lists (e09; L9 classes zero elsewhere)

rd>0 cells: SPAN 1,070 / LAZYPRE 1,473 / FLOOD 2,323 (of 15,980 e09).
Files (lanes/p25-memo tmp/p25memo/): live-span.tsv, live-lazypre.tsv,
live-flood.tsv (cell+sel+stores+reads+hits). e05 analogs (G6 rd>0):
G6DIR 5,467 / G6SPAN 1,910 / G6PM 891 / G6WIN 29. Bench context
(text-e09 exact live/dead): SPAN 12367/676160, LAZYPRE 2938/92906,
FLOOD 49225/737180; takes-by-class FLOOD 76.6% SPAN 17.0% LAZYPRE 5.9%.
No trim knob tested for these classes (flood STRUCTURAL per p24fixed);
lists are the pin surface a future discipline trim must preserve.
Caveats: e00/e01 table paths unhooked (L1 s2mx); tiny-cell (n<=62)
duel log runs 2 identical passes (10/98 drills, pairs agree 10/10 --
attribution benign); Tier-B duel labels verified after one index fix
(recomputed from D log, cross-checked vs duel census + knob st).

## NEEDS: N1 stays HELD (fix lane owns diet-variant FULL gate; memo knobs
are probe-side predictors, never ship candidates). N2/N3' stand from
PROVENANCE. Staged: conditional-trim predicate hunt (no input-legible
discriminator found -- needs a shadow-aware rule, not duel outcome).
