# SUBMIT-PLAN r27-tL5d (Air commands; claim-poll EVERY submit)

## prescreen (prescreen remote; ONLY when tmp/CLAIM-air-slot.md ABSENT)

cd $NVME/wt-r27-r27-tL5d
export PATH="$HOME/.easy-ssh:$PATH"
easy-ssh push                                   # sync lane tree (r27tL5d/ + scripts)
easy-ssh --remote prescreen status              # no live job
easy-ssh --remote prescreen submit --mem 4G --cpus 2 "sh port/bench/air/r27tL5d/r27ab-pre.sh > prescreen-r27tL5d.log 2>&1"
easy-ssh --remote prescreen monitor             # stream; Ctrl+C detaches
easy-ssh --remote prescreen pull port/bench/air/r27tL5d/ab   # + prescreen-r27tL5d.log
# verify: ORACLE-GATE-24/24-PASS (cite sha256) + PINS-OK + PGO-IDENT 24/24 x2 +
#   cmp-stack-d1.txt (GO iff 0 slower + tL0d>=5 SEP) + drop-1 cmp
# clean remote scratch after pull. commit TSVs + log on lane branch (-f tmp/).

## gate (gate remote; ONLY with slot CLAIM held, AFTER matrix RELEASE)

# 1. claim: write tmp/CLAIM-air-slot.md (holder=r27-tL5d, scope gate n=35)
# 2. prescreen-GO confirmed + PRE-REG v1 still binding (no edits since db99cbf2)
easy-ssh push
easy-ssh submit "sh port/bench/air/r27tL5d/r27ab-gate.sh > gate-r27tL5d.log 2>&1"   # gate-timing uncapped
# monitor -> pull ab-gate/ -> falsifier (run-parity + drop-1 directional) -> verdict
# 3. laypad submit (same claim): r27ab-laypad.sh n=35; PASS = laystd 0 SEP + laypgo tL0d>=5
# 4. release slot via REPORT+RELEASE msgs + remove claim file

## bytes (batch remote; ONLY when slot ABSENT; non-timing, ~2.5h for d77 x2)

easy-ssh --remote batch submit --mem 4G --cpus 2 "sh port/bench/air/r27tL5d/r27ab-bytes.sh > bytes-r27tL5d.log 2>&1"
# pull bytes/ summaries; verdict: 8 tiers 0 NEW + smoke x2 1232/0 + units 0 FAIL x2 modes

## T2 burns (gated on memo FORMAL verdict table; prescreen remote, REPS=7)

# vehicle dec-t2sfx.c e3781a97 (UNBEDDED until FORMAL): bytes-first (12/12 +
# mutants + units identical), then stack A/B vs d1pgo. separate pre-reg addendum.
