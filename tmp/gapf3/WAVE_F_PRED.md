# WAVE F predictions (committed pre-run; FINAL wave)

F1 L9-scan (3 cells): E09-near24 (d≥16: full-search ≥ probe); E09 on A9-L5
  layout (d>37: full-search helps short); E09-vs-E05 bytes on near24
  (differ: parse differs). P-F1: d_E09(near24) ∈ [16,24]; d_E09(L5) > 37;
  bytes differ.
F2 lazy-internals (2 lldb): encode-output write-site census x20 re-arm on
  near24 @E05 + @E09 (encoder loop inventory). P-F2: ≥2 sites each; site
  sets DIFFER (L9 extra search/write loop) — or same (shared writer).
F3 U4-otherP (2 lldb): src READ-site census x8 re-arm @E05 + @E00 (finder
  hash-lookup sites). P-F3: E05 ≥1 read site; E00 different/fewer (no
  finder reads). VOID-risk: read-watch unsupported → report + fallback.
F4 D00 (2 cells): 1B + empty @E05. P-F4: exact S2.7 bytes (7B / 1B ff).
F5 octet (2 cells): 8 L16-queries (one per mod-8 alignment) take+fullkill.
  P-F5: 8/8 take (Δd=8; no alignment effect).
F6 Q-grids (6 cells): Q1a-L7-dense40 take+kill (rate ∈ (28%,56%): monotone
  between L6/L9); Q1b-plus2rep take+kill (rep@+2 takes: Δ>20, d+0, t+1);
  Q2-L10-single (d-count: d=11 take); COLD-near24-reencode (byte-≡ c4).
F7 localizer (10 cells): L32-near-8q: take-all/kill-all/kill-1-out x8.
  Vector via Δ_i>2B ⟺ took. P-F7: MIXED ~5/8; NO parity pattern (both
  parities take); NO position trend (flat ~65% i.i.d. lottery).
  take-trigger (4 cells): L9-single+fillers @E00/E01/E05/E09 (d-count).
  P-trig: E00 d=10 (miss); E01/E05/E09 d=11 (take).
All bb MOK=1 term=1.
