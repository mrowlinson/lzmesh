# ANSWER-p28lazy-2 (window attribution on UNK + noslot noh3 cells)

Bed: winattr.py — base PROV vs SPANTAB=1 PROV (p27probe), paired
R/W-lockstep replay (S lines update per-arm tables freely): first
R read whose value differs (live-first-fragile) + first W line
that differs + W-at-m per arm. 10/10 DIV reproduce. NOTE: s66 is
BOTH UNK and noslot, so 7+4 = 10 distinct cells (not 11).

Per-cell (take# fidx, m, liveR window/slot/base-c/knob-c, W-at-m):

| cell | fidx/m | liveR win/slot/base->knob | W-at-m base->knob |
| s03-n262144 | #7 m45 | R83 (0,1476) c9->c1 win41 | c9->c1 FLIP (own window) |
| s17-n65537 | #520 m3254 | R5304 (0,3655) c8->void win2062 | IDENT c9 |
| s19-n65535 | #28 m145 | R189 (0,1757) c8->c9 win86 | noslot both |
| s2001-n58 | #0 m3 | R24 (0,2042) c8->c9 win14 | noslot both |
| s25-n4095 | #5 m25 | R9 (0,1323) c8->void win5 | IDENT 2/8 |
| s32-n59 | #0 m5k | R32 (0,1794) c8->c5 win12 | IDENT 3/5 |
| s46-n52 | #4 m24 | R27 (0,438) c8->void win11 | c2->c4 FLIP (q11->16) |
| s55-n65535 | #1043 m5559 | R3391 (0,2049) c8->void win1266 | IDENT c9 |
| s66-n55 | #0 m4k | R20 (0,3564) c8->void win9 | IDENT 2/5 |
| s69-n16384 | #12 m72 | R158 (0,409) c9->c1 win67 | c9->c1 FLIP (own window) |

(m5k/m4k: btake SHORT, m from ktake; s32/s66 base emits 0 takes.)

Findings:
1. Sim-firstfrag slot == live-first slot on 8/10 (all but s03/
s69); sim stale class EXACT live on 8/8 (void x5 UNK, c9 x2,
c5 x1). Enclosing windows identical both arms at liveR.
2. Pattern-B (s03/s69): live-first is a downstream c9-vs-c1 read
(sim tracks cls-8 only, misses it); the flipped take's OWN
window carries a c9->c1 winner flip (liveW = WDIV at pos=m).
Root cause upstream in store-stream divergence (knob-direct +
guard-consequential skips); sim-frag>0 still holds (LWW
soundness intact: DIV ==> sim-frag>0 on 10/10).
3. W-at-m: IDENT 5 (s17/s25/s32/s55/s66 — flip purely
downstream len/dist), FLIP 3 (s46 c2->c4, s03/s69 c9->c1),
noslot 2 (s19/s2001 both arms — rep/lit takes).
4. First-W-div shapes: WDIV 5 (same-query winner-class flip:
s32 c8->c5, s2001/s19 c8->c9, s03/s69 c9->c1) + TYPEDIV 5
(base-W vs knob-D/R structural: s25/s46/s66/s17/s55).
5. Window-vs-m gap both directions: forward (s25 win5 -> take
m25; s17 win2062 -> m3254) and backext-shape (s2001 win14 ->
take m3; s32/s66 knob-only takes).

GATES: DIV 10/10 reproduce; lockstep R/W paired (no
pre-divergence misalignment); sim stale 8/8 live-EXACT.
BEDS: tmp/p28memo/{winattr.py,winattr.tsv,winattr11.txt,
winattr-smoke.txt} on lanes/p28-memo. LOCAL, no Air.

## NEEDS

N1 HELD. N2/N3' stand. Nothing further staged (staged offer
consumed; LWW book-keeping inputs delivered).
