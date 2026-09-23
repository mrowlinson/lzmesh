
## 3. WATCH-29: 29/29 ACCEPT on DUT (assert holds)

All 29 R7R1 pins ACCEPT on DUT (rc0, 50–100B, lens == pin n-numbers),
byte-identical to M38 host (H4-concordance). M35 host refuses 29/29.
Oracle-accepts per task brief; H4 restores accept on silicon.

## 4. Verdict + one-tree-behind note + findings

VERDICT: DUT==M38 — IDENT 179/179, DIF 0, classes none. All legs on
primary UDID 7AF381E4 (spare unused, zero transport fallbacks); rc in
{0,10} every leg; stderr silent all 358 sides (179 DUT + 179 host).

One-tree-behind note: R3 DUT ran M35 (one tree behind lane M36). R4 CLOSES
the gap — DUT runner rebuilt at M38 (`sim_m38`, Makefile.ios sim-arm64
flags, zero warnings, ad-hoc signed), host at M38: this comparison is
M38-vs-M38 on silicon, NOT M35-vs-M38. M35-vs-M38 drift measured on host
(§1) = H4 WATCH-29 only; enc verbatim unchanged since M35 (`c605ad41…`).
R3 DUT ran the same iOS 26.5 sim/UDID; Pal-vs-Msh rename-only per CR-165
assumed — zero platform-behavior deviation observed (DUT==host byte-exact
on all 179), so no PAL FINDING.

FINDING 1 (c19, mechanism): M35 CLI REFUSES over-long OL pins (OL01 rc10
on R3 host_cli; OL 18/18 refuse on both M35+M38 CLI). The c19 fail-open
ACCEPT predicted by IOS-PINSET-R1 Task 3 does NOT fire on the CLI path
(walk-sized cap). OL DUT==M38 IDENT follows from this. R3 §2's
shape-absence rationale stands; the fail-open mechanism needs the rig
path (or never fired) — merge-lane question, out of wall.

FINDING 2 (cap-sensitivity, path): u=18 CC pair (c042/c043) verdict flips
with decode cap — M38 direct-decode refuses @70000 (== M36 rig) but
accepts @walk (CLI). Both M35+M38 CLIs accept (31B pair-identical), so
NOT version drift; 143-pin census proves u=18 the unique cap-sensitive
pair. Absolute pins herein are CLI-path (walk-cap) pins; rig-path
comparisons must exempt or re-cap c042/c043.

Gaps (not verdict-blockers): (a) no physical-device run (none attached;
sim-DUT per R1–R3 precedent); (b) u32-fire still unconfirmed on ENC
inputs (carried gap); (c) M36 rig itself out-of-wall — M36 side of
FINDING 2 rests on the IOS-PINSET-R1 table, not a redrive; (d) one void
leg-batch during the run (r19 `r018` zero-pad typo, 26 legs) — caught by
scoring, fixed, re-run on all three columns, final TSVs clean.

Artifacts (this dir): IOS-R4.md, summary.md, legs/*.got + *.err (1074 =
179 legs × 3 columns × 2 streams), work/host_m38.tsv + host_m35.tsv +
dut.all.tsv (scores), work/run_r4.sh, work/score_r4.py,
work/gen_table.py, work/cap_probe(.c) (cap census), work/{host,sim}_m38.
