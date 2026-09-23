# SPECAMEND-R1 — S3.10 two slips (pack9 PROVEN, v3-candidates)

Owner: spec-amender. Wall: sibling ONLY. Reads: GAPLOG-pack9 +
SPECFINAL-v2 §3.10 L325-344 + Q15-ANSWERS. v2 FROZEN — zero edits;
line-cites anchor here. No commits.

## Slip 1 — lit_run=lit-1 → lit

(1) Current text (SPECFINAL-v2 L329-330):
> "lit_run = lit-1 (first-byte pre-emit; total=(first?1:0)+sum
> lit_run+sum ml==ds)."

(2) v3-candidate:
> "lit_run = lit (decoded lit VALUE; first-byte pre-emit counted
> once in total: total=(first?1:0)+sum lit_run+sum ml==ds)."

(3) Proof:
- e5 (Q15-ANSWERS L22-28, 80B golden sha7294…): lit vals t0=6
  (3+0x03), t1=37 (3+0x22) (GAPLOG-pack9 L21-22). Fixed:
  1+6+37=44=litc44 OK; 1+6+37+70+396=510=ds OK. Current:
  1+5+36=42≠44; total 508≠510 FAIL.
- h1 (Q15-ANSWERS L39-43, 402B golden sha71f3…): single tok c0,
  ff→u32 506, lit=3+506=509 (counts-forced: litc=510/tc=1/dc=0
  → lit=509; escape 3 per L328). Fixed: 1+509=510=n OK.
  Current: 509≠510 FAIL.
- u18/u19 analogs agree (GAPLOG-pack9 L33-34): u18 lit=p-1 gives
  1+(p-1)=p lits; u19 lit0→0/lit1→1.
- Why current fails: L330 total already counts pre-emit via
  (first?1:0); lit_run=lit-1 subtracts it twice. Parenthetical
  rationale conflates run with total.

(4) Blast radius:
- packer u33/u35 (lzmesh_enc.c): CLEAN — built on corrected RULE
  FOUND in-wall before arms (GAPLOG-pack9 L32-38); e5/h1 IDENT.
- packer u18/u19: CLEAN — agree with fixed rule (GAPLOG L33-34).
- other packer arms: UNWALLED — parent audit owed for S3.10
  lit_run cites.
- decoder/testlane: WALLED (GAPLOG L106-108) — parent check owed.
- queryprobe Q15: UNAFFECTED — bytes only, zero S3.10 consumption.
- verdict pack9 13/13: UNAFFECTED — byte-identity; coverage math
  already fixed-rule.

(5) v3-compile note: L329 replace "lit_run = lit-1 (first-byte
pre-emit;" with "lit_run = lit (decoded lit value; pre-emit
counted in total;". L330 total formula UNCHANGED (correct once
lit_run:=lit). L331 "(lit_run 257->1B / 258->5B)" UNCHANGED — now
reads as lit values, consistent.

## Slip 2 — "Value 255" → rest-255 (escape+u32)

(1) Current text (SPECFINAL-v2 L326-328):
> "extra=*cur++, extra==255 -> u32le (cursor+=4), return
> escape+extra. … Value 255 -> 5B (`ff ff 00 00 00`)."

(2) v3-candidate:
> "extra=*cur++; extra==255 -> u32le REPLACES extra (cursor+=4),
> return escape+u32. Rest 255 (value=escape+255) -> 5B
> (`ff ff 00 00 00` = ff + u32le 255)."

(3) Proof:
- e5 t1 (bytes `ff 6b010000`, GAPLOG L22-24): u32=0x16b=363;
  mc=31+363=394, ml=396; total 510 OK. Wrong (escape+255+u32):
  mc=649, total 765 FAIL.
- h1 (bytes `ff fa010000`, Q15-ANSWERS L43): u32=506; lit=509;
  total 510 OK. Wrong: lit=764, total 765 FAIL.
- S3.13 cross-check (S3.10 L333 + GAPLOG L24-25): `07`+`ff
  f6ffff00` → u32=0x00fffff6=16777206; mc=7+16777206=16777213 =
  S3.13 golden OK. Wrong: 16777468 FAIL.
- Absolute-value falsification: lit value 255 = 3+252 → 1B (`fc`),
  never 5B. Bytes `ff ff000000` decode (fixed) to lit 258 /
  rep-len 262 / new-len 286 — never 255. L328 false under every
  escape.
- Internal inconsistency: L331 "(lit 257->1B / 258->5B)" already
  encodes rest-semantics (258=3+255→5B), contradicting absolute
  reading of L328.
- Why current fails: "return escape+extra" with extra=255
  double-counts (255+u32); u32 holds REST (value-escape),
  replacing ff marker.

(4) Blast radius:
- u33/u35: CLEAN — correct u32-rest parse, len-RAW/dist-RAW emit
  (GAPLOG L44-45, L71-75); IDENT.
- decoder/testlane/other packs: WALLED — parent audit owed (bug
  shape = any `+255+u32` or absolute-255-5B cite).
- Q15: UNAFFECTED (bytes only). Verdict: UNAFFECTED (identity +
  fixed math).

(5) v3-compile note: L327 append "u32 replaces extra", tail →
"return escape+u32 (ff case)". L328 "Value 255" → "Rest 255
(value=escape+255)". L331-332 UNCHANGED (rest-consistent; L332
"implement escape+extra" reads with extra:=u32 on ff — optionally
spell out). S3.13 cross-cite (L333) STANDS — S3.13 golden confirms
fix; S3.13 text unwalled, parent re-confirms at compile. No
S3.9/S3.11/S3.12 touch (escapes/grammar unchanged).

## Gaps (parent-side)

1. Decoder/testlane S3.10 cites — walled, unassessed.
2. Non-u33/u35 packer arms — unwalled (u18/u19 clean per GAPLOG;
   rest unaudited).
3. S3.13 full text — unwalled; only GAPLOG restatement + L333 cite.
4. Evidence CRs (L342-343) — out of wall; proof basis = Q15 filed
   goldens (rt-ok, rerun-ident), not CR re-reads.

## VERDICT

2 slips recorded with v3-candidates + golden proofs; pack9 arms
clean; v2 untouched.
