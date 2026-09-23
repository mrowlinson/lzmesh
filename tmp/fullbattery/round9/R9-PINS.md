# R9-PINS — adoptable R9 pin record (M39 DUT, ENCBATTERY-R9)

Lane: R9-PINS. Source: RUN-R9 + DIVERGENCE-R9 + ENC-TRIAGE-R9 (read-allow)
+ slices.log head + run/ artifact listing (read-only). No LZMESH/ contact.
No commits.

## 1. Campaign pins

- Battery: FULL 77-seed ENCODE battery, 59752 cells, 0 skipped, adv 180/180.
- Slices: 11 x 7 seeds (0-6 … 70-76), 11/11 rc=1 CHAIN-DONE, no BREAK/kills.
  Resume path exercised 10x, 0 mismatch. Sliced wall sum 4621.7s.
- Per-slice cum ENC: 1586/3130/4640/6171/7704/9268/10714/12173/13751/15265/16782
  (R8 deltas 0/0/0/0/0/-6/-6/-9/-9/-9/-12, monotonic, no reopenings).
- DUT freeze: round9/bin-port-r9-1709-128248, 128248B,
  sha256 `7dcf41edca95152e262700798456c83da9b9d475c627fcde42ac1d4b72252d21`.
  FREEZE-HHMM 1709. Post-M39 merged tree.
- enc src: 7413L / 262577B,
  sha256 `0a4122e04d3229afc0cd30ae90c6c779025b6c8a874aa52e56cf1dc18fbd5f59`
  == M39-LOG B0 pin (pre+post confirmed, zero source edits).
- dec src: 1928L / 70901B,
  sha256 `549d27abd41caef3932ac9e509e4dd1e9ccc5f0f92be863783d47f7e2dec2cc3`
  == M38 freeze == M39 B5 (pre+post confirmed).
- Unit: `make unit` exit 0, 934 PASS / 0 FAIL / 20 XFAIL / 6 XPASS, zero
  warnings == M39-B1 EXACT. `make selftest` OK (PASS 1232 + sabotage
  FAIL-as-expected). Build `make clean && make all` rc=0 zero warnings.
- Oracle pin: oracle_probe sha256
  `60080c8a0680384b9fbad2a2dbf228a3fdad8d2eb742833500b97b902d2d228d`
  == R7/R8 pin, no drift. macOS 27.0/26A428 libcompression. Single oracle
  (two-build leg untested).
- Cache pins HELD: slice-1 live audit 112/112 live==cache; supplemental live
  re-encode of all 16782 failing vectors 16782/16782; per-cell i/o sha inline
  on 59752 cells, 0 cache-miss rows. Zips + manifest mtimes 13:36 R7 regen
  set, sizes == R8 record EXACT. No regen.
- Probe legs: F1-n29 IDENT RAW35, n39 IDENT COMP32, zeros43-e00 IDENT COMP23,
  s14shape-e01 IDENT RAW30 — all R8-identical. s313 leg skipped (out-of-wall;
  adv tier ran in-campaign 180/0).
- Corpus/oraclecache READ-ONLY; results/ restored EMPTY as found.

## 2. ENC / DEC / ADV / E-split / COMP pins + narrowed seeds

Adopt R9 as M39-era ENC baseline (M38-era 16794 pin SUPERSEDED):

- ENC_DIFF 16782 (R8 16794, -12). Per-sel: e00 4515 EXACT / e01 4391 (-4) /
  e05 3930 (-4) / e09 3946 (-4).
- DEC buckets 0 (all). ADV 0 findings (180/180 cells).
  NONDET/CRASH/TIMEOUT/ORACLE_BAD/CROSS/ROUNDTRIP 0.
- E-split: E1 16020 (e00 4515 / e01 3875 / e05 3807 / e09 3823; -12, e00 exact,
  -4 per non-e00 sel) / E2a 0 (closure holds) / E2b 654 (e01 458 / e05 98 /
  e09 98, EXACT) / E2c 108 (e01 58 / e05 25 / e09 25, EXACT).
- plen: p>o 16032 (-12, closures) / p<o 723 EXACT / p==o 27 EXACT.
- Tag census: fail+01 16674 / fail+00 108 / pass+01 13758 / pass+00 28596 /
  pass+lone-ff 616. Oracle totals COMP 30432 / RAW 29320 == R8 EXACT.
