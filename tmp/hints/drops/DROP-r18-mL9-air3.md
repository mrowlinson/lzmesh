# DROP-r18-mL9-air3 (layout gate H9-vs-H9pad n=35: 0/24/0 PASS, prize CODE)

lane: r18-mL9 | H9 3fec8aa3 vs H9+pad 69e83b11 | Air gate, load 1.48 flat, pin t0l0.
job: r18ablay.sh exit 0. verdicts: 0 SEPARATED / 24 OVERLAP.

## flagship
- mL9e -1.0 OV (113.74 (109.02-114.68) -> 112.61 (104.69-114.43), bands overlap).
- all other cells OV (|u| <= 0.5 enc). no slower, no faster.
- H9 prize reproduced: layout bbase mL9e 113.74 vs abh9 bnew 113.84 (+0.1%, in-band).
- pure-lottery disfavored (single-ticket caveat stands). gate PASSED (standing pre-ship).

## evidence
tmp/r18mL9/air/ablay/ 26f + NVME air-ablay/ full.
