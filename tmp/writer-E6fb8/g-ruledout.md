CR-1197 gap07b8 ruled-out. [INFERRED from CR-1191..CR-1195]
||- ruled-out multi-H-decode-mismatch (38/38-OK + 12/12-replay-byte-exact).
||- ruled-out E01-hash-step-dependence (4-pairs tok-sha-identical + b0-prefix-stable).
||- ruled-out 21|22-gate-level-dependence (E01==E05-gate).
||- ruled-out monotone E01<E05<E09 ladder (E05==E09-text; E01-wins-noise).
||- ruled-out 53K/blk-text steady-state (text ~780K/blk; 53K random-only).
||- ruled-out E00-flip-at-106/186 text-s1 (F=121-exact).
||- ruled-out rem<=39-merge-rule E00-leg (all-R nblk=4 RAW-tail).
||- ruled-out S5.6.b-pad-zero E01+ (nonzero-deterministic; E00-zero-only).
||- ruled-out final-only-term-2 (non-final-c0) + bitstream-requires-H (3+-sans-H-instances).
||- ruled-out seg-aligned-splits (budget-driven seg-blind) + seed1-text-representative (pure-83B-periodic tc=1).
