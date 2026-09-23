# APPENDIX-G-EDGE — Stage-6 spec-edge rulings (C11 / R-015/R-016 / Q13-R116)

Status: docket CLOSED. 3 rulings (R-C11-CLOSE, R-R15-EDGE, R-Q13-CELL)
+ gaplog SPEC-QUERY sweep (none) + 2 new flags (C-NEW1 OPEN,
C-NEW2 watch). Logged in AMENDLOG.md §EDGE-ADJUDICATION.
SPECFINAL-v2.md unedited (outside write-allow); §6 gives exact
replacement drafts for coordinator to apply.
Docket sources: OPEN-FIXES.md + REFRESH4/REFRESH6-NOTES.md (C11 +
ds-only edge items) + APPENDIX-E/F + AUDIT.md + SPECFINAL-v2 +
FINDINGS.md CR-refs only. GAPLOG-u6q (full) + GAPLOG-u21 (absent).
No lane/port/evidence contact. No commits.

## 1. R-C11-CLOSE: M17-regression-scope conflict — closure CONFIRMED (binding principles recorded)

Conflict (triage C11, refresh4 P0): M17 scope (dec-u6k stop-at-fill
+ port_cli min-cap) closed EXP-5 / REV-non-e00-8 / ZA-valid-131 but
introduced TRUNC-1024 (2,698 port-1024-prefix vs oracle-full) +
REV-1968 (1,968 new port-accepts). Triage closed C11 via M20
one-line cap fix (env-when-set else walk) + R5 verdict (both
regressions gone, all R4 closures kept, 0 new rows; holds R6).

Ruling: the triage closure stands and now binds as spec. Two
principles decide it; the first is new guidance, the second
reaffirmed:
(a) Caller-cap rule (NEW, PROBABLE): a caller that sizes the decode
destination MUST pass the S1.8 walk-exact size when no explicit cap
is configured, and MUST pass an explicitly configured cap through
unchanged (env-when-set). A caller MUST NOT substitute a small
default cap when none is configured. The TRUNC-1024 root cause was
exactly such a substitution (0->1024 fallback truncated
oracle-full outputs to 1024B prefixes); M20's removal of the
fallback + R5's 2,698->0 verdict is the positive proof.
(b) Decoder cap-stop-first (REAFFIRMED, PROVEN): S4.5 silent
truncation + S4.8 loop order (cap-stop before bad tag; return on
END, ignore trailing) already normative; C11 adds no decoder-side
exception.

CR backing:
- CR-1098 R3-11..13 (MEASURED): cap5 stops before bad tag ret5;
  cap20->0; V0 cap5->5. S4.8 loop order pinned.
- CR-1098 R3-17 (MEASURED): 16 trailing bytes after END ignored,
  ret5. Decoder returns on END.
- CR-1146 R8E1/R8E2 (MEASURED, all legs): cap0->0, cap10->10+prefix,
  cap1000->1000+prefix, prefix-verified. S4.5 silent-truncation.
- CR-1209 A2-39 (MEASURED): cap4101 ret4096 beyond0. A2-27: encode
  caps1..10 ALL ret0 (no encode trunc-cap; caller rule is
  decode-side only).
- TRUNC root mechanism (0->1024 fallback) is triage-reported (R4
  campaign), not a CR: hence (a) is PROBABLE, not PROVEN. The
  decoder-side half (b) is PROVEN by the CRs above.
Zero CRs support default-cap substitution or decoder-side
truncation exceptions.

Implementer guidance: CLI/harness authors implement (a) verbatim
(env-when-set else walk-exact; never a small default). Decoder
authors change nothing for C11. Regression gate: keep R4R1/R4R2
(TRUNC) + R4R3 (REV) as pinned cells; any future cap-path edit
must re-run them before merge.

## 2. R-R15-EDGE: ds-only-mutant cap512 edge — IMPL-DEVIATION, fail-closed tolerated (PROBABLE interim)

Edge (COMP-VERIFY-R4 via REFRESH4-NOTES; report itself outside
wall): 1 mutant edge, ds-only at cap512, port STRICTER than oracle
(port refuses, oracle emits prefix), fail-closed. Docketed as
S4.3/S4.5 order, R-015/R-016 open. Not an EXP break.

Ruling: the port behavior is an IMPL-DEVIATION in the fail-closed
direction, TOLERATED interim. The normative behavior is cap-prefix
with end-checks skipped. Precedence rule (PROBABLE interim): cap-stop
PREEMPTS end-check refusal — when cap < ds the decoder MUST return
cap with the correct prefix and skip C17..C21 refusal. Generalizes
one MEASURED class (below) to all end-checks; the lldb PC-order
mechanism stays OPEN under R-015/R-016.

