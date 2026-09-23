# GAP-RUN-2 — port-vs-Apple gap close (PORTGAP-2)

Date: 2026-09-18. Lane: PORTGAP-2. Confinement: cleanroom only; zero
main-LZMESH contact. No commits. Adopt-partial from PORTGAP-1 (died ~14:53).

## PARTIAL-1 (inventory + adopt, 15:12)

- Prior worker state ADOPTED (no redo):
  - GAP-RUN-1 PARTIAL-1..4 read full. Battery triage: r13 47,740 cells,
    3,957 ENC_DIFF only, zero decoder buckets. DEC-vs-Apple full-tier
    CONFIRMED clean on valid streams (was unconfirmed).
  - Fresh full-tier findings EXIST (<3h): encbatt-r14 (12:36-12:46,
    3,957 ENC_DIFF) + encbatt-r15 (12:50, 3,957 identical). NO fresh
    full-battery run needed (STEP 2 skipped by condition).
  - ENC-BATT-R14/R15 read full: triple-negative R15, 0/0/0 moves,
    QM-GAP3 residue 77, SUB WONTFIX, T2 parked. Encoder = no cheap gap.
  - dg1: 8,233 malformed dec cases, 40 gaps, all oracle-ok/port-refused,
    single-bit flips (findings-decgap.jsonl 40 rows read).
  - Gaps2 + triage2/3/4/5, sweep6, tok, tblens scripts read. dbg/ CLIs
    present: dbg_cli, bounds_cli, fix_cli (14:20), fixdbg_cli (14:50),
    tok_cli (14:52). Died mid tok/sweep6 analysis.
  - PARTIAL-4 claim: TRUE bound lit_used+run <= r32(ds); fix lives ONLY
    in tmp/portgap/dbg/dec_fix.c etc, NOT landed to portrepo src.
- src mtimes: lzmesh_dec.c Sep 17 23:47 (UNTOUCHED by gap worker);
  lzmesh_enc.c Sep 18 12:30 = encbatt FIX-L+M (md5 b245de3e per R15),
  NOT gap-worker edit. port_cli 12:30 matches encbatt base.
- Plan: (1) verify PARTIAL-4 fix on dg1 + full neighborhood re-run;
  (2) resolve tok/sweep6 residue (e05-br61, e01-b16 mutants); (3) land
  minimal decoder fix to tmp/portrepo/src/lzmesh_dec.c; (4) unit + smoke
  + affected battery subset confirm; (5) CLEANROOM-LOG entry.
- Next flush ≤15:27.

## PARTIAL-2 (residue characterized, 15:25)

- verify1.py re-run: dg1 40/40 CLOSED byte-exact under dbg fix (adopted).
- e00-188 full pos×bit (1,504 cases): 0 divs vs fix (PARTIAL-4 holds).
- NEW residue (prior worker died tracing it), both vs CURRENT fix:
  - e05 sparse-1000 abs70: oracle accepts run 6..24 (19 vals), fix
    accepts run 6..~257 (252 vals) = fix OVER-accepts (gap2s1.py table).
    Final token (w=994, lu=24, litc=30, ds=1000, take=6 const).
  - e01 alpha-4096 abs16: oracle 0x6f..0x7f (17), fix 0x6f..0x7a (12) =
    fix UNDER-accepts 5 (gap2s2.py table). Final token ti=5 run=2512,
    lu=1573+k, oracle tolerates lu+run to 4101 (r32+5!).
- PARTIAL-4 rule (lu+run<=r32(ds)) REFUTED both directions: e05 refuses
  lu+run=49 (way under 1024); e01 accepts 4101 (over 4096). No single
  threshold on lu+run / w+run / overhang fits (empty intersections);
  parity-of-(w+run) fits 4/4 but needs mechanism + more points.
- Oracle clamps in both (olen 1000/4096 exact on accepts).
- Next: e00-HUF u-table re-derive + ceiling points at other tokens to
  fit true rule; then land decoder fix. Full-neighborhood verify2 still
  to launch (long). Next flush ≤15:40.

## PARTIAL-3 (gap2s4 + rule hunt, 15:43)

- gap2s4.py: re-ran gaps2's 835 mutants vs CURRENT fix: 832 CLOSED
  byte-exact, 3 still open (all e01-alpha-4096 ti=5 family: pos16b4,
  pos23b4, pos29b4 = t0run-shift +5..+16 over r32).
