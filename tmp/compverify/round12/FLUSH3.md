# FLUSH3 — E2b corpus: REVERT proven + ORACLE-32B corroborated

New `e2b_r12.py` (PRE=R11-frozen vs POST=R12-frozen vs live oracle) →
`e2b_r12.jsonl` (27 rows), `E2B-R12.txt`. ALL probes vs frozen binary.

(3a) REVERT cells=21 (7 R11 witnesses × e01/e05/e09): flips=0,
prebytes=21/21, pinok=21/21 (F1 RAW35, F2 RAW38, F3 RAW30, F4 RAW39,
F6 COMP27 kept, F5 n39 RAW45, 6x6 RAW42), self=21/21, o_dec_p=21/21,
p_dec_o=21/21, o_self=21/21, ident=18, identmatch=21/21 (F5 ×3 =
oracle-COMP32 move, carried), nondet=0. M28-T6 revert-check 21/21
independently reproduced (this lane adds prebytes + o_self legs).

(3b) OPIN O32-n39-e05: otag=COMP/32, pinok=True, all 11 checks
(tag/ds39/bo21/fo21/lit/tok07C0/len1604/footer/END/len32/full-hex).
Lit remap note: merge probe used run bytes 0x23/AA/BB, this lane uses
R11-convention A/B/C — lit CONTENT remapped (41 42³ 43⁴), STRUCTURE
(R=8, ZERO overhang) exact. Full hex byte-match on remapped input →
oracle 32B layout GENERALIZES across run bytes (not one-cell). Legs:
self + o_dec_p + p_dec_o + o_self ALL PASS. u25's quoted R5 "35B
oracle pin" REFUTED on live oracle (oracle emits 32B, corroborating
M27-T5b COMP32 + M28-T5). (Merged 35B bytes untestable — reverted
with zero files kept; the SELF-refused/ORACLE-refused legs rest on
the merge-T5 record, corroborated here via oracle pin + revert.)

(3c) SWEEP (r0,3,4) e05 n=19/27/39/107/307: post RAW all 5 (veto live),
oracle RAW25/RAW33/COMP32/COMP32/COMP36 — oracle sizes match M28-T5
record EXACT (n=107→32B, n=307→36B); flips=0, legs 5/5 all four,
nondet 0. n=19/27 both-RAW ident (TIER/veto agree); n≥39 E2b→E1
carried moves (port fail-safe RAW, oracle tighter COMP).

E2b verdict so far: NO flip this round (M28 refusal correct on the
evidence: live oracle contradicts the 35B pin at every structural
field except tok). E2b-459 stays open, E2c veto intact, tree == M27.

Next flush: full 179 COMP corpus + all cross-check reruns + drift audit.
