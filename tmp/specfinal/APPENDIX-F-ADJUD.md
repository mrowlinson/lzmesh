# APPENDIX-F-ADJUD — Stage-6 conflict adjudication (E-B1 / E-B8 / D-B7)

Status: docket CLOSED. 3 rulings (R-E-B1, R-E-B8, R-D-B7) + 1 resolved erratum
(C-ADJ1) + 1 guidance note (C-ADJ2) + 1 clarified non-conflict (C-ADJ4-note).
Logged in AMENDLOG.md §ADJUDICATION. SPECFINAL-v2.md unedited (outside
write-allow); §4 gives exact replacement drafts for coordinator to apply.
Docket source: OPEN-FIXES.md C1 + item 5 (coordinator O3/O4 as docketed there;
DECISIONS.md unread, forbidden).

## 1. R-E-B1: SPEC-WINS — S1.3 Q20 full-only stands (PROVEN)

Conflict (OPEN-FIXES C1): v2 Q20 full-only at boundary (u8 landed) vs port
bare-valid contract (lzmesh.h D5, port_cli low-byte mask, unit+battery bare
vectors) vs MERGE-M1 dual-accept. u7 requests header flip to full-only.

Ruling: the spec stands. Port API boundary MUST accept FULL 0xE00-form only
(full-integer match, no masking); bare values live ONLY below the strip
point (interior dispatch). MERGE-M1 dual-accept MUST revert: it over-accepts
vs Apple on bare inputs, a conformance violation of a PROVEN MUST (same class
as D-B4 over-accept). The port header/CLI/tests encode a v1-era stale
contract (same root cause as every other MAJOR: built vs v1; v2 closed it as
PROVEN) and belong to the D-B9/E-B9 stale-artifact class: re-pin them to
full-form; do not bend the spec to the tests. The 120 unit FAILs + smoke
ENC_ZERO_ASYM that M1 was protecting are test bugs (asserting non-Apple
behavior), not code bugs. u7's request GRANTED in direction; u8's full-only
fix stands as the implementation pattern.

CR backing (boundary = full):
- CR-1030: h3 full-range sweep 0x0000-0xFFFF (65536 rows, covers bare
  0x0000-0x000F): LZMESH bytes from EXACTLY 4 ids (E00/E01/E05/E09). Bare at
  the public buffer API does not yield LZMESH. h5 wide ids (incl 0x1E05,
  0x100E05, negatives) all zero: full-int match, no masking.
- CR-1022 (lldb): dispatcher = sub #0xE00, cmp #0x9, lsl+and vs 0x223, ccmp,
  b.ne reject. The cmp#0x9+ccmp kills out-of-range idx (bare→huge unsigned→
  reject). No shift-mask aliasing path.
- CR-1027 + CR-1033 (port-harness MUSTs): accept exactly {E00,E01,E05,E09}
  buffer-side; reject rest + wide ids; full-int match, no masking.
- CR-040: E00-E0F sweep, 4/16 accepted.
CR backing (interior = bare; why the port evidence does not license
boundary/bare):
- CR-964: msh_encode_buffer S0 dispatches on bare w5 (0/1/5/9); full-form
  0xE05 falls through to fail-0. I.e. the msh layer is bare-ONLY.
- CR-110: public x5=0xE05, msh x5=0x5 — strip happens in the dispatcher,
  outside msh.
- CR-1028: msh_* symbols are NON-exported, dlsym-NULL. No external caller can
  link the msh API, so no port-API conformance claim can anchor to it; every
  byte-identity CR drives full-form IDs through the public buffer API.
- CR-1010/1012/1013: "{0,1,5,9} valid (w5 logged)" = POST-strip w5 values
  observed via lldb on a public-API harness (D00/D01/D05/D09 = E0x); the
  "12 invalid" = the E0x reject set. Bare-looking shorthand for full-form
  selectors (see C-ADJ2).
Zero CRs back bare-at-boundary. Dual-accept matches NEITHER Apple layer
(public rejects bare; msh rejects full).

Coordinator actions (outside lanes): (a) flip lzmesh.h D5 to full-form;
(b) remove port_cli low-byte mask (replace with full-int match + strip);
(c) re-pin unit (120) + battery/smoke bare vectors to full-form;
(d) revert MERGE-M1 dual-accept to full-only entry. No lane code action
beyond (d), already patterned by u8.

## 2. R-E-B8: DEDUP — S3.12.a amended (PROBABLE-strong)

Query (OPEN-AM2-1): on a rep token, are recents updated by dedup (prior
occurrence removed) or plain shift (insert front, shift all, drop slot3)?

