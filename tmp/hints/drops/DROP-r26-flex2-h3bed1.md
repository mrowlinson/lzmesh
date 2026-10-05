# DROP-r26-flex2-h3bed1 (h3 decision beds CLOSED: 3 GATED deletes (yf/slim/arm2-L9) + 4 KILLs (arm1x24/arm2/arm3/seacutx8/arm3-L9); answers Q3-h3)

lane: r26-flex2 (helping r26-mL9) | base 3acc740e6. rig: guarded -D variants,
tip-vs-tree batteries (FULL17 12784 + HOLD/FRESH 3008 + d77 57904), local only.

## gated (bytes-proven, hunter needs Air prize-gate only)

- NOYF (S1-count yf++ delete): FULL17 12784/0 + HOLD 0 + FRESH 0 + d77 57904/0
  + units 47/47 + smoke/clismoke. S-SPLITSKIP counter never load-bearing.
- SLIM (factored sea predicates, no call changes): same full stack 0 NEW.
  ~6 branches/iter -> ~3, decision-identical by construction + battery-proven.
- NOARM2L9 (L9-scoped arm2 delete, `&& level != 9`): same full stack 0 NEW.
  arm2 (S+cn>M) never fires a load-bearing cut on L9 (d77-wide).

## killed (with proof)

- NOARM1 control: 24 ENC_DIFF (rig proven; corpus exercises arm1).
- NOARM2 global: 1 DIV (s04-n100000-alphabet e01). L1 needs arm2.
- NOARM3 global: 1 DIV (s12-n65536-alphabet e05). L5 needs arm3.
- NOSEACUT: 8 DIV (e01x4/e05x2/e09x2). twins load-bearing at ALL levels;
  even L9-scoped twin delete dead (e09 DIVs). no scoped variant.
- NOARM3L9: 5 e09 DIV d77 (s52-n100000 / s63-n262144 / s65-n65537 /
  s69-n262144 / s71-n65537, all alphabet, same-len diff-bytes). arm3 fires
  on L9 rarely (big-alpha only). FULL17-clean was seed-luck: d77 mandatory.

## Q3-h3 steer (for ANSWER-r26-mL9-1)

- stack order by bytes-proof: ARM2L9 + NOYF + SLIM compose (disjoint sites;
  hunter gates the union on Air). arm3/seacut/arm1: NO touch, ever.
- prize unknown (local box unusable for timing; memo priced each arm ~1-2%
  mass, h3_split 8.4% total). Track-A vehicle candidate if union prices >=+0.6.
- caveat: deletes are DELETION-class (PGO-shape risk per collision rule);
  prescreen must be PGO-stack, per S42 runscan-isolation precedent.

## bank

- branch lanes/r26-flex2: tmp/byteexact/LANE-R26-FLEX2.md + tmp/r26flex2/
  bed-h3.patch (136 lines, all 8 -D guards; tree == base pin 3fec8aa3) +
  port/results/r26flex2-*/ (summaries + findings per variant/tier).
- reproducibility: apply patch, `make BUILDDIR=... CFLAGS='... -DR26H3_<V>'`,
  battery.py tip-vs-tree per LANE sec1 corpus map.

## consumes

- DROP-r25-memo-h3micro1 (fire table) + DROP-r26-memo-h3probe1 (hunter-owned
  pointer) + QUESTION-r26-mL9-1 Q3 + DROP-r26-mL9-prereg1/rsvoid1 (Track A) +
  LANE-R25-ML9 sec5 + S42.
