# U34-REEXAM-R1 — "u34"/34-claim re-exam vs coordinator finding

## Sources read
- SPECFINAL-v8.md: head (L1-40) + S3.7/S3.8 zone (L240-379; zone sits L250-330, offsets adjusted per brief).
- U34-Q28-LOG.md: full file (186 lines).
- MAILBOX.md tail: L5253-5277 (file ends L5277).
- DISCLOSURE: tail located by sequential walk (file length unknown, search forbidden); mid-mailbox passed in transit, nothing mid-file cited below.
- Coordinator finding (in-brief, taken as given): binary decompile of Apple's decoder shows NO 34-valued construct in decode path (no 34/0x22 scalar, table, context, loop bound); Huffman = 11-symbol meta + 256-symbol main ONLY; maxlen 10; cap 1024.

## Inventory: every "u34"/"34" in scope (v8 S3.7/S3.8 + Q28 + mailbox tail)

### C1 — v8 S3.7 L288 (the ONLY literal "34" in the Huffman zones)
Quote: `Distinguished cell w23=min(34-clz(nSym),maxlen) (LOW-class boundary; ...)`
Lane label or behavioral claim? BEHAVIORAL CLAIM (literal constant 34 in a weight formula).
Disposition: RETRACT (no basis).
- No oracle line in Q28 observes value 34 anywhere; Q28 end-to-end decoder verdict is 0/14 CONSTRUCT (Q28 §7).
- Coordinator decompile confirms: no 34 scalar/table/context/bound in decode path.
- Note (not a rescue): under the only self-consistent reading (32-bit clz), the formula is behaviorally 34-free — range 3..11, capped ≤ maxlen 10; the "34" is notation (3+31), never a value. Formula as a whole still owes Q28 §8 .need gates (weight-ledger, boundary-consistency, head-fit), which test weights ≤10, not 34.

### C2 — "u34" as a behavioral (34-valued Huffman) claim
Quote: NONE EXISTS. Occurrences of "u34": v8 S3.7/S3.8 = 0; Q28 log (all 186 lines, incl. design §1) = 0; mailbox tail = 0. Brief's premise ("where 'u34' language lives") not borne out in any allowed doc.
Lane label or behavioral claim? LANE LABEL ONLY (work lane tmp/u34/, log U34-Q28-LOG.md, brief "U34 LANE").
Disposition: REINTERPRET — "u34" tags the Huffman-lift probe lane, carries zero 34-valued behavioral content. Nothing to retract/defend. Recommend: keep as lane tag; never cite as a value.

### C3 — Q28 L79 histogram count
Quote: `tc-hist: fails {02:1, 05:2, 06:2, 07:2, 08:2, 09:3, 10:34, 11:8, 12:1}, hits {}`
Lane label or behavioral claim? NEITHER — "10:34" = 34 observations at tc-hit=10, a count, not a Huffman value.
Disposition: NO-ACTION.

### Out-of-scope preempts (one line each; labels/indices, no Huffman behavior)
- S3.10 L353 `N34 '74' (len20)` — test-vector SERIES NAME (N1..N35 enumeration), not a value. (Label.)
- v8 header L25 `34/35 vectors` — T3-V vector names. (Label.)
- S3.5 L246 `33 = packed7+sym26` — is 33, not 34; out of zone. (Noted only.)

## Verdict on "u34 Huffman lifts": CLOSED as a 34-question, with mapping + narrowed lift-test
- CLOSED: no 34-valued behavior exists on either side to lift. "u34" is a lane tag (C2); the one literal 34 (C1) is retracted and behaviorally 34-free anyway; coordinator side has no 34 either. There is no 34-mapping because there is no 34.
- Mapping of SURVIVING (non-34) content:
  - maxlen 10: v8 OBS-S3-7B pins (L292-307) + Q28 weight-shape legs (L94-99) ↔ coordinator maxlen 10 → CONVERGENT, lifts.
  - meta/main two-context shape + meta/lastL routing: Q28 §3-5 (L83-133) ↔ coordinator 11-meta/256-main shape → shape-convergent, lifts as constraint.
  - w23 formula + zone-order details: ungrounded (Q28 0/14) → DO NOT LIFT; owe .need gates.
- NARROWED LIFT-TEST (for probe lane, not this report): oracle boundary probes discriminating (a) meta cardinality — v8 "9 metas"/"573-entry meta ctx" (L253/L283) vs coordinator 11-symbol meta; (b) main cap — v8 "512-entry cap" (L285) vs coordinator 1024; (c) existing .need gates (Q28 §8 L168-172). Flag: v8-internal tension "573-entry meta ctx" (L253) vs range 64..575 (=512 entries, L283).
