# ENC-BATT-R4 — R3-A2 close (L0-litonly-HUF) + T4 tok-fold + L0 pad carve-out (EXEC)

Date: 2026-09-18. Lane: ENC-BATT (execution). Confinement: LZMESH-cleanroom
only; zero main-LZMESH contact. No commits. Builds on ENC-BATT-R3 (77 seeds,
47,740 cells, 6,031 ENC_DIFF, zero every other bucket).

STATUS: COMPLETE. Fixes landed + unit green + full 77-seed battery re-run
done (§6 counts final).

## 1. RESULT (headline)

- **47,740 cells, 4,403 ENC_DIFF (R3: 6,031; -1,628, FIXED 1628 /
  REGRESSED 0)**; every other bucket still ZERO. Pass 90.78% (R3: 87.37%).
- Per-selector: e00 2123->582 (-1541) | e01 1851->1822 (-29) |
  e05 1025->996 (-29) | e09 1032->1003 (-29). EXACT accounting (§6).
- R3-A2 CLOSED (port-coverage): new u36 L0-litonly-HUF single-block shape
  (forced tc1/dc0/litc==ds parse, u35 lane pack, cap n<=16393 oracle-bisected).
  e00-min repro -> IDENTICAL (44B). Fixes 1541 e00 cells.
- R2-T4 CLOSED (port-bug): u23 tok all-eq fold (u21-style); s17-n24 repro ->
  IDENTICAL. Fixes 87 cells (29 sparse x e01/e05/e09); MODES-only -> 0.
- NEW SPEC CARVE-OUT R4-A3 filed (S5.6 row (a)): B-TAB pad emission does NOT
  fire at L0 (1576/1576 L0 lanes P=0 incl 97 listed-(L,k); used=8/16/24 all
  zero). u36 emits P=0 on listed lanes; u35 (L1+) keeps the decline (safe).
- NEW OPEN ITEM R4-A4 (Huffman limit rule): oracle uses a freq-dependent
  length limit (port PM verified EXACT given the right q: 55/56 cells match
  some q; rule unfitted — §5). 230 small-cell COMPvCOMP residual; unit XFAIL
  pinned (m30-E).
- R3-A1 (e01 L1 P0-predicate): still OPEN, spec lane; no port change (per R3
  fix-vs-spec grade). R3 FIX-A + PMAX64 verified still in tree (no rework).

## 2. FIXES LANDED (in-tree, uncommitted)

### FIX-B: u36 L0-litonly-HUF (R3-A2 close)

Per R3-A2 work item: L0 no-finding (S5.7c) forces the litonly parse for every
non-run input (no cert needed, unlike u35). Reuses u35_lengths (new ncap
param) + u35_layout (NCAP relaxed 4096 -> 16393 + l0 pad flag) + u35 bit
packer (emit refactored to shared inner + thin u35/u36 wrappers; u35 behavior
bit-identical). Gate: level==0, non-run (runs stay u10/u16), n<=16393
(U36_NCAP = oracle max-single bisect; first multi block ds=16385), S5.5
rollback bits<8n, comp_keep (TIER-1 D>fo, TIER-2 outpos<=n). NO period
exclusion (u12/u18/u35 all exclude L0; oracle L0 periodics take this shape,
R4-probed byte-identical). Wired into u4_want_comp (L0 non-run arm) +
lzmesh_encode L0 emit dispatch (run/non-run split).

### FIX-C: u23 tok_eq fold (R2-T4 close)

R2-proven root: u23_layout hardcoded tok RAW. Ported the u21 fold verbatim:
per-token tb via lzmesh_u7_token_rep(litf,0,mc>6?7:mc) with u23's own litf
(first?pend : pend==2?3 : pend+1), mtok=mode_trivial(tc,tok_eq) incl tc==1
REPEAT (u24 solo pin), tokb into modes/bo; emit writes 1 tok byte iff REPEAT.
s17-n24-sparse e01 (R2 T4 repro) -> IDENTICAL.

### R4-A3: L0 B-TAB carve-out (SPEC AMENDMENT, S5.6 row (a))

Proposed spec text (append to row (a); grade PROBABLE): "Row-(a) B-TAB
emission is gated on level >= 1 (finder levels). At L0 (no finding, forced
litonly parse) all lane pads are 0, including B-TAB-listed (lastL,k): 1576/
1576 L0 lanes P==0 over 220 crafted cells (k=2..4, n=43..800), incl 97
listed lanes (9,4/5/6/7),(10,5/6/7) all P==0 and 0 nonzero unlisted lanes;
used==8/16/24 all zero (rules out a used-gated reading of single-HUF)."
Port rule usable now: L0 lit-HUF emits P=0 unconditionally (landed in u36).
OPEN (R4-A3-L1): L1+ listed-lane emission unretested by this lane (u35 keeps
declining; spec row-(a) evidence stands unchallenged there).