- COMP byte-match 13758/30432 = 45.21% (R8 13746, +12, no regression).
  NOTE: ENC-TRIAGE-R9 §5 prints 45.18% — arithmetic slip; recomputed here
  45.20899…% → 45.21% (RUN-R9/DIVERGENCE-R9 correct). Adopt 45.21%.
- E2b shapes R8-exact: firstdiff@5 627/654 + @14 27/654; port bo/fo
  15/15+16/16 = 543/654; oracle spread 14..47. E2c firstdiff@0 108/108.
- p<=o both-legs decode proof 750/750 exact both sides, 0 bad (== R8 count).
- Smallest repros live-verified 4/4 EXACT: e00 n43 s01-zeros o44[01]/p49[00];
  e01/e05/e09 n25 zeros-v1 o31[00]/p26[01].
- Floor check 8/8 byte-identical to R8 (s14-n24-runs-v1 IDENT COMP25 on
  e01/e05/e09; s01-n43-zeros e00 still DIFF).
- Narrowed seeds: s35 217 / s41 218 / s55 195 / s75 214 (-3 each; one closure
  per non-e00 sel per seed). Other 73 seeds R8-identical counts.
- Structure: 4 distinct battery inputs (one per narrowed seed) x 3 sels
  (e01/e05/e09) = 12 cells. Closed-12 proven E1-class RAW->COMP-identical;
  no single (family,size) isolates them (per-seed inputs differ).
- Bars: G1 PASS (DEC 0 + ADV 0). G2 PASS (16782 < 16794). G3 PASS (E2a 0,
  E1 down, e00 exact, E2b/E2c held). G4 PASS (13758 >= 13746). G5 PASS
  (NONDET 0; unit+selftest re-green pre-grind; smoke leg from M39 same-sha).

## 3. Triage verdict carry

- ENC-TRIAGE-R9 verdict: ADOPT-R9-pins. Genuine-close 12, suspect 0.
- All 12 flips E1-class RAW→COMP-identical, designed pack9-arm narrowing:
  E1-only move; selector pattern e01/e05/e09 (never e00) matches M39 C5d sweep
  signature exactly; COMP +12 compensates ENC -12; slice cum monotonic;
  zero reverse deltas (sweep 75 RAW→COMP / 0 COMP→RAW); smallest/floor pins
  byte-identical; 2/2 single-cell confirms byte-exact (e01 s00-n25
  c53ce7231d468d90; e09 s12-n25 c560c707f3947a75).
- Contamination triggers ALL negative (plan §3 list). Campaign VALID.
- Masked-churn bound: counts alone can't exclude E1 closure+reopen pairs, but
  any reopen must be E1 (all other cuts R8-exact), monotonic cum, zero
  reversals — implausible; R8-failset diff lane closes formally (non-blocking).

## 4. Gaps / owed (non-blocking, adopted pins stand)

1. Closed-12 exact input identities (IDs/shapes/sizes) — needs R8-failset diff;
   R8 findings/checkpoints outside this lane's wall. Granted lane owns.
   Never cite vector identities from R9.
2. Fresh live-oracle re-confirm of the 12 closed vectors (closed ≡ port==cache;
   cache pins held; live leg owed for completeness).
3. ENC-TRIAGE-R9 §5 DUT line ("sha 0a062fed runner-reported") is truncated and
   inconsistent with RUN-R9/DIVERGENCE-R9 full pins (enc src 0a4122e0…,
   binary 7dcf41ed…); adopt §1 full pins, treat triage line as slip.
4. Runner-reported-from-out-of-wall items (consistency-verified, direct
   re-derivation owed elsewhere): R8 per-seed/per-(seed,sel) counts, B0 pin,
   M39-LOG unit/table claims carried second-hand.
5. No ENC==0 / u34-closed / P0-closed-by-battery claim. No two-build leg
   (single oracle; G5 hard-blocker stands). No second-vendor oracle, no
   goldens. s313-style out-of-wall legs stay out. r7r1_confirm not re-run
   (round7 outside wall; P0-close owned by supplement). u34-bar gate rides after.

READS: RUN-R9 + DIVERGENCE-R9 + ENC-TRIAGE-R9 + MAILBOX tail + slices.log head
+ run/ listing. Zero port-source reads. Zero LZMESH/ contact. Writes: R9-PINS.md ONLY. No commits.