Ruling: DEDUP. On repk with k>0: move recent[k] to recent[0], shift
recent[0..k-1] down one slot each, recent[k+1..3] UNCHANGED. rep0 is a no-op
(the k=0 case of the same rule). New-distance update unchanged: insert
front, shift all down, drop slot3.

CR backing:
- CR-140 (MEASURED, 20/20 differential forges): I1 (take rep1 from
  (4,3,2,1)) records state (3,4,2,1) = dedup; plain shift predicts
  (3,4,3,2). I2 (take rep2) records (2,4,3,1) = dedup. The MISMATCH
  alternative isolates the model: MATCH picks dedup.
- CR-140 sel0 no-op: rep0 does NOT shift. Refutes shift-on-every-token;
  dedup explains it for free (k=0 move-to-front = identity).
- CR-141 + round-trip closure: encoder MTF 0..2 behaviorally matches decoder;
  288/288-style MOKs throughout RECENTX prove both sides agree.
- CR-1294 PM-GD3 ("16B recent shift"): the 16B idiom is the widest (k=3)
  case, not every token (k=1 moves 8B, k=0 moves 0B).
- R4-15 (CR-1099): newD D4 recents→[4,1,1,1] = insert-shift-drop for NEW
  dists (unaffected limb).
Not PROVEN (no direct recents dump; states are differential-match
inferences from one artifact family) → normative PROBABLE amendment +
confirmatory vector below. OPEN (minor, new): new-dist value equal to an
existing slot (dedup-vs-duplicate untested) — gate byte-identity on such
cells; decoder/encoder behavior there is unpinned.

Implementer guidance: dec lane plain-shift is a LIVE correctness bug (wrong
d resolution on rep-after-rep → wrong output bytes), currently masked by
D-B1 fetch-fail (COMP never decodes). Land the dedup fix WITH the D-B1/B2/B3
fetch chain, or first COMP output will mis-resolve rep chains. Enc lane keeps
dedup (already correct side). Confirmatory vector (byte-distinguishing):
forge (4,3,2,1) state, take rep1, then rep2: dedup predicts d=2, plain shift
predicts d=3; byte-compare vs Apple.

## 3. R-D-B7: T-PIN — S4.2 T-cell amended (PROVEN id+sum; PROBABLE template)

Query (OPEN-AM2-2): T62912 ACCEPT / T62913 REJECT — what is T? which buffer
sum? Pin exact input shape + sizes + which bound binds.

Ruling:
- T = tok_count. S-11 site hits = tc-8 on T10/T100/T1000 (2/92/992,
  CR-1151). Outputs are 2T+1 bytes all-A on T10→21, T100→201, T62816→125633,
  T62817→125635, T62912→125825 (CR-1151/1155/1152) — all exact.
- T-template (reconstruction, PROBABLE): first-block COMP, litc>=1, lenc=0,
  dc=0, tokc=T, rep-only tokens (no new dists), Σlit_run+Σml = 2T (e.g. T ×
  0x00 = rep0 ml2). Exact token bytes are rounding-invisible (see below).
- Binding sum (PROVEN): 2576 (tables) + 32 (lit: ≥1B → round32; the +32 is
  FORCED — T62912 ACCEPTS so litc≥1 per S4.1.b/Q18) + round32(tok bytes);
  len/dist/dsyms/u32dist all 0B (0->0 rule CONFIRMED, CR-1154).
  T62912 → 62912+32+2576 = 65520 ≤ 65536 ACCEPT.
  T62913 → round32 = 62944 → 62944+32+2576 = 65552 > 65536 REJECT.
  SIGNED b.gt compare per S-SC site (+456/+464, CR-1151). Margin ±16.
- Base 2608 is UNIQUE: the pair forces base ∈ (2592,2624]; 2608 is the only
  32B-achievable sum there. Cross-artifact check: totals 65520 (pass-layout)
  / 65552 (reject, 0-touched) match CR-169 (SCRATCHMAP flips) exactly.
  All 8 ceiling cells consistent (T62816/T62817 A; T62944/T64000/T65000/
  T65406/T65407 R; Ulit65406 R).
- Pal-derived ceiling stays FORBIDDEN (PAL-04 FAIL-doc, CR-1151/1154); F1
  (27.0) cells govern.

Implementer guidance: implement the general S-SC rule — Σ over substreams
of (0 if count==0 else round32up(bytes)) + 2576 ≤ 65536, SIGNED compare,
tables-LAST ((end-S)+0xa10 ≤ 0x10000, end aligned; CR-1294 PM-GD1). Gate on
the T-pair (62912/62913) + R-pair (62880/62881, base 2640 = 2576+tok32+len32,
CR-1097) + multiblock >64K ACCEPT (R2-11, 80004).

