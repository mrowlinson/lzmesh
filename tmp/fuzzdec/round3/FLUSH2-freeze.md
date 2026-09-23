# R3 FLUSH2 — merge confirm + rebuild + freeze + MTF preview

- Merge: MERGE-M15 Round-5 (DECISIONS.md L301-326) — dec-u6i MTF dedup
  (new lz_u3_recents_rep, sel<=3 rep site) + u6j D-B7 scratch ceiling +
  enc-u14 no-op. Lane mtimes dec 06:02 / enc 05:59.
- Rebuild: `make -B port_cli` clean, zero warnings, 06:05.
  port_cli.frozen sha256 e27a08c493ff9393b0d48a1faf444aa7d600e7af382febe8db0e89ca96936d78
  (differs from R2 e362a6d8 — expected).
- Oracle: FRESH clang build (b17dd4b2) differs from R2 bytes; to isolate the
  port delta, R3 oracle = bit-copy of R2 frozen oracle 5bd4fef5 (in-lane).
  Oracle constant across R2->R3 by construction.
- Smoke: enc e05 "test" -> 10 bytes both sides (matches R1/R2).
- MTF preview: R2 61 now-DIFF valid rows redriven vs frozen R3 pair:
  61/61 both-ok-equal, 0 still-DIFF, 0 asym. DIFF61 prediction CONFIRMED.
- Next: 8-shard campaign, decfuzz_r3.py (md5-identical to R2), same pools/seeds.
