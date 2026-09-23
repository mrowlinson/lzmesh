# ROUND4-FLUSH4 — corpus + cross-check + EXP counts (07:12 EDT)

179 cells (165 R3-verbatim + 14 new: 7 M12 + 7 U15). port_COMP=130, nondet=0, 0 crashes.
- Self-roundtrip COMP: 128/130 (misses = run62881-e00 + run65535-e00, both M12 fail-closed exit-10 self + oracle legs, zero bytes). RAW 45/45. R3-subset: 117/118 (was 116/117, +1 g4neg flip).
- oracle_dec(port): 173/179 (misses = 4x n=0 framing artifact + 2 M12). R3-subset 160 (same).
- port_dec(oracle): 175/179 (misses = 4x n=0 ONLY — port decodes every oracle byte incl all 135 oracle-COMP). R3-subset 161 (same).
- byte_ident: 162/179; R3-subset 159 (same, +3 new = gen62881 27B ident).
- U15: 8 flips (g4neg + 7 new) ALL COMP self PASS + oracle-accepts, 1-2B style deltas (28v29, 32v33, 28v26, 30v28). N35 pin untouched (p2 sweeps still ident).
- EXP legit: 32/32 cap sweeps ident + prefix True (caps 511/512/513/1536/full/slack, port- + oracle-sourced). Giant-ds (ds-only mutant): cap512 port-0 vs oracle-512B-prefix DIVERGE (port fail-closed), cap1536 both refuse. No over-emit anywhere (max = min(cap,ds)).

Next: COMP-VERIFY-R4.md (R3→R4 delta).