## 4. Replacement drafts (coordinator applies to SPECFINAL-v2.md)

D1 — S3.12.a, replace "16B atomic move-to-front shift per token (S3.12.a)"
rule sentence with: "recent[4] MUST init {1,1,1,1}. On a rep token with slot
k>0, the port MUST move recent[k] to recent[0], shifting recent[0..k-1] down
one slot each; recent[k+1..3] MUST be unchanged (the prior occurrence is
removed, never duplicated). rep0 (k=0) MUST be a no-op. On a new-distance
token, the port MUST insert the distance at recent[0], shift recent[0..2]
down, and drop recent[3]. (The '16B move-to-front shift' idiom describes the
widest, k=3, case; it is NOT a 16B shift on every token.) [AMENDED E-B8
PROBABLE; CR-140, CR-141, CR-1294]" + OPEN (minor): new-dist value equal to
an existing slot untested; gate byte-identity on such cells.

D2 — S4.2, replace "(Pal-derived ceiling FORBIDDEN; use 27.0 F1 model
2576+32+32+round32up)" with: "T-cells parameterize tok_count (T10/T100/T1000
→ tc 10/100/100; S-11 hits tc-8). T-template: first-block COMP, litc≥1,
lenc=0, dc=0, tokc=T, output 2T+1 bytes. Ceiling: T62912 ACCEPT (125825B) /
T62913 REJECT (+T62944/T64000/T65000/T65406/T65407 REJECT; T62816/T62817
ACCEPT). Binding sum: 2576 tables + 32 (lit) + round32(tok bytes); T62912 →
65520 ACCEPT; T62913 → 62944+32+2576 = 65552 REJECT (SIGNED compare).
General: Σ(0 if count 0 else round32(bytes)) + 2576 ≤ 65536. Pal-derived
ceiling FORBIDDEN (PAL-04 FAIL-doc). (Corrects '2576+32+32+round32up' for
the T-template: the two-+32 sum is the R-template's; see C-ADJ1.)
[AMENDED D-B7; T-id + sum PROVEN, template PROBABLE; CR-1151, CR-1155,
CR-1097, CR-169, CR-1294]".

D3 — S1.3, no text change (AFFIRMED E-B1 PROVEN). Coordinator may append
"(Layer rule, App-F: interior/bare CRs never license boundary/bare.)".

## 5. New conflicts found

- C-ADJ1 (MINOR erratum, RESOLVED pair-wins): CR-1151 F1 model string
  "2576+32+32+round32up" vs the CR-1151 measured T-pair in the same CR.
  Literal two-+32 sum gives T62912 → 65552 = REJECT, contradicting the
  measured ACCEPT. Mechanism: the R-template sum (tok 1B→32 + len 5B→32,
  CR-1097, base 2640 ✓ there) was transplanted onto the T-template (one tiny
  buffer: lit; base 2608). S4.2 text repeats the string → fixed by D2. The
  0->0 RULE itself (CR-1154, "ruled-out 0->32") is unaffected and CONFIRMED —
  it is REQUIRED by base 2608 (four substreams at 0B).
- C-ADJ2 (guidance, NOT a CR erratum): bare-looking shorthand — CR-1013
  "{0,1,5,9}", CR-969 "route level by low byte", CR-964 w5 values — reads as
  bare-valid in isolation and is the likely source of the port's bare-valid
  misread. No true contradiction: all three describe the post-strip INTERIOR
  (public-API harnesses + lldb w5 = post-strip reg). Layer rule (normative
  guidance): interior/bare CRs never license boundary/bare; the boundary is
  governed solely by CR-1030/1033 (full-int match, no masking). No CR change.
- C-ADJ4-note (clarified NON-conflict, no action): CR-1097 R2-01..05 "62882
  ACCEPT" sits in an R-value list but equals out = R+2 for R62880 (the
  template's out rule stated in the same CR). Consistent with R62880-max
  (sha 3bb6e38d…) + S4.2's 62880/62881 boundary. Unit mix (R vs out), not a
  ceiling contradiction; S4.2 already encodes the correct reading.
- 0 live conflicts remain on this docket. No other new conflicts found in
  lane reads (S1.3/S3.12/S4.2 + cited CRs all cohere after D1/D2).

Wall: SPECFINAL-v2 + AMENDLOG + APPENDIX-E + OPEN-FIXES + AUDIT + FINDINGS
CR-refs only. No lane/port/evidence contact. No commits.
