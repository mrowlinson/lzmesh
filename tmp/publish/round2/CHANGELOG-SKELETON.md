# CHANGELOG-SKELETON.md — merge history M1–M36 (one line each)

> SKELETON — lives in `tmp/publish/round2/`, not in the port repo.
> One line per merge from DECISIONS.md: what merged + gate verdict.
> No prose. Rounds all dated 2026-09-17. Verdicts cite unit PASS/FAIL,
> selftest, smoke, and merge-observed oracle legs where the merge ran them.

- M1 Level dispatch dual-accept (full-form + bare) — merged; broke nothing yet (reverted M14).
- M2 Dec == impldec lane byte-exact; enc == implenc except M1 hunks — merged, diff re-verified.
- M3 Gates green: `make all` zero warnings; unit 112/0/8; smoke raw-only buckets (ENC_DIFF 231 + DEC_ZERO_ASYM 231), zero corruption — PASS-as-spec-gap-state.
- M4 Spec gaps recorded (enc always-RAW, dec COMP fail-closed), no fix attempted — lane-owned.
- M5 Enc-u9 run-COMP wiring merged (sel-fix + run gate + emit seam) — merged, M1-only diff.
- M6 Unit 103/12/5 (one-sided run-COMP vs fail-closed dec, lane-owned); smoke buckets M3-identical — merged.
- M7 Oracle-cell finding: run22/e05 1-byte tok delta (0x47 vs 0x07), U7-LIT0 lit map pinned — lane-owned.
- M8 Round-2 close: enc M1-only, dec identical, build clean, selftest OK, smoke M3-identical — closed, no commits.
- M9 Dec-u6b (D-B4/B5/B2/B1-RAW/REPEAT) wholesale + enc-u11 token-lit fix (0x47→0x07) — merged, M1-only enc diff.
- M10 Unit 115/0/5 exit 0; smoke PASS 1232/0; run-COMP byte-identical n=21..4096 e05, both legs exact — PASS.
- M11 Dec D-B3 suffix pass + enc-u10 L0 run COMP; unit 116/0/4; smoke PASS; L0 sweep ident n=21..16384 — PASS.
- M12 L0-62881 finding (port L0 n≥62881 refused both sides; 62880 cap vs 65535) — lane-owned, no merge fix.
- M13 Dec-Huffman u6h (~290 lines) wholesale; unit 116/0/4; smoke PASS; 8/8 oracle COMP byte-exact; ASan zero — PASS.
- M14 M1 REVERTED (R-E-B1 SPEC-WINS): full-form-only boundary; header + CLI + unit re-pinned; unit 127/0/4; smoke PASS — PASS.
- M15 Dec-u6i MTF + dec-u6j D-B7 + enc-u14 E-B4 (zero-behavior); unit 127/0/4; smoke PASS; MTF V1/V2 byte-exact — PASS.
- M16 Enc-u12 SHAPE-P (p-periodic 2..8) + dec-u6l ZA-fetch leniency; unit 127/0/4; smoke PASS; altAB/p7 byte-ident — PASS.
- M17 Dec-u6k EXP/REV guards + CLI cap min(walk,env); unit 318/0; smoke PASS; P0 proof port==oracle 1536B ident — PASS. Enc-u16 REFUSED (compverify refutation, emit-side defect).
- M18 Enc-u16 M12 multi-block + enc-u15 SHAPE-P-LONG merged per order; unit 318/0; smoke PASS; M12 refusal REPRODUCED (stays open) — merged-with-known-defect.
- M19 Enc-u17 M12 later-block fix; unit 377/0 (L0cap XFAIL→PASS); smoke PASS; M12 3-leg proof POSITIVE — M12 CLOSED as roundtrip.
- M20 CLI-cap env-when-set (R4 TRUNC-1024 + REV-1024 P0 fix); unit 377/0; smoke PASS; R4R1/R4R2 identical, R4R3/R4R4 both-refused — PASS.
- M21 Enc-u18 SHAPE-P-SUF (p9..32) + dec-u6p lenbytes/mc+2 split; unit 474/0; smoke PASS; 72/72 COMP self+oracle-accepts, 71/72 ident — PASS.
- M22 Enc-u19 SHAPE-R + enc-u20 E2a budget-split; unit 569/4 (m19-m12 stale pins, oracle-refuted); smoke PASS; SHAPE-R 52/52 + o53/o79 IDENT — merged, pins test-owned.
- M23 Dec-u6r #53 match-wrap FAIL; unit 636/6 (4 stale + 2 by-design flips); smoke PASS; #53 proof 7/7 — merged, pins test-owned.
- M24 Dec-u6q P1-mech + enc-u22 E2a-remainder; unit 649/5 (sliver pins by design); smoke PASS; 5/5 + 9/9 probes — merged, pins test-owned.
- M25 Enc-u21 SHAPE-R12; unit 691/0 GREEN (first 0-FAIL since M20); smoke PASS; 21/21 proof, U21-LIT2 CONFIRMED — PASS.
- M26 Enc-u23 SHAPE-R12B (surgical, u24-nonfinal excluded); unit 721/3 (veto pins by design); smoke PASS; 21/21 proof, lit3 verified — merged, pins test-owned.
- M27 Enc-u24 TOKREPEAT + enc-u26 E2c veto (racer caught, reverted, re-applied verbatim); unit 760/4 (E2c pins by design); smoke PASS; 21/21 IDENT — merged, pins test-owned.
- M28 Enc-u25 E2b-TERM REFUSED+reverted (35B self+oracle refused; oracle 32B PIN filed); re-gate 810/0; COMP-R12 24/24 revert-confirmed — REFUSED per M17 precedent.
- M29 Enc-u28 E2b rework to oracle-32B; unit 807/3 (F5 pins by design); smoke PASS; 145/145 E2b CLOSED oracle-identical — merged, pins test-owned.
- M30 Enc-u27 SHAPE-R12CD; unit 827/3 (veto pins by design); smoke PASS; 163/163 R12CD live oracle-identical — merged, pins test-owned.
- M31 Dec-u6v P1 Q1+Q2 REFUSED+reverted (B1 misfire on oracle-accepted o79 multi-block); re-gate 869/0; enc-u29 held non-final — REFUSED per M17/M28 precedent.
- M32 Enc-u29 SHAPE-R-TRAIL (enc-only, dec held); unit 888/0; smoke PASS; 202/202 proof, R1/R2 byte-ident — PASS.
- M33 Dec-u6w B1-narrow (dec-only, c19 racer reverted, u30 held); unit 933/0 EXACT baseline; smoke PASS; 20/20 proof incl o79 re-close — PASS.
- M34 Enc-u30 SHAPE-R-TC1 (enc-only, c19 held no-verdict, u31 zero bytes); unit 933/0 EXACT; smoke PASS; 279/279 proof, R1/R2 re-measured — PASS.
- M35 Enc-u32 SHAPE-R-TC2 + dec-c19 B2-accept leg; unit 925/8 (intended flips, oracle-CONFIRMED code, pins stale M23/M30-class); smoke PASS; 178/178 proof — merged, pins test-owned.
- M36 Dec-u6x R10-P0 refine (H1/HUNK-A/F9c/H2/HUNK-B + M23 line; enc untouched, packer-racer excluded); unit 933/0 EXACT; selftest OK; smoke PASS; T5 load-bearing 47/47 + 8/8 + 6/6 + 43/43 on merged binary — P0 CLOSED in-tree (verified-close rides R11).