CR backing (centerpiece MEASURED):
- CR-077 truncation carve-out (MEASURED): the SAME tokc2 C21 mutant
  that refuses at full cap (token1 fills exactly -> 0) decodes
  cap50 -> 50 A x50 exact, "checks skipped". Cap-stop preempts C21
  refusal on Apple, byte-exact.
- CR-1146 (MEASURED, all legs): silent-truncation prefix-verified
  at cap10/cap1000.
- CR-1098 R3-11..13 (MEASURED): cap-stop-before-bad-tag loop order;
  the precedence ruling extends this order to end-checks by the
  CR-077 carve-out.
- CR-1102 (INFERRED port MUSTs): E1-model order (end-checks after
  full replay; C15 collapses into C18); U2 carries end-check
  relative order as open.
- CR-1256 reject-PC (MEASURED): C17 reject PC mapped (+2900s->3556);
  C18..C21 PCs unmapped — consistent with order-OPEN, behavior
  (ret/prefix) still pinned by CR-077/CR-1146.
Not PROVEN: single measured class (tokc2/C21/cap50) + second-hand
mutant shape (ds-only cap512 details live in the forbidden
COMP-R4 report). Hence PROBABLE interim + discriminating cell.

Discriminating cell (prescription): forge the ds-only cap512
family (ds-only mutation of a valid COMP stream, cap ladder
{ds-1, 512, ds, ds+16} + full-cap control), byte-compare port vs
Apple on (ret, prefix bytes). Expect oracle: prefix at cap<ds,
refuse-or-accept per end-checks at full cap. Port MUST converge to
prefix-at-cap<ds; refusal there stays a tolerated deviation until
R-015/R-016 close. Gate conformance on this cell, never on order
asserts.

Implementer guidance: implement cap-stop-first over end-checks
(check remaining-cap before firing C17..C21 refusal); keep E1-model
order otherwise. Do NOT widen the deviation: over-accept (prefix
where Apple refuses at FULL cap) is forbidden — only the
cap<ds-refusal direction is tolerated, and only until the cell
pins it.

## 3. R-Q13-CELL: end-check order battery — Q13 interim STANDS + dual-fault design (guidance)

Context: Q13 (AMENDLOG) holds numeric/E1-model end-check order
interim (PROBABLE), relative order OPEN per R-116, gated on
dst-prefix vectors + dual-fault cells vs Apple. No party disputes
the interim; this ruling pins the battery design so R-116 is
executable.

Ruling: Q13 interim STANDS unchanged. The following dual-fault
battery design is normative GUIDANCE (non-behavioral; no new MUST):

Cell shape: a COMP block engineered to trip TWO end-checks at once,
e.g. C18 lit-leftover x C21 tokens-remain; C17 under-write x C21;
C19/C20 leftover x C21. Each cell runs at full cap (ret + dst
prefix) AND on a cap ladder (which fault fires first as cap grows).
Observables: ret is 0 for every end-check fault (App C garbage
rule), so order is NOT observable via ret — use dst-prefix bytes
(partial writes before abort differ by check point) + cap-ladder
transitions, both byte-compared vs Apple.
Confound controls (REQUIRED): CR-077 records C21-vs-overflow as
black-box-inseparable (every token writes >=2B); therefore build
dual-fault cells on exact-fill shapes, not overflow shapes: use
CR-1099 E2 T3/T7 (fill + whole-token-remain -> C21) and T8 (fill
mid-lit-run -> C18) as the base pair, then add the second fault.
Single-fault controls (each fault alone) MUST be run alongside
every dual-fault cell.
Close criterion for R-116: the battery predicts Apple's
(dst-prefix, cap-ladder) behavior on all pairs; only then may the
spec replace numeric order with measured order.

CR backing: CR-077 (C18/C19/C20 6/6 leftover->reject; C21
tokens-remain->reject; mechanism OPEN); CR-1099 E2 T1-T9
(MEASURED: MATCH-overhang clamp 1..3 ACCEPT / LIT-overhang C18 /
whole-token C21; Apple non-final overhang-2 terminators);
CR-1102 U2 (relative order -> open battery); CR-1256 (C17 reject
PC + epilogue entries 3552/3556/3560->3616; C18..C21 unmapped).

Implementer guidance: keep numeric/E1 end-check order; assert
nothing about relative order in conformance; run the dual-fault
battery before any order-sensitive claim. S4.4 wrap carve-out
(C-NEW1) takes precedence if a dual-fault cell involves wrapped
lengths — exclude wrap-adjacent shapes from R-116 cells until
C-NEW1 is ruled.

## 4. Gaplog SPEC-QUERY sweep: NONE in allowed reads

- tmp/impldec/GAPLOG-u6q.md: read full (32 lines, FLUSH1 only). No
  SPEC-QUERY filing. Note: partial — "Next: read dec.c replay tail
  + GAPLOG-u6p + AUDIT DELTAs, then hypothesize." Later flushes may
  file queries; re-read owed before final report.