### Stale-test updates (all oracle-confirmed IDENT before flipping)

- test_m16_shapep_eb4: L0 altAB/p7 n=100 RAW -> COMP (51B/75B IDENT).
- test_m19_shapep_long: L0 AABA100 RAW -> COMP (51B IDENT; +comp_one helper).
- test_m21_shapep_suf: L0 p9/p12 RAW -> COMP (83B/87B IDENT); p32 stays RAW
  (S5.5 rollback, IDENT); +comp_one helper.
- test_m27_tokrepeat: L0 lead1esc n313 RAW -> 87B byte-exact COMP pin.
- test_m29_e2b_term: L0 sweep n107/n307 RAW -> 54B/82B byte-exact COMP pins.
- test_m30_shaper12cd: L0 E n315 -> XFAIL (port 88B vs oracle 87B, R4-A4).

### Files changed

- `tmp/portrepo/src/lzmesh_enc.c`: u23 fold (~20 lines); u36 want + emit
  inner/wrappers + lengths ncap + layout cap/flag (~90 lines); want/emit
  wiring + seam comment (~15 lines).
- `tmp/portrepo/tests/unit/test_m{16,19,21,27,29,30}*`: pins above.
- `make unit` green (exit 0; all suites fail=0; XFAILs only incl new m30-E).

## 3. VERIFICATION BEFORE BATTERY

- Build warning-free (cc -O2 -Wall -Wextra).
- R3 min repros: e00 IDENT (was DIFF), e05/e09 IDENT (kept), e01 DIFF by
  design (R3-A1 open), s17 e01 IDENT (T4 repro fixed).
- L0 sweep (alpha/sparse/period x 13 sizes 43..20000): IDENT except n>16393
  multi-block (open, port RAW) — period/sparse/alpha all byte-exact <=16393.
- L0 textlike: COMPvCOMP same-length DIFFs (R4-A4 tie-break, §5) — still
  ENC_DIFF, no new bucket, no regress-vs-R3 bucket change.
- B-TAB hunt: btab_hunt.py (220 cells, 1576 lanes) + l1pad_hunt.py (L1 listed
  construction attempt: 0 listed lanes in 40 greedy de-Bruijn k=10 seeds —
  lanes too long; L1 side left to spec lane).

## 4. FIX-VS-SPEC LEDGER (R3 grades + R4 findings)

| Item | R3 grade | R4 disposition |
| FIX-A (u12/u18 head-aware slots) | port-bug, FIXED in R3 | verified in tree, no rework |
| PMAX64 (u18 56->64) | port-bug, FIXED in R3 | verified in tree, no rework |
| R3-A1 (L1 P0-insert model) | SPEC-GAP, P0 OPEN | still open (spec lane); no port change |
| R3-A2 (L0-litonly-HUF) | PORT-COVERAGE, spec-complete | CLOSED by FIX-B (this round) |
| R2-T4 (u23 tok fold) | PORT-BUG | CLOSED by FIX-C (this round) |
| R4-A3 (L0 B-TAB carve-out) | NEW (found R4) | SPEC amendment filed (§2); port rule landed |
| R4-A4 (Huffman limit rule) | NEW (found R4) | OPEN; port PM verified exact, limit rule unfitted (§5) |
| R2-T5 (u16 past 65535) | documented limit | untouched (52 e00 run cells stay) |

## 5. R4-A4: HUFFMAN LENGTH-LIMIT RULE (open investigation)

Symptom: port lit-HUF lengths != oracle lengths on some inputs. Smallest:
m30-E (k=5 {A:300,B:12,X:1,Y:1,Z:1}): port 88B lens {A:1,B:2,Z:3,X:4,Y:4}
vs oracle 87B lens {A:1,B:3,X:3,Y:3,Z:3}. Textlike class same signature
(fo +-1, same modes/tc/lc/litc/dc/tok; symbol lens often IDENTICAL, META
lens diverge: text2 meta oracle {0:1,2:3,3:3,4:3,5:3} vs port
{0:1,2:4,3:4,4:3,5:2}, same cost 56 — true tie-break at meta level).

