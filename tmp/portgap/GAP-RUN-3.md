# GAP-RUN-3 — decoder residue via tracer surgery (PORTGAP-3)

Date: 2026-09-18. Lane: PORTGAP-3. Confinement: cleanroom only; zero
main-LZMESH contact. No commits. Adopt-wholesale from PORTGAP-2.

## PARTIAL-1 (adopt, 16:4x)

- ADOPTED (zero redo): GAP-RUN-2.md FULL (PARTIAL-1..6 + FINAL),
  GAP-RUN-1.md, dg2-verify.log (9 gaps: 3 under e01-2122 + 6 over
  e05/e09-90), gap2confirm.py, gap2s1/s2/s3/s4/s8/s9/s11.py,
  gap2s4/s8/s9/s10/s11.out, gap2s4-open.json, verify2.py,
  portrepo/Makefile, docs/CLEANROOM-LOG.md (template + portgap2 entry),
  lzmesh_dec.c FULL (1963 lines, fix #1 read: bs_end+lane_cap L408-430,
  4 reader caps, lit-run-clamp + residue comment L1625-1650).
- Fix #1 rule (landed): read-through (lane reads cap at bs end) +
  `lit_used+run <= round32(ds)` else FAIL + `take=min(run,ds-wblk,
  lit-room)`. Verified: dg 875->9, smoke PASS, unit 35/35, valid 192/192.
- Residue (FINAL): 3 UNDER e01-alpha-4096 pos16/23/29 bit4 (o=ok/p=ref,
  lu+run to r32+5); 6 OVER e05-90 + e09-90 identical pos70 bits5/6/7
  runs 38/70/134 (o=ref/p=ok). Ceiling hunt: 8 pts, NO fit in 12
  tracked vars; needs UNTRACED state (match-lens, dist vals,
  recent[], lane content).
- Plan: (1) gap3loc.py: pinpoint 9 (sel,size,pat,pos,bit) via narrow
  re-scan (blen-match blobs only, NOT full 116k); (2) tracer surgery
  on COPY in tmp/portgap/dbg (dec_gap3.c + cli): per-token dump of
  mlen, d, recent[4], lane bitpos, len/dist bytes; (3) run 9 + matched
  accepts, derive rule; (4) land fix #2 iff principled, else document
  kill data; (5) CLEANROOM-LOG entry.
- Next flush <=15min.

## PARTIAL-2 (tracer built + ceilings swept, 17:0x)

- gap3loc.py: 9 gaps pinpointed vs NEW port_cli: e01-4096-alpha
  pos16/23/29 b4 (under) + e05/e09-1000-sparse pos70 b5/6/7 (over).
  e05/e09 blobs byte-identical (6 over = 3 inputs x2 sels).
- Tracer surgery: dbg/dec_gap3.c (copy of landed src + G3 per-token
  dump: mlen/mtake/d/dist_used/recents/lenu/lenbytes/lane-bp/dsym/
  sb/suf + G3H header + G3ECHK + G3F/G3E fail sites) + gap3_stub.c +
  gap3_cli. Clean build, parity 160/160 vs port_cli.
- e05 boundary: run=24 both-ok vs run=25 o-ref/p-ok; deep-trace diff
  shows ONLY lenbyte 21->22 + run 24->25 differ (all untraced state
  identical: rec=230,153,1,1, mlen=2, lanes 4,4,0...).
- e01 b16 table (gap2s2.out): run=2512 const, oracle accepts lu<=1589
  (to 0x7f), refuses lu>=1590 (0x80+); port cuts at lu<=1584
  (lu+run<=4096). Oracle bound: lu+run<=4101 = r32+5 = litc+16 EXACT
  both edges (4085+16). e05-4343 needs litc+18. Tantalizing +/-2.
- gap3ceil2.py: scanned seeds 4000-4800, ~100 litf3-final pts with
  STRICT clean ceilings (pre-lines identical modulo len-lookahead):
  all contiguous rmin..R, rmin==take; solid pts (clean=255) O=R-take
  in 14..47; O=0 pts (clean=2-3) suspect, excluded from fit.
- Next: gap3fit.py feature table + correlation scan; e01 deep traces
  (0x7a/7b/7f/80, pos23/29). Flush <=15min.

## PARTIAL-3 (RULE FOUND, 17:2x)

- gap3fit.py over 81 solid ceilings: B=lu0+R clusters EXACTLY:
  B = tokc+31 (29/29, litc<=32) / B = tokc+63 (52/52, litc 33-39).
  C+1 = round32up(litc) EXACTLY; break precisely at litc 32|33
  (contiguous litc 20-39 coverage). Killed alternatives: r32(litc+
  distc) (4274), r32(litc-distc) (4255: 33-1=32->32, obs 64),
  r32(lu0), r32(R) (4090: R=33->64, obs 32); tokc-overlap pts (same
  tokc both clusters) + near-identical-lanebp pair (4413/4166)
  isolate litc as the anchor.
- RULE: lit_used + run <= tokc + round32up(litc) - 1. Overhang form:
  O <= tokc + slack(litc) - 1, slack = r32(litc)-litc.
