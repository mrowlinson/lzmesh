# SPEC-AUDIT-R1 — independent verification of the DEF-2 apply (v3→v4)

Date: 2026-09-18. Lane: spec-audit-R1. Reads: SPECFINAL-v3.md full +
SPECFINAL-v4.md full + VERDICT-R37.md full + DEF2-CERT-R1.md full +
MAILBOX.md tail (L5080-5121, R113/R114/R115 rows). FORBID honored: no
base search, no main LZMESH, no evidence, no .c. No commits.

Method: full-text visual comparison of both spec versions as read
(no shell diff; lane restricts reads to read_file on allow-listed
paths). Section-by-section equivalence checked S1-S7, App A-D,
CONST-TABLE, App E, §G.

## 1. Diff scope v3→v4

Deltas found, exactly four loci:

1. Header (v4 L1/L3-6): title v3→v4; version line = v3 +
   DEF-2-FLIP per VERDICT-R37 (S5.6 U3/GATE RESOLVED; R-058
   CLOSED); date 2026-09-18; changelog "S5.6 + R-058 only;
   every other clause verbatim v3."
2. S5.6 body (v4 L590-631): RULE-PADHI(L00-path) + OPEN
   U3/GATE block replaced by flipped row: SELECT-(a)-tc<=2 +
   REJECT-(b) + locus-rule + band-PROBABLE-tension-flagged +
   (10,k)-UNTESTED-fail-closed + CLOSED-was-U3/GATE marker +
   hunter-chain evidence line. RULE-PAD1 verbatim kept;
   decoder-ignores-pads + encoder-must-emit kept.
3. Appendix E header + closed-note (v4 L1058-1064): 106-open/
   3-closed → 105-open/4-closed + R-058 CLOSED-DEF-2 note.
4. R-058 row (v4 L1115-1116): CLOSED marker per VERDICT-R37.

Every other clause read identical v3↔v4, including S1.2/S5.3/
S5.7/S5.8 evidence lines, S1.8 C1-C7 sizer text, App A P-E4,
CONST-TABLE rows 1-30, App E all other rows (R-037 item row
untouched — distinct from VERDICT-R37 round number, correct),
and §G-1..§G-4. Scope = DEF-2 locus + header/changelog ONLY.
No out-of-scope delta. (Line-number shift after S5.6 expected.)

## 2. v4 row vs R37 §3 flip decision

R37 §3: SELECT row-(a) [few-token emit gate tc<=2, B-TAB
(7,6)->32 (7,7)->96 (9,4/5/6)->8 (9,7)->72, locus-free] +
REJECT row-(b) [distc==0-alone universal] + LOCUS-RULE [pure
function of (lastL,k)+gate] + BAND-PROBABLE [3..7+nff,
tension-flagged] + (10,k)-UNTESTED-FAIL-CLOSED.

v4 S5.6 matches cell-for-cell in substance:
- Row (a): tc<=2 + distc==0 + lit-HUF single-HUF guard;
  in-B-TAB → P==B-TAB exact, outside → P==0; B-TAB values
  exact incl (9,4/5/6)->8 + (9,7)->72; final byte =
  data|(P<<m); k 0..7; other pad bits zero. Lit-HUF-only
  scoping matches R37 multi-HUF/dist-exclusion disposition.
- Row (b): distc==0-alone MUST NOT imply B-TAB; tc>=8
  decline/smear + residue incl B-mimics; tc=3..7 band
  pointer. Matches.
- Locus rule: pure function of (lastL,k)+gate; lane index
  no role. Matches.
- Band PROBABLE: 3<=tc<=7, nff<=1 clean / nff>=2 smear
  (aux=block[9:bo]); TENSION-FLAGGED Q25-24+ vs Q26-3;
  SELECT stays tc<=2 pending tc-split recheck; no
  listed-emission clean above tc4. Matches R37 §2 (Q25
  13/13 sub-rule, Q26 NEW-E5c, tension STANDS) + R37
  pin-15 (recheck owed for band-broadening only).
- (10,k): 0 lanes over 2050 cells Q25+Q26+Q27; no claim;
  listed (10,4/5)->8 (10,6/7)->40 SPEC-UNTOUCHED;
  decoder fail-closed. Matches R37 §3 carve-out.

## 3. Cert provenance vs R37 + Q-chain + bar-quote

- Bar-quote: cert §2 S5.6 L589-604 + R-058 L1087 quotes
  match actual v3 lines read here, and match R37 §1
  verbatim. Bar paraphrase (i)-(iv) matches R37 §1. ✓
- Q23: 8/8, 11/12, 1B/4zero/7small, 67 shapes, f37 owed —
  matches R37 §2. ✓
- Q24: 30/30 + 178/178, 26 cells, 6/6 (comb 17/18),
  first-(9,4)->8, tc==1 SUPERSEDED (numbers stand) —
  matches R37 §2. ✓
- Q25: 681/681 tc<=2, 692 flat + 3 pairs, lastL9 complete,
  f37-explained-tc2, 13/13 sub-rule — matches R37 §2. ✓
- Q26: 750/750 (524+5476), E1/E2/E3, 786/786, tension,
  (10,k) 0/1537 — matches R37 §2. ✓
- Q27: 483/483, 3864 trials 0 violations, E-ODD/E-BND/
  E-SAT, tension STANDS, 0/2050, tok-RAW-f235 — matches. ✓
- Pooled 1948 cells / 1724 listed / 13804+ unlisted / 0
  miss — matches R37 §2 pooled computation. ✓
- Cert honestly flags Q25-S6 patch text second-hand via
  R37 (Q25 log outside apply allow) with Q26-S4 DIRECT
  as wording basis; converges with R37 §3 scope. No
  pre-claim beyond R37 grades. ✓
- Owed list (band recheck, (10,k) hunt, Q20/Q19/HUFTABLE
  riders excluded) matches R37 pin-15 + mailbox gaps. ✓

## 4. Mailbox tail

R113/R114/R115 rows = triage audits, zero DEF-2 legs. Cert's
"ends L5118" read predates R115 landing here (file now ends
≥L5121); R115 carries no DEF-2-new info. No contradiction.

## Verdict

PASS. Fault list: none (F0).

Observations (not faults):
- O1: scope check is visual full-read comparison, not a
  shell byte-diff (lane tool restriction). Cert's own
  diff-claim (§5) concurs; a future lane with shell may
  re-run `diff` to harden.
- O2: Q23-Q25/Q27 bodies second-hand via R37 record (same
  basis as cert; outside audit allow). Grades ride R37.
- O3: P-E4 "RULE-PADHI exact" naming carried unchanged;
  cert judges it still names correctly. R37 rules no
  P-E4 text; no delta, no fault.

Gaps: O1 byte-diff hardening; O2 direct Q-log reverify
(wider allow); band-tc-split recheck + (10,k) hunt stay
owed per R37 pin-15 (block band-broadening only, never
the flip).
