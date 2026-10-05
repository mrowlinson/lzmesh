# NOTE laypgo drop-1 recompute (remote cmp-laypgo-drop1.txt clobbered by script pipe bug; recomputed locally from pulled TSVs)

cmd: python3 bench/droprep1.py ab-laypgo/bbase D/bbase && droprep1 bnew D/bnew && cmp.py D/bbase D/bnew
result: 7 SEPARATED (tL1e +10.1 / tL5e +4.5 / tL9e +3.7 / tL5d +5.7 / tL9d +6.8 / mL1e +4.4 / mL5e +5.0, n=30/30, ALL opt-faster), 17 OVERLAP, 0 slower.
directional agree with primary (4 ENC SEP). no tL0d (PGO-marginal on L0d ~0, consistent with code-driven prize).
derived from committed primary TSVs (reproducible); d1local TSVs not committed.