Findings (tooling: hufx.py table extractor + hufdec.py full-decode verifier,
both decode-verified MATCH on all probed cells):
- Port package-merge is CORRECT: oracle lens == port solve(q) EXACTLY (full
  assignment) for some q in 55/56 crafted cells (60-cell limit hunt; 1
  no-match outlier at used=13, possibly extraction edge). The divergence is
  the LIMIT q, not the solver: port uses w23(256,10)=10 (effectively
  unlimited); oracle uses small freq-dependent limits (observed 3..7).
- m30-E: oracle == solve(3) exactly (optimal maxlen-3; port optimum at q>=4).
  Oracle's choice is NOT actual-total-minimal (431 > 426 available) — the
  objective over-penalizes length diversity vs reality.
- Refuted rules: limit=f(used) (t=11 vs t=59: same n/used, limits 6/5);
  limit=umaxlen-1 (t=29 vs m30-E: same used/umaxlen, limits >=4/3);
  objective data+K×distinct for K=1..16 (best 11/17 binding);
  ladder {w23-2..w23} or {umax-2..umax} with data+8×distinct (41/56, 37/56).
- Open: the exact limit rule + ladder + objective + tie-breaks. 230-cell
  residual (e00 small: textlike 168 + sparse 44 + alphabet 17 + period 1).
  Next: wider feature fit (table-model variants, greedy ladders) or spec-lane
  S3.7 limit-leg; meta sub-case (fixed-3 vs objective) rides along.

## 6. RE-RUN RESULTS (R3-equivalent full battery, post-fix)

Command (same 10-shard layout as R2/R3):
`battery.py --oracle ./oracle_probe --port ./port_cli --out
results/encbatt-r4/shard<off> --tier full --seeds <n> --seed-offset <off>
--selectors e00,e01,e05,e09`
(launched 2026-09-18T05:20:34Z; 10 parallel shards.)

- **47,740 cells, 4,403 ENC_DIFF (-1,628 vs R3)**; every other bucket
  still ZERO (DEC_DIFF/ENC_ZERO_ASYM/DEC_ZERO_ASYM/CROSS_FAIL/
  ROUNDTRIP_FAIL/ORACLE_BAD/NONDET/CRASH/TIMEOUT all 0).
- Per-selector: e00 2123->582 (-1541) | e01 1851->1822 (-29) |
  e05 1025->996 (-29) | e09 1032->1003 (-29). Pass 90.78% (R3: 87.37%).
- Flip-analysis vs R3 fail-set: FIXED 1628 (e00 sparse 766 + alphabet 374
  + period 338 + textlike 63 = 1541 u36; sparse 29 x e01/e05/e09 = 87 T4);
  REGRESSED 0 (no R3-identical cell flipped).
- Repro re-runs: e00-min IDENT (44B, was DIFF); e05/e09-min IDENT (kept);
  e01-min still oCOMP/pRAW (by design, R3-A1); s17 e01 IDENT (T4 fixed).
- e00 residual 582 = multi-block n>16393 (300: period 69 + alphabet 77 +
  textlike 77 + sparse 77) + T5 runs n>65535 (52) + R4-A4 small-cell
  COMPvCOMP (230: textlike 168 + sparse 44 + alphabet 17 + period 1).
- `make unit` green (exit 0; all suites fail=0; XFAILs only incl new m30-E);
  build warning-free.

## 7. REMAINING CLASSES + NEXT LEGS (rev R3 §7)

- R4-A4 limit rule (230 e00 cells + meta ties; §5 evidence + tooling ready).
- L0 multi-block HUF (n>16393, 300 e00 cells): first-block ds=16385
  schedule open (u16-M12 analog for HUF).
- R3-A1 P0-hunt (spec lane); T5 u16 past 65535 (52 e00 runs); R2 L3-L9.
- e01/e05/e09 residual (~3.8k) still dominated by general-COMP coverage
  (S5.9.a architectural) per R3 §7.

## 8. ARTIFACTS

- Report: this file. Tooling (tmp/encbatt): btab_hunt.py, l1pad_hunt.py,
  hufx.py (table extractor), hufdec.py (decode verifier), limhunt*.py,
  objfit.py, rulefit.py, limfeat.py + .bin vectors. Probes:
  tmp/portrepo/probe-r4/probe_{u36,pm,lim,w,cost,obj}.c (in-port walks;
  built under probe-r4/, not committed).
- Battery: `tmp/portrepo/results/encbatt-r4/` (10 shards + logs).