- e01 CONFIRMS: tokc=6, litc=4085 -> bound 4101; oracle accepts
  4101 (0x7f) refuses 4102 (0x80); all 3 gaps sit EXACTLY at 4101
  (pos16/23: 1589+2512; pos29: 1573+2528). pos23 = ti3-run +16
  converging to pos16's ti4 state. e00-single/REPEAT consistent
  (tokc=1,litc=ds -> r32(ds); old bound was the special case).
- Spans RAW-lit (A), HUF-tok (B), HUF-lit (e01), distc 0-4.
- Safety: take==run implies lu+run<=litc<=bound (tokc>=1) -> check
  can apply per-token; fully-consumed runs always pass. Clamp +
  lit-room logic untouched. size_t arithmetic (u32 could overflow).
- Next: fix #2 in dbg/dec_fix2.c -> fast checks (dg1/gaps2-set/
  boundaries) -> land -> full 116k vs landed + smoke + unit.

## PARTIAL-4 (fix #2 verified in dbg + LANDED, 17:3x)

- dec_fix2.c (dbg copy, bound swap + comment only), fix2_cli clean
  build. gap3verify.py ALL GREEN: (1) dg1 40/40 byte-exact; (2) gaps2
  835/835 ok-ok-True (3 residue closed, 0 regressions); (3) 9/9
  residue CLOSED; (4a) e05-pos70 0/256 divs; (4b) e01-b16 0/256 divs;
  (5) 81 ceiling full-sweeps 20736/20736 match; (6) O=0 suspects 0
  divs (each; confirms non-ceiling agreement); (7) valid-identity
  pending full-line confirm (see gap3verify2).
- O=0-suspect shape noted: final token lenf=7 escape + big mtake
  (match fills ds); excluded from fit (not ceilings); fix2 matches
  oracle on their full sweeps regardless.
- LANDED: same edit in tmp/portrepo/src/lzmesh_dec.c (diff
  dec_fix2.c vs landed EMPTY); rebuilt port_cli + liblzmesh.a clean,
  zero warnings.
- Next: gap3loc 9->0 vs landed + gap3verify2 (6+7) + unit + smoke;
  full 116k vs landed in bg; CLEANROOM-LOG.

## PARTIAL-5 (landed gates green, full run in flight, 17:5x)

- gap3loc vs LANDED: gaps=0 on 18,750 mutants (3 target blobs) = 9->0.
  Pre-fix census (gap3loc.json overwritten; preserved here): e01
  4096 alphabet pos16/23/29 b4 o=ok/p=ref (blen 2122); e05+e09 1000
  sparse pos70 b5/6/7 o=ref/p=ok (blen 90).
- gap3verify2 vs LANDED: (6) O=0 suspects 0/4608 divs; (7) valid
  384/384 identical landed-vs-fix1base.
- make unit: RC=0, 35 suites fail=0, 0 FAIL, 950 PASS + 6 XPASS +
  13 XFAIL (unit-fix2.log; counts EXACTLY match portgap2).
- Smoke results/decgap3-smoke: PASS, 1232 cells, 0 fail.
- gap3full.py (full 116,612 vs landed) launched in bg, log
  dg3-verify.log. Awaiting gate before CLEANROOM-LOG + FINAL.

## FINAL (fix #2 landed, residue ZERO, 18:15)

- RULE FOUND + LANDED: lit_used + run <= tokc + round32up(litc) - 1
  (overhang form O <= tokc + slack(litc) - 1). Exact-fit: 81/81
  strict ceilings (tokc+31 litc<=32 / tokc+63 litc 33-39, break
  exactly 32|33) + e01 both-edges (4101 accept / 4102 refuse, all 3
  gaps exactly at 4101) + 835/835 gaps2 consistent + REPEAT/e00
  singles as special case (tokc=1,litc=ds -> r32(ds)).
- Gaps 9->0: full 116,612 neighborhood vs LANDED port_cli:
  gaps=0 over_accepts=0 (dg3-verify.log). Targeted: gap3loc 0/18750;
  dg1 40/40 byte-exact; gaps2 835/835 ok-ok; e05-pos70 0/256;
  e01-b16 0/256; 81 ceiling sweeps 20736/20736; O=0 sweeps 0/4608.
- Smoke results/decgap3-smoke: PASS (1232 cells, 0 fail). Unit:
  RC=0, 35 suites fail=0, 950 PASS + 6 XPASS + 13 XFAIL (identical
  counts to portgap2). Valid streams: 384/384 identical
  landed-vs-fix1base (plus 192/192 fix2-vs-port pre-land).
- Battery (valid streams): DEC buckets were 0, stay 0 (decoder-only
  change, valid-identical by proof + test). Encoder untouched
  (encbatt owns lzmesh_enc.c): full-tier ENC_DIFF stays 3,957 (not
  re-run: same rationale as portgap2).
- Files changed: tmp/portrepo/src/lzmesh_dec.c (fix #2: 1 bound
  expression + comment block); rebuilt port_cli + liblzmesh.a.
  Notes: this file + gap3loc/ceil2/fit/dump/verify/verify2/full.py +
  gap3ceil2.json + gap3traces/ + dg3-verify.log + unit-fix2.log +
  results/decgap3-smoke. CLEANROOM-LOG entry appended per template.
- Doctrine note: fix #1's r32(ds) was the single-token special case
  of this rule; the litc-anchored + tokc-allowance form unifies all
  probed domains (RAW/HUF x lit/tok, distc 0-4, ds 64-10000).