- tmp/implenc/GAPLOG-u21.md: ABSENT (ls confirms u20 latest).
  No enc-side filing visible.
- Out-of-docket existence note (no content read): GAPLOG-u6r.md +
  GAPLOG-u20.md exist and are newer than the docketed files. If the
  coordinator wants their SPEC-QUERYs covered, extend the docket;
  this ruling covers only u6q + u21-per-brief.

## 5. New conflicts and flags

- C-NEW1 S4.4 wrap carve-out (OPEN, spec-side owned, NO normative
  ruling here): S4.4 term-clamp "intra-token MATCH overhang MUST
  truncate to ds (any amount)" vs R6 oracle behavior (u32-wrapped
  lengths refuse on Apple; clamp controls M5/M6 both-accept, M7
  both-refuse — "any amount" holds absent overflow). S6.3 blesses
  wrap only for distance, but lengths wrap in u32 just the same.
  Known ONLY second-hand (REFRESH6-NOTES/COMP-R6 summary; the
  COMP-R6 report + vectors are outside my wall), so no CR-backed
  ruling is admissible from this docket. Interim RECOMMENDATION
  (non-normative): FAIL on (wrapped || mc+2-overflow) in BOTH lit
  and match paths (fail-closed; matches the P1 match-FAIL
  correction direction + pre-fix port agreed with oracle). Docket
  needed: spec-query with COMP-R6 7-probe vectors + clamp controls
  as CR battery; rule PROVEN/PROBABLE there. R-116 cells MUST
  exclude wrap-adjacent shapes until then (§3).
- C-NEW2 M12-62879/80 method tension (WATCH, no action): PERFMUST-R3
  in-process byte-exact decode says Apple REJECTS the port 27B
  single-block at n=62879+62880 vs M12 "62880 accept both sides"
  via CLI. Method tension (CLI rc vs byte-exactness), window
  <=80 inputs, M12 closure holds across 62881..65535 either way.
  Needs enc/fuzz-lane re-probe; no spec text implicated unless the
  re-probe contradicts S4.2/S5.4. No ruling.
- Consistency checked, NO conflict: (i) caller-cap rule (D-G1) vs
  S6.5 entry gate: env-when-set with cap>=0x80000000 still rejects
  per the S6.5 entry gate — the gate governs, no clash. (ii)
  cap-stop-first (D-G2) vs R-116: cap-stop preempts ALL end-checks
  uniformly, so it commutes with relative end-check order (still
  OPEN). (iii) R-R15-EDGE vs C11: the same cap-stop principle
  decides both; no double rule.

## 6. Replacement drafts (coordinator applies to SPECFINAL-v2.md)

D-G1 — S4.5, append caller-cap rule: "Callers that size the decode
destination MUST pass the S1.8 walk-exact size when no explicit cap
is configured, and MUST pass an explicitly configured cap through
unchanged (env-when-set). A caller MUST NOT substitute a small
default cap when none is configured (the TRUNC-1024 root: a 0->1024
fallback truncated oracle-full outputs; removal verified by R5
2,698->0). [ADDED G-EDGE R-C11-CLOSE PROBABLE; CR-1098, CR-1146,
CR-1209; decode-side only per CR-1209 A2-27]".

D-G2 — S4.8 loop order, append precedence: "Cap-stop preempts
end-check refusal: when cap < ds the decoder MUST return cap with
the correct prefix and skip C17..C21 refusal (checks skipped under
truncation). [ADDED G-EDGE R-R15-EDGE PROBABLE interim; CR-077
carve-out, CR-1146, CR-1098; mechanism OPEN R-015/R-016]".

D-G3 — S4.3 OPEN R-015/R-016 note, append: "The ds-only cap512
port-stricter refusal is recorded as IMPL-DEVIATION,
fail-closed-tolerated interim (normative: cap-prefix per D-G2).
Gate on the §G-2 discriminating cell (cap ladder + full-cap
control, byte-compare vs Apple), never on order asserts."

D-G4 — S4.3 OPEN R-116 note, append: "Dual-fault battery design
per §G-3 (fault pairs x full-cap + cap-ladder, dst-prefix
observables, exact-fill confound controls, single-fault controls).
Exclude wrap-adjacent shapes until C-NEW1 (S4.4 wrap carve-out) is
ruled."

Wall: SPECFINAL-v2 + AMENDLOG + APPENDIX-E/F + OPEN-FIXES +
REFRESH4/REFRESH6-NOTES + GAPLOG-u6q + AUDIT + FINDINGS CR-refs
only (CR-076/077/078/1098/1099/1102/1146/1209/1212/1255/1256/1261
windows read). In-lane grep on FINDINGS.md + ls of allowed dirs
only for navigation. No lane/port/evidence contact. No commits.
