# LANE-J4 (e05 residue: backext + R0/T3/s12 filings) — OPEN (0 byte-fixed)

- slice: rescore-i 385 ENC_DIFF, zero non-ENC (recomputed from
  tmp/byteexact/rescore-i/findings.jsonl: e01 79 / e05 152 / e09 154 /
  e00 0). vectors 385/385 present.
- verdict: FIXED 0 bytes. backext L5 parse progress on 2 cells
  (s11-n4097 idx105->474, s07-n4095 0->166 takes; both downstream MATH).
  R0/T3/s12 filed with exhibits (R0 pending J3 MATH; T3 needs queue).
- branch lanes/j4-e05res. 1 file (port/src/lzmesh_enc.c, +20/-2, L5-only).
- e05 evolved 17 (all still ENC_DIFF). e01/e09 233/233 byte-identical.
  smoke 1232/1232 PASS. units PASS. zero warnings. zero non-ENC.

## APPLIED-HINTS

- HINT-BYTEEXACT-R1 sec4 (backward extension): APPLIED at L5.
  hash-only, dist+8<=pos, litrun>=1, P-1 matches, back capped by
  litrun, hit skips lazy. short takes only (long immediate anyway).
  port NEVER backexted (lzmesh_u3_backext defined, zero callers).
  natural exhibits: s11-n4097 (o@1088L4d924 vs p@1089L3d924, lit2,
  byte ff==ff) progresses idx105->474; s07-n4095 (D0 keep) 0->166.
- HINT-BYTEEXACT-R1 sec4 (rep0-P+1 challenger / costs): NOT applied.
  R0 narrow (d1 leg r0len>=5) REVERTED: regresses s11-n1025 IDENT
  (o@975L4d1R vs p@974L5d11N; oracle skips r0len4-d1 at cdist11,
  stays at cdist6). hint MATH predicts both (8<8 false stay d6;
  8<9 true skip d11). force masks MATH gap. J3 owns MATH. filed.
- HINT-BYTEEXACT-R1 sec1 (last-writer/flush): T3 single-carry
  REVERTED (s11-n57 COMP49->RAW63 decline; queue/partial unbedded).
- CONFLICTS (black-box wins): (1) I4 "T3 9 (s09...)" 9th = s09-n4095
  (s09-n511 fixed in rescore-i; s09-n4095 TIE abutting-REP shape).
  (2) I4 "backext-1 s10-n63" MISFILED: lit0 at @21 (oL3d17 vs
  pL4d1), backext inapplicable; T3/slot shape. True backext: 1 cell
  (s11-n4097). (3) I4 "s12-shape no takes before" STALE: merged-I
  takes show REP-d1 runs before all 5; first sites R0-shaped
  (o L5d6 @X lit1 vs p L4d1 @X+1). s12 5 = R0 3 + 5 = 8 one shape.

## Per-cell table (19; J4 binary = backext-only; R0 reverted)

| cell | bucket | base first-div | J4 takes | bytes | disposition |
|---|---|---|---|---|---|
| s11-n57-alphabet | T3 | LAZY o@18L3d17 p@18L4d8 | same | DIFF 51/49 | FILED queue (carry backfires RAW63) |
| s05-n16384-textlike | T3 | TIE o@165L6d84 p@165L6d90 | same | DIFF 3036/3039 | FILED queue |
| s01-n127-alphabet | T3 | SHIFT o@29L7d3 p@28L8d3 | same | DIFF 76/76 | FILED queue |
| s04-n9999-alphabet | T3 | SHIFT o@31L8d5 p@30L7d29 | same (evo downstream 1801->1800) | DIFF | FILED queue |
| s06-n128-alphabet | T3 | TIE o@22L5d18 p@22L5d7 | same | DIFF 79/78 | FILED queue |
| s10-n1000-alphabet | T3 | LAZY o@62L3d19 p@62L6d9 | same | DIFF 262/260 | FILED gapped-REP chain @3/@6/@9 |
| s14-n4096-textlike | T3 | TIE o@366L5d145 p@366L5d5 | same | DIFF 896/892 | FILED queue |
| s11-n513-alphabet | T3 | LAZY o@72L2d6R p@72L11d5N | same | DIFF 175/174 | FILED queue |
| s09-n4095-textlike | T3 | TIE o@1065L8d42 p@1065L8d15 | same | DIFF 892/890 | FILED (9th; abutting REP @1051) |
| s05-n1025-sparse | R0 | SHIFT o@197L5d6 p@198L4d1 | same (R0 revert) | DIFF 92/93 | FILED pending J3 MATH (narrow filed r0narrow-filed.diff) |
| s07-n9999-sparse | R0 | SHIFT o@536L5d6 p@537L4d1 | same | DIFF 570/560 | FILED pending J3 MATH |
| s09-n4096-sparse | R0 | SHIFT o@1104L5d6 p@1105L4d1 | same | DIFF 246/258 | FILED pending J3 MATH |
| s10-n63-alphabet | backext-1? | LAZY o@21L3d17 p@21L4d1 | same | DIFF 64/61 | MISFILE->T3/slot (lit0). FILED |
| s11-n4097-alphabet | backext-1 | SHIFT o@1088L4d924 p@1089L3d924 idx105 | SHIFT o@3033 p@3032 idx474 | DIFF 2408/2422 | PROGRESS (backext site fixed; downstream MATH gap1 -> J3) |
| s01-n100000-sparse | s12=R0 | SHIFT o@235L5d6 p@236L4d1 | same | DIFF 5014/5392 | FILED pending J3 MATH |
| s04-n4095-sparse | s12=R0 | SHIFT o@1693L5d6 p@1694L4d1 | same | DIFF 248/262 | FILED pending J3 MATH |
| s12-n16384-sparse | s12=R0 | SHIFT o@242L5d6 p@243L4d1 | same | DIFF 892/897 | FILED pending J3 MATH |
| s13-n9999-sparse | s12=R0 | SHIFT o@1045L5d6 p@1046L4d1 | same | DIFF 566/581 | FILED pending J3 MATH |
| s14-n4097-sparse | s12=R0 | SHIFT o@350L5d6 p@351L4d1 | same | DIFF 267/272 | FILED pending J3 MATH |

