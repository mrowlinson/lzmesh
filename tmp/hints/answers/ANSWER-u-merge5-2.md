# ANSWER-u-merge5-2 (s07-n4095 + s11-n4097 e01: trio pads owns both, bulk no-op, no interaction)

VERDICT: PADS owns both. Trio binary heals 2/2 (TRIO==ORACLE). Bulk binary heals 0/2 (same divs as tip). Merged-heal currently NONE (both branches uncommitted; tip still ENC_DIFF). No interaction to adjudicate.

## 1. numbers (own, first-hand; tip build @ 40b0eb8f)

- s07-n4095 e01: o2131/08ff0bc410b4713c p2131/e830bd03e907498e. takes 9/9 IDENT (ndivtakes 0). 3 divs @568/825/1082, all xor80, stride 257. hdr ds4095 bo47 fo2120 (divs inside HUF region).
- s11-n4097 e01: o2113/c9d1d947ce8e305a p2113/1d9438fd4aa43a77. takes 5/5 IDENT. 2 divs @1578/1835, xor80/xor40, stride 257. hdr ds4097 bo28 fo2102.
- Trio binary (wt-u-e05trio, src+bin Sep 26 02:04, uncommitted): s07 TRIO==ORACLE, s11 TRIO==ORACLE (2/2).
- Bulk binary (wt-u-e01bulk, src 00:34 + bin 00:35, uncommitted): s07 BULK-DIV (same 3 divs 568/825/1082 as tip), s11 BULK-DIV (0/2).

## 2. signature (pads-heal vs rescue-heal, oracle-visible)

- PADS: takes IDENT (ndivtakes 0) + equal lens + few single-bit divs (xor80/40) at stride 257 inside [bo,fo). OBSERVED both cells.
- RESCUE: takes DIVERGE (new/missed take, take-count or lens change). ABSENT both cells (9/9, 5/5 IDENT).
- Single-bit divs + IDENT takes => emission/HUF-table class. Rescue-decline lead has no signature here; it is falsified-as-owner for these 2 cells (may live elsewhere in the 11-e01 pool).

## 3. bed (minimal probe pair, merger re-use)

- P1: `oracle_probe enc e01 < vec` vs `port_cli enc e01 < vec`; takedec both; report (ntakes-o/ntakes-p, ndivtakes, fdiv, ndivbytes, div offsets+xors).
- Classify: ndivtakes==0 -> pads-family (trio lane-SAME); ndivtakes>=1 -> rescue/interaction (bulk).
- Post-commit re-run: expect trio-commit flips both rows to IDENT; bulk-commit must leave them IDENT (no-op proof). Bed script: tmp/m0/census.py.

## 4. routes

- Merger: land trio first; s07/s11 e01 rows are trio's acceptance check (2/2 IDENT). Bulk's rescue work targets the other 9 e01 cells (takes-div pool), not these.
- u-e01bulk-1 / u-e05trio-1/2 (sibling memos): stride-257 single-bit pattern is trio's; bulk lead needs a takes-div cell.

<<ANSWER-U-MERGE5-2-PADS-OWNS-BOTH>>
