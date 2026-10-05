# DROP-d28-volume-probes (per-site costs + stage-B + probes/take)

SRC: dirty28-volume, host oracle 27.0.1, e09, structural fit 24 beds.
Per-site (ns): probe-reads (3hash+3read+tags+3direct) 8.9; backfill
0.71/B; rep-take 27; skip-take 44 (=probe 9 + ext42 30 + take 5);
duel-take 59 (=skip-equiv + stages 17.5); hash-extend 0.7/B (+-0.5,
noisy); run 0.07/B; emit 0.56/B-out; clear 16us/2MB, 76us/8MB warm.
StageB-full minus stageB-peek = 16.2ns (e05/e09 byte-IDENTICAL on
plant38 3/3 densities incl fnv; constrained delta-fit, resmax 5.8us).
e09 probe cache penalty vs e05 = +4.2ns/probe (8MB vs 1MB tables);
backfill level-invariant (delta ~0).
Probes/take (sim, skip-rule): rand n/a (0 takes); plant42 6/54/151
(d1/d2/d4); plant38 6/50/139; ext ~300; killu-rep 2.0; text ~8-15,
alpha16 ~1-1.5 (bounded inference, stated assumptions).
