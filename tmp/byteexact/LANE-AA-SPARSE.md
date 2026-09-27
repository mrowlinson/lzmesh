# LANE-AA-SPARSE (wave-AA sparse; branch lanes/aa-sparse; base 9e7903ab)

SCOPE: 3 SPARSE holdout cells (s17-n1025 e05+e09, s18-n256 e01). Alphabet e01
owned by aa-e01big. Scratch tmp/aa-sparse/. STYLE caveman.

## 0. SCORE (so far)

- n1025 e05+e09: FLIP (byte-IDENT vs oracle). Fix + pins committed.
- n256 e01: ROOTED to dispatch (u30/u23 shadow u37; u37 == oracle 3/3).
  Discriminant bedding in progress.
- Gates pending: FULL NEW 0 + holdout NEW 0 + unit green + all-ENC.

## 1. n1025 FIX (shipped in lane)

- Takes IDENT 16/16; 1B diff = lane0 pad (off70: o=01 p=00; kk=7, lastL=2,
  n1=8, bitc0=73, V1-abstain s3_ok=fe).
- V-OR falsified on lane0: S2@8 verifies 8/8 data but predicts pad 03
  (true 01); S2@7/6 data-fail. Rule-based fallback gap.
- Census 76 sparse cells: lane0 pad bit0=1 in 100% kk>0; lastL=2+kk=7
  2/2 TRUE=01 (holdout + s07 twin), 0 contra.
- Rule (both GEN fallback sites, razor-mirror): suf==0 && !pad0 &&
  lastL==2 && kk==7 -> fld|=1. kk==7 only (no kk=6 evidence).
- Pins: test_s3_padsim.c +2 (e05+e09, inline want) + vector
  aa-s17n1025-e05-in.bin + manifest. FAIL-before 8/10 (byte70), PASS-after
  10/10. Build 0 warnings.
- OPEN non-corpus: s10-like pad 41 (bit6); s05/s07 V1-covered lane0 wrong
  pads (00/60 vs 01). Battery green now -> out of scope.

## 2. n256 ROOT (bedded, fix pending)

- Div <=> tail pox within 2 of end (253/254/255) + first pox in [6,249];
  near div gap 1-3. Minimal 2-pox [198,255]. Beds b8-b11.
- Oracle: immediate NEW-match S=firstpox-6 const (youngest S lcp>=6,
  len6 src-pox-limited) + d6 chain + term-d6. Port: lit + d1-run + term-d1.
- keep=[198] alone: BOTH d7-shape (u38 fires). Tail pox flips PORT.
- wantprobe: div cells u30=1 (tail) / u23=1 (near); same cells u21=1.
- u37_emit DIRECT == ORACLE byte-exact 3/3 div probes.
- FIX DIR: re-gate u30/u23 decline -> u37. NEED: u30/u23 raison envelopes
  + oracle rep0-vs-NEW boundary sweep.

## 3. MAILBOX

- Filed Q-aa-sparse-1 (lane0-pad + sparse-finder) + Q-aa-sparse-2
  (u30/u23-vs-GEN + lane0 followups). Quota 2/2.
- Consumed: none yet (answers/ re-checked; no aa-sparse answers).
- PARTIAL-aa-sparse.md filed (hour 2).

## 4. REPRO

- make -C tmp/wt-aa-sparse/port port_cli (0 warnings)
- python3 tmp/aa-sparse/repro.py # 3-cell repro + diffmap
- python3 tmp/aa-sparse/b1_takes.py # takes census
- python3 tmp/aa-sparse/b6_census.py # 76-cell pad census
- python3 tmp/aa-sparse/b10_poxsub.py # pox-subset bisection
- python3 tmp/aa-sparse/b11_bound.py # flip-boundary map
- tmp/aa-sparse/wantprobe <in> 1 # shape dispatch
- tmp/aa-sparse/u37probe <in> <out> 1 # GEN direct
- battery: port/tests/battery/battery.py --oracle tmp/portrepo/oracle_probe
  --port tmp/wt-aa-sparse/port/port_cli --out <dir> --seeds 17
  --seed-offset 0 --selectors e00,e01,e05,e09 --tier full
- holdout: same --seeds 4 --seed-offset 17
