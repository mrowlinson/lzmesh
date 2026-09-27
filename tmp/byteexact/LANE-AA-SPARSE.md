# LANE-AA-SPARSE (wave-AA sparse; branch lanes/aa-sparse; base 9e7903ab)

SCOPE: 3 SPARSE holdout cells (s17-n1025 e05+e09, s18-n256 e01). Alphabet e01
owned by aa-e01big. Scratch tmp/aa-sparse/. STYLE caveman.

## 0. SCORE (SHIP 1c6fc9b6; ALL GATES GREEN)

- n1025 e05+e09: FLIP (byte-IDENT). n256 e01: FLIP (byte-IDENT).
- FULL (seeds17 off0, 12784): 0 rows, NEW 0 vs verify-z merged-full.
- HOLDOUT (seeds4 off17, 3008): 4->1 NEW 0 (residue = alphabet e01,
  byte-identical, owned by aa-e01big). HEALED exactly my 3 cells.
- All-ENC (only ENC_DIFF buckets). Unit: s3padsim 11/0, roundtrip
  131/0, comp-rt 90/0, suite 0 fails. Build 0 warnings.
- Findings: tmp/aa-sparse/batt-ship/full + hold.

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

## 2. n256 FIX (shipped in lane)

- Div <=> tail pox within 2 of end + live pox in [6,245]; span boundary:
  tail-span<=9 terminator-fold (same), span==10 u37 NEW (same), span>=11
  u30 over-fire (div). Lead boundary P=5|6 = len-6 MX gate. Beds b8-b17.
- Oracle rule: MX finder newest-S-lcp>=6 -> NEW-match (S=firstpox-6
  const, len6 src-pox-limited) + d6 chain + term-d6. u30 rep0+d1 runs.
- keep=[198] alone: BOTH d7-shape (u38). Tail pox flips PORT (not oracle).
- wantprobe: div = u30 (tail) / u23 (near); same = u21/u38/u29.
- u37_emit DIRECT == ORACLE byte-exact on all div probes + n256 cell.
- Corpus-wide (all patterns, seeds 0-21): u30 fires on exactly 1 L1 cell
  (the div), 0 L1-true. L5/L9: same input rep0-true (37B, kept).
- FIX: u30_want declines at L1 (falls to u37). L5/L9 legs untouched.
- Pin: s3padsim +1 (e01 49B) + vector + manifest. FAIL-before outlen 37
  vs 49; PASS-after 11/11.
- Latent: 3/3 census u30-divs healed via u37. u23/u27 big-n-sparse divs
  REMAIN (non-corpus; need n-conditioned gates of their own; out of
  scope for this lane; noted for owning lanes).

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
