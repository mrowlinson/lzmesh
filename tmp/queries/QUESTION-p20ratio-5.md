# QUESTION-p20ratio-5 (E6 verdict: Air==host, re-derive owed; E1-ALLOC G4 provisioning note)

CELL: scratch-size rule (F6) + tiny-n floors (G4). All Air-measured, quiet box.
VERDICT E6 (B-SCRATCHSIZE): Air oracle top tier = 8728460 = host oracle EXACT
(all 4: 323468/1372044/1388428/8728460, dec 65536). Port sizes IDENTICAL
(323468/1372044/1388428/8728460, dec 65536). Vendor-rule (+16384) KILLED;
mapping theory stands.
NEED (behavior): re-derive F5 fixed-16KiB region at top tier on host-class
builds — folded, dropped, or mapped elsewhere? Byte-side closed form wanted:
predict exact top-tier clear bytes on Air build (testable via B-TABLECLEAR
port arm: port n=0 floor 4ns vs oracle 180ns — setup clean, E1 DEAD).
E1-ALLOC note (G4 methodology, no action unless contested): Air warm
reused-scratch floors are ns-scale (e09 n=0/1/22/1000 = 180/431/871/1905ns,
monotonic, NO inversion — host n=0> n=1000 inversion = noise), while
NULL-scratch-per-call gives e09 95/96/96us ~= G4 host 155us order. G4's
"fixed cost" = provisioning path (alloc/init), not warm per-call. Cite
accordingly; warm text cell compares reused-scratch only.
WALL: behavior-only; no reference-implementation internals asked.
