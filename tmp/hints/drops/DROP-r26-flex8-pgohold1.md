# DROP-r26-flex8-pgohold1 (PGO-submit prep audit GREEN + HOLD/FRESH forensics byte-identical to R25; R26 submit checklist enclosed)

lane: r26-flex8 for r26-matrix | base 3acc740e6 | local only, ZERO Air bytes.
rig: flex-built port_cli (warn0, enc 3fec8aa3/dec 0dae2df4 EXACT) +
flex-built oracle_probe (system lib) + local `make pgo`.
ev: NVME waves/r26-flex8/ (pb/ + build logs + pgobytes-local.txt +
bytes-hold/ + bytes-fresh/ + hold.log + fresh.log).

## PGO audit (R25 SUBMIT-CMD + gate scripts + local PGO smoke, first-hand)

- gate scripts carry ZERO round/pin strings (cmp.py + run_gated.sh +
  matrix_gated.sh grep-clean). no stale pins in code path.
- src/ exactly 3 .c (enc/dec/port_cli) -> R25 rm list covers all .o.
  no stale-.o gap.
- local `make pgo`: rc0, warn-grep 2, text IDENTICAL to R25 remote
  (profile-out-of-date 1 fn + summary line; Makefile "exactly one"
  comment counts warning, recipe counts lines -> clarified, not bug).
  build-pgo.log diff vs committed R25: ONLY abspath lines (remote
  LZMESH-jobs vs local NVME; llvm-profdata CLT vs Xcode). flags same.
- PGO-IDENT loop (recipe verbatim): 12/12 IDENT locally on tip.
- flex5 filename-keyed-profdata footgun: N/A here (in-tree same-name
  gen/use flow; profile consumed, warnings prove it).

## R26 PGO-submit checklist (4 bumps, all cosmetic/labels)

1. header pins @7b4e78291 -> 3acc740e6.
2. forensics echo "R24-land tip" -> "R25-land tip" (stale since R25,
   proven in committed job-pgo.log line 6).
3. pgobytes25.txt -> pgobytes26.txt (3 sites: init + append + count).
4. watch-carry comment refresh to R25 outs: 6 SEP (mL9e OV +4.2,
   overlap 0.04) / tL5d SEP +8.4 margin 10.98 / L0 ~0 13th round /
   0-slower x16.
expect: build-pgo.log == R25 modulo abspaths; warn-grep 2;
PGO-IDENT 12/12 (pre-proven above).

## HOLD/FRESH forensics xcheck (matrix corpora, first-hand)

- method note: flex1 hold/fresh ran offsets 17/21 (valid runs, wrong
  corpora for baseline compare). this xcheck uses matrix corpora:
  hold = full seeds 4 offset 1000; fresh = full seeds 4 offset 2000.
- HOLD: 3008 cells / 3 ENC_DIFF / FAIL(rc1)/616.6s. findings.jsonl
  md5 28e88582 == committed r25matrix-hold-vsoracle EXACT.
- FRESH: 3008 cells / 8 ENC_DIFF / FAIL(rc1)/709.0s. findings.jsonl
  md5 c67cba34 == committed r25matrix-fresh-vsoracle EXACT.
- forensics baseline stable on tip (extends R24->R25 identical chain).
  NO R26 verdicts from flex (lane-owned).

## consumes

- LANE-R25-MATRIX (gates+PGO+bytes secs) + tmp/matrix-r25/pgo/ev
  (committed SUBMIT-CMD + build-pgo.log + job-pgo.log) +
  port/results/r25matrix-{hold,fresh}-vsoracle (committed) +
  DROP-r26-flex1-tipverify1 (offsets) + DROP-r26-flex5-v0s1
  (profdata-keying) + Q-r26-mL9-1 (read-only) + dispatch hb8.