- Fix outputs identical across e05 sweep (all == raw): refusal purely
  about declared run value (24 accept / 25+ refuse at w=994, lu=24,
  take=6, litc=30, ds=1000).
- Forged-ds=2000 probe: all refuse both sides (end-checks) — dead end.
- pos69 sweep: 0 divs (port already matches; pos69 = len/dist domain).
  ti16run ← pos70 ONLY (run = b70+3).
- Footer parse: e05 cnt=[17,15,30,2], e01 cnt=[6,18,4085,0].
  lenc-remaining theory DEAD (both 0 remaining, S still differs).
- Unified form: run <= CAP - POS with CAP - ANCHOR = S ∈ {16, 18}
  (overhang <= S equivalently): e05 S=18, e01 S=16. Fits: S=16+distc
  (2 vs 0) — mechanism-free, needs test. Alternatives needing data:
  S(ds) threshold, S(selector). REPEAT single-token fits r32 (slack 0),
  so first-vs-later may differ; P1 "pure clamp" vacuous (mid-block,
  take=run, no overhang possible).
- verify2.py full (valid-192 + ~120k neighborhood) launched 15:33 in
  background, log dg2-verify.log (block-buffered, no progress visible).
- Next: e00-188 final-token ceiling (S at ds=1000/sel=e00: discriminates
  ds vs selector vs distc); read dist_resolve source. Flush ≤15:58.

## PARTIAL-4 (mechanism insight + land decision, 15:54)

- e00-188 (SINGLE token, litc=1000, ds=1000, distc=0): 6-lenbyte sweeps,
  0 divs everywhere; oracle max run=1023 = r32 EXACT (lu+run=1024).
  Singles obey r32 (REPEAT caps too: w+run=r32 exact all N).
- e00-4096-alpha also single-token (e00 always single?) — no e00-multi.
- e05-64-period single-token: runs unreachable by 1B sweeps (Huffman),
  0 divs, inconclusive.
- pos56 (thought raw run byte): Huffman-coded, 3/256 valid, all run=2.
  Correction: run is a LEN-STREAM value only for lit_f=3; lit_f=2/1/0
  give run=2/1/0 const. pos56-68 = len-lane (match-lens), pos70 = the
  len entry read AS ti16's run. Only raw-run sweeps: pos70, e01-b16.
- Rule status: singles=r32 (exact, 3 domains); multi-final: overhang
  S=18 (e05,distc=2) / 16 (e01,distc=0). S=16+distc fits but untested
  beyond 2 pts; e09 (distc=655) would predict absurd S=671 — awaiting
  verify2 gaps for e09 residue signal.
- DECISION: land fix #1 (current dbg fix: read-through + lu+run<=r32 +
  clamp) to portrepo dec NOW — strict improvement on every probed
  domain (dg1 40→0, gaps2-set 835→3, e00 0-div, e05 1→19 matched,
  e01 1→12 matched), valid streams untouched by construction. Residue
  (e01 +5-over, e05 over-accept) becomes fix #2 after verify2 lands.
- verify2 bg (launched 15:33) still running, log empty (buffered).
- Next: land + rebuild + unit + smoke + dg1/gaps2-set re-confirm.
  Flush ≤16:10.

## PARTIAL-5 (fix #1 LANDED + confirmed, 16:0x)

- Landed 12 edits to tmp/portrepo/src/lzmesh_dec.c (bs_end field +
  lz_u3_lane_cap + 3 inits + 4 reader caps + lit-run-clamp hunk).
  diff vs dbg/dec_fix.c: ONLY added PORTGAP-2 residue comment (5 lines).
- Rebuilt port_cli + liblzmesh.a clean, zero warnings (15:56).
- gap2confirm.py vs NEW port_cli: dg1 40/40 byte-exact; gaps2-set
  832/835 byte-exact + 3 known e01 residue. Matches dbg predictions.
- make unit: exit 0 (all suites green; exact counts to capture).
- Smoke battery (results/decgap1-smoke) launched, running in bg.
- verify2 bg (15:33) still running.
- Next: smoke verdict + unit counts + CLEANROOM-LOG; then fix #2
  (residue rule) with verify2 gaps. Flush ≤16:20.

## PARTIAL-6 (S-rule hunt: 6 points, no fit, 16:15)

