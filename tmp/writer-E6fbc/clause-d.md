CR-1222 gap07b9 port-lane tooling note. [INFERRED from CR-1221]
- predictor as-is 43/64: SCAFFOLD only. path: apply F1 (insert interiors) + F3 (H7*) + F4 (rep gate needs ladder) + F6 (real estimator); F5 skip critical unknown; F8 needs B2-lite.
- harness token/dsym parser (RAW toks+lens any size mode-aware cursor): KEEPABLE measurement tooling. resolves (lit,mlen,new/rep) + dist sb/low3 per take sans lane decode.
- B2-lite design: lane-index parse + dist suffix bits -> exact dists (unblocks F8 + q-small cells).
- shift-map battery design (F5): same R shifted 1..32 -> stride=periodic else content/coll; same content new offset -> content-skip=same delays vs occupancy=different.
- rep ladder design (F4): k=5..19 x dist {1,8} = 30 cells -> exact minrep + dist dependence.
- lazy traps design (H6 untested): LAZY2-style current-beats-next by 1..8 ladders -> p+1/p+2 margins.
- Part A verdict: OPEN tooling ground, no Part A counterpart.
