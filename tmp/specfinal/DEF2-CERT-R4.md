# DEF2-CERT-R4 — v7 certification (S5.6 band PROBABLE→CONFIRMED)

Date: 2026-09-18. Lane: spec-final clerk (SPEC-APPLY-R4).
Certifies: tmp/specfinal/SPECFINAL-v7.md (1291 lines).
Basis: tmp/specfinal/SPECFINAL-v6.md (1276 lines) + tmp/u34/U34-Q36-LOG.md
full + tmp/twin/TWIN-BLESSED-R2.md full + MAILBOX.md tail.
No base search, no main LZMESH, no evidence, no .c. No commits.

## §1 Certification statement

SPECFINAL-v7 is v6 with EXACTLY the scoped delta in §2: header
identity update + S5.6 band-rule promotion PROBABLE→CONFIRMED on
the Q36 lane-verdict. Body otherwise verbatim (diff-verified §2).
Band rule grade: CONFIRMED (NOT SELECT — SELECT stays on the
tc<=2 emit path; implementer gate on tc<=2 STANDS).

## §2 v6→v7 diff scope (diff v6 v7, 5 hunks, +15 lines net)

H1 L1: title SPECFINAL-v6 → SPECFINAL-v7. Identity only.
H2 v6-L3/4 → v7-L3/6: Version line re-based (v7 = v6 + S5.6
band promotion; v6 = v5 minus R2-F1 history preserved).
H3 v6-L6/7 → v7-L8/11: Changelog re-based (S5.6 promotion only;
F1 carries; R38 extension otherwise unchanged; v7 scope pointer
added: see DEF2-CERT-R4 HERE).
H4 v6-L611 → v7-L615: S5.6 "Transition band [PROBABLE — pool
rule ADOPTED]" → "[CONFIRMED — pool rule ADOPTED per Q36]".
H5 v6-L619/625 → v7-L623/637: "Band stays PROBABLE" block →
"Band CONFIRMED" block: Q36 verdict record (bar ≥18/20 both
arms: clean 20/20 tc7+nff≤1 dc0 + smear 19/19 in-scope dc0;
40/40 self rt-ok; 120/120 cross EQ; 0 splits); v6-G2
corner-cell FILLED (19 tc7+nff1 + E5-6788 nff0); v6-G3
pool-scale 289+39=328 retained non-gating; tc7-clean
supersession (20 Q36 cleans; 32 band-rule cleans above tc4);
gate STANDS framing-side-only (decoder-grade owed Q36 §5c).
H6 v6-L649/650 → v7-L661/665: "band-pool-rule
ADOPTED-PROBABLE" → "ADOPTED-CONFIRMED per Q36" (+ Q35 hunt +
Q36 20/20+19/19 + twin R2 dual-source cites); tension +
R37-FLIP lines unchanged.

NOT touched (verbatim): every other line incl S5.6 pool record
(289/289 Q25-Q28), rows (a)/(b), locus rule, (10,k) extension,
Evidence ledger, S7.4 "delta vs SPECFINAL v6" history line, all
appendices. v6-G2/G3 labels disambiguated with "v6-" prefix at
touch points; Q36's own "G2" (decoder-grade owed, Q36 §5c) is a
DIFFERENT item — never conflate.

## §3 Q36 evidence record (promotion basis)

Source: tmp/u34/U34-Q36-LOG.md (query-probe lane-verdict
relaunch; rig oq.py import-only; inputs oq.py + Q35 log + R2 +
mailbox tail; first Q36 writer storm-killed, no partial).
Verdict §0: BAND-CONFIRMED, bar ≥18/20 BOTH arms.
Clean arm §2: 20/20 PASS-clean (tc==7 + nff≤1 + single-COMP
gate + self rt-ok; all dc0 in-scope; 19× nff1 + E5-6788 nff0
strongest; V2 60/60 EQ). = Q35 §3 20 in-scope (E3-6825 dist
excluded).
Smear control §3: 20/20 class-correct (tc==7 + nff≥2 + gate +
self rt-ok; nff exact 20/20, spread 2..5 both chunks; V2 60/60
EQ). E3-7037 dc=1 modes=514 = dist-scope signature → OUT of
band scope; in-scope subset 19/19. Verdict holds either way.
Tally §4: 40 encodes E01 + 40/40 self rt-ok + 120/120 cross EQ
(X00/X05/X09, 0 refused, 0 DIFF, 0 splits — extends Q35 V2
no-split finding to the 40).
Caveats §5 (verdict-immune, carried): (a) Q35 len-col wobble
(±1–2, transcription slips; rule consumes tc+nff only);
(b) smear-pool dist audit owed lane-side (1 dist hit in 20 →
148-pool needs dist-exclusion before G3 bar arithmetic, as Q35
§5 flagged); (c) decoder grade on 20 clean candidates OWED
(framing-side only — gate STANDS).
Q28 standing carried CONFIRMED (Q35 §4; untouched by Q36).
Q35 hunt credit (via Q36 §1/§5): §3 20 in-scope clean
candidates + §2 smear list (148 pool) + recipe RNG-verbatim
Q34/Q28.

## §4 Twin corroboration record (R2)

Source: tmp/twin/TWIN-BLESSED-R2.md (blessed inputs: R1 +
v6-S5.6 L585-664 window grant + mailbox tail; no fork, zero
emission legs). G1 RESOLVED: rule statement DUAL-sourced —
R38 quotation + S5.6 direct text verbatim-identical
("Pool rule: tc<=2-or-(3..7-and-nff<=1)"). P1/P2/P3 3/3
corroborated vs S5.6 direct, 0 diverged. Full second-vendor
claim ASSERTED for the band rule (PROBABLE grade held THERE —
this cert's CONFIRMED promotion rides Q36, newer than R2's
window; no conflict). R2-G2 (corner unfilled) SUPERSEDED by
Q36 fills; R2-G3 (289 < 500) carried as scale note per §2-H5.

## §5 Gaps / oweds (post-v7)

1. Decoder-grade of 20 clean candidates (Q36 §5c) — gate lifts
only on verdict-grade decoder legs; next-verdict owns.
2. Smear-pool dist-exclusion pass, 148-pool nominal counts +
bar arithmetic (Q36 §5b; Q35 §5 flagged).
3. Q36 len-col wobble is record (transcription slips) — no
action; never cite Q35 len col as exact.
4. v7 spec-leg formal grade rides next-verdict (spec axis still
barred from self-grade: SPECAMEND/spec-final-formal-grade).
5. Mailbox tail at read: file ends L5233 (#108 R148 latest
row); #107 latest refresh; G21-80/20; #109 staging carries
v6-scope + Q29-hunt (predates v7 — v7-fold rides next refresh).

READS: v6-full + Q36-full + R2-full + mailbox-tail. Writes: 2
(SPECFINAL-v7.md + this file). No LZMESH/ contact. No commits.
DEF2-CERT-R4-CLOSED.