- gap2s8/s9/s10/s11: clean-state final-run ceilings (oracle accepts,
  pre-final trace + final shape/w/lu identical):
  sd=4343 R=24 O=18 (distc=2,litc=30,lu=24,take=6,tokc=17,lenc=15)
  sd=4398 R=50 O=44 (distc=0,litc=34,lu=28,take=6,tokc=15,lenc=19)
  sd=4361 R=51 O=42 (distc=0,litc=36,lu=27,take=9,tokc=15,lenc=13)
  sd=4365 R=39 O=31 (distc=4,litc=24,lu=16,take=8,tokc=24,lenc=13)
  sd=4355 R=32 O=25 (distc=1,litc=26,lu=19,take=7,tokc=20,lenc=16)
  sd=4357 R=40 O=32 (distc=2,litc=23,lu=15,take=8,tokc=24,lenc=16)
- S=16+distc REFUTED (4398 distc=0 O=44; 4343/4357 same distc=2,
  O=18/32). EVERY tracked single variable splits (distc/take/lu/
  litc/lenc/tokc/w/bo/blen all have same-x-different-O pairs).
  Rule needs 2+ vars or untraced state (dist vals, match lens,
  recent[], len/lane content). Pairs sharing tokc agree closely
  ((R-litc): tokc15→15.5, tokc24→16) but 4-pt V-shape likely chance.
- e01-ti5 O=16 (take≈2500) vs e05 O=18..44 (take 6..9): different
  regime or same multi-var rule.
- Next: smoke verdict + verify2 gaps (highest value: e09 + full
  residue census) → then fix #2 or report. Flush ≤16:30.

## FINAL (fix #1 landed, residue documented, no fix #2, 16:25)

- verify2 COMPLETE (116,612 mutants, 20 blobs): valid-identity 192/192;
  gaps=9 (3 under + 6 over), down from 875 (40 dg1 + 835 gaps2-set).
  - 3 under: e01-alpha-4096 (pos16b4/pos23b4/pos29b4), o=ok/p=refused,
    final ti=5 lu+run to r32+5 (oracle accepts, fix refuses).
  - 6 over: e05-90 + e09-90 IDENTICAL (pos70 bits 5/6/7 → runs
    38/70/134), o=refused/p=ok. e09-sparse-1000 ≡ e05 layout here.
- Smoke battery vs NEW port_cli: PASS (1,232 cells, 0 fail,
  results/decgap1-smoke). Unit: exit 0, 35/35 fail=0 (950 PASS +
  6 XPASS + 13 XFAIL lines).
- Fix #2 hunt (ceiling rule): 8 blobs with clean-state final-run
  ceilings R (oracle max run): e00-single 1023 (=r32-lu EXACT),
  REPEAT-1000 1023 (=r32-lu EXACT, P1's "cap 1020" corrected),
  e01-alpha O=16 (lu+run to r32+5), e05s R=24/50/51/39/32/40
  (O=18/44/42/31/25/32). NO fit in 12 tracked vars (distc/take/lu/
  litc/lenc/tokc/w/bo/blen/matches all split; S=16+distc REFUTED;
  R=litc+16 fits 4/6 ±1 but −22/−10 on other two; w+run<=r32 would
  regress the 835; r32+5 would be single-blob numerology, e09-band
  unknown, e00/e05/REPEAT can't reach band to generalize).
  Residue rule needs UNTRACED state (match-lens, dist vals, recent[],
  lane content) → follow-up lane with tracer surgery. NO fix #2
  landed (regression risk, no principled rule).
- Before/after (malformed-input agreement, port-vs-Apple):
  dg1: 40 gaps → 0. gaps2-set: 835 → 3. Full 116k neighborhood: 9
  (3 under + 6 over; pre-fix count on same set unmeasured but ≥875
  by construction). Valid streams: identical (192/192 + smoke PASS).
- Battery (valid streams): DEC buckets were 0, stay 0. Encoder
  untouched (encbatt owns lzmesh_enc.c; R15 triple-negative, no cheap
  gap): full-tier ENC_DIFF stays 3,957 (not re-run: decoder-only
  change, valid-identical by proof + test).
- Files changed: tmp/portrepo/src/lzmesh_dec.c (12 edits, fix #1);
  rebuilt port_cli + liblzmesh.a. Notes: this file + gap2s1/s2/s4/
  s8/s9/s11/s12 + gap2confirm.py + *.out + dg2-verify.log.
  CLEANROOM-LOG entry appended per template.