R0-shape note (8 cells, base takes): oracle NEW L5d6 lit1 @X,
port REP L4d1 @X+1. duel: sc=8, sn=2, stay. force fled. narrow
(r0len>=5 d1, L5) fixed all 8 first sites (s05 parse-IDENT; 7 J3
downstream gap1/2 oracle-REP) but regressed s11-n1025 IDENT
(MATH d11-skip masked by force). REVERTED. filed with G5 audit
(37 duel lines all r0len>=5/r0d1/lit1; 3 need d1 leg r0len6<clen7).

## Filings

- J3 (MATH/+2): s11-n4097 downstream @3033 gap1 (oR/pN);
  s07-n4095 downstream @1585 gap1; 7 R0 downstream gap1/2 oracle-REP
  (exposed iff R0 narrow + J3 MATH land; order: J3 MATH first, then
  R0 narrow, then re-mine); s11-n1025 d11-skip pins MATH (8<9).
  MUST-NOT touched: none (u3_score/duel/+2 untouched).
- T3 lane (queue): 9 cells above + s10-n63. single-carry backfire
  exhibit (s11-n57 COMP49->RAW63). queue hypothesis stands;
  multi-pending + flush-trigger beds required. beds: tmp/j4/j4takes.py.
- Emission (IDENT/Huffman): s05-n1025 IF R0 fixed: parse IDENT 26
  takes, 3B differ (lane1/2/6 tail bytes; tables+symbols identical;
  packer/padding). exhibit in tmp/j4/ (s05 note). I6-followup.
- H2 (keep): s07-n4095 D0 STALE (base declined 2107B/0 takes; J4
  kept 2404B/166 takes, still fails). re-mine. other D0-10/TAG-4
  untouched (bytes identical). keep-gate code untouched.
- H3/H4/H5/H6/I6: untouched. MULTI 39 all still fail (7 evolved
  downstream-neutral). IDENT 5 all still IDENT.
- J5 (span): s07-n9999 R0-downstream LAZY o@3923L16d195 p@3923L3d1
  (port shorter; missing-writer shape, not MATH gap) if R0 lands.

## Verification

- rescore-i re-encode (385 vectors, J4 binary): FIXED 0, STILL 385,
  buckets {ENC_DIFF: 385}, zero non-ENC. e05 evolved 17 (2 progress,
  15 downstream-neutral, first-div idx same-or-later, no earlier).
  e01 79/79 + e09 154/154 p_sha identical (L5-gate).
- no-regress: 5/5 base-IDENT still IDENT; evolved first-div never
  earlier (list: tmp/j4/rescore-still.txt; idx check this doc).
- smoke: 1232/1232 PASS, 141.6s, e05, seeds 0..76 (+77created?
  summary seeds [0,76,77]) (wt-j4/port/results/smoke/summary.json).
- units: PASS exit 0 (roundtrip 131/0 incl Le09).
- build: cc -O2 -std=c11 -Wall -Wextra zero warnings.
- L5-gate: backext `level == 5` + short takes; R0/T3 reverted clean
  (diff 1 file +20/-2 backext only).

## Repro

```
R=/Users/mrowlinson/Projects/lzmesh-cleanroom
V=$R/tmp/byteexact/rescore-i/vectors/s11-n4097-alphabet-0xe05.bin
$R/tmp/portrepo/oracle_probe enc e05 < $V > o.bin
$R/tmp/wt-j4/port/port_cli enc e05 < $V > p.bin
cmp o.bin p.bin  # DIFF (idx105->474 progress; was idx105)
python3 $R/tmp/j4/j4div.py s11-n4097-alphabet  # SHIFT idx474
python3 $R/tmp/j4/j4rescore.py  # FIXED=0 STILL=385
```

## Sha

- (filled at commit) branch lanes/j4-e05res. base 6ba9939c.
  evidence: tmp/j4/{j4div,j4takes,j4rescore}.py + rescore-*.txt +
  r0narrow-filed.diff. worktree: tmp/wt-j4.
