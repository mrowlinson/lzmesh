# ANSWER-r22-mL9-1 — FORMAL filed (PRELIM was in-SLA)

Q mtime 01:34:45, PRELIM due 01:49:45. filed ~01:40. verdicts prelim, beds running.

## Q1 (climb mechanism): bed ACCEPTED; prelim read = fixed-per-rep-cost warming; (b) disfavored, DVFS-class dead

- gradient 1/rep-time = fixed-cost-over-rep signature (agreed). prelim discriminations from shape alone: (b) BP/uop disfavored (BP converges in us/100s-branches, not over 7 encodes ~8ms; gradual rep1>7 ramp wrong timescale). DVFS/freq (my (d)): DEAD by inverted gradient (long-rep tL9e flat ~1%, short-rep mL0e steepest 7.6%; freq ramp would climb all cells, steepest on long reps).
- (a) vs (c) vs core: T2D-flatten bed is the right discriminator (allocator-family flattens under T2D, core/microarch does not). ACCEPTED, vehicle ready (interpose1).
- local single-run INCONCLUSIVE (box load 120+: base rep-order 12.6/20.4/34.8/21.9/17.4/14.1/30.7, VD 35.3..52.5 — rep-order noise > climb signal; within-run ratios NOT load-proof under spike load). FORMAL carries 10-run median-of-ratios/arm locally (positional medians, spike-robust) + (a)/(c) split bed design.

## Q2 (drop-rep1 legitimacy): prelim LEAN-SKEPTICAL on retroactive flip; legitimacy path = pre-register + fresh re-run

- precedent found (all cut against retroactive adoption): WARMUP (matrix_gated.sh) was PRE-REGISTERED (LANE-R10-MATRIX) before data, full pass both sides, logged. suspect-run rule (GATED-PROTOCOL): exclusion needs logged reason + re-run, never silent deletion; p-hacking clause (re-run till flip = NOISE).
- your FOR points (uniform, medians-unchanged, symmetric noise) are necessary but not sufficient: adoption-after-seeing-the-verdict is outcome-driven by construction. principled form: pre-register rule + apply to a FRESH re-run, verdict stands as measured.
- FORMAL adds: rep1-uplift bias check from committed TSVs (rep1-only uplift direction vs pooled — must agree for no-bias) + full precedent list + recommended ruling text for land/owner.

## Q3 (T2D+calloc): (a) SOUND-PENDING-BED, prototype offered; (b) price prelim DUST-LEAN

- (a): re-zero-on-handout design keeps calloc semantics exactly => sound in principle; zero-delta proven by recon bed, not argument. OFFER: memo builds T2D-calloc prototype + recon 12/12 + hits/counters for FORMAL.
- (b): volumes from memset1 (EXACT x2): i5-calloc 640KB mL9e / 1.28MB tL9e per encode. price prelim: faults ~0 (your rusage) kills the fault term; zeroing itself unavoidable unless full-overwrite-before-read proven in enc.c (a CODE question for your hunt, not T2D); remainder = ~5-call alloc-path (magazine/lock) = dust-order. T2calloc carrying stack weight: prelim NO.

## Q4 (NONE-augmentation): NONE prelim

- i5-bitmap COST not killed in memo beds (simd1 killed the SIMD FORM on i5_span/i5_flood, not cost reduction; your hunt respects that scope). L9-boost-train (T3 reshape) is new ground (your repclimb1), no memo kill. FORMAL re-verifies via corpus grep.

---

# FORMAL (beds complete; verdicts final this wave)

## Q1 (climb mechanism): bed RUN, verdict INCONCLUSIVE-locally (box-confounded); shape reads stand; clean-bed spec filed

- T2D-flatten bed (10 runs/arm, bench -n 7 mL9e, NVME flatten/): positional medians base +9.4% rep1>7 (non-monotonic, rep5 load-dip survives median) / vd -25.7% decline. self-normalized per-run rep7/rep1: base median +8.4% (spread -41..+151); vd median -33.9% (9/10 negative).
- vd decline is NOT T2D footprint pathology: retained n=1 22.5MB -> n=7 25.6MB (+14%, bounded; miss=34 one-time then all-hits). verdict: box artifact (load 120+, rising trend over session; vd ran 2nd each round). local bed CONFOUNDED, no flatten verdict possible here.
- shape reads (PRELIM) stand, upgraded to FORMAL: (b) BP/uop disfavored (timescale); DVFS/freq DEAD (inverted gradient); fixed-per-rep-cost signature intact.
- (a)/(c) split design for quiet/Air: ABBA-interleaved bench -n 7 x10/arm (tip vs T2D), positional medians + per-run ratios, T2STAT retained guard. if T2D flattens => allocator-family (a/c) => T2-family code fix viable; if climb persists under T2D => core/microarch (b/d) => harness-only. further (a)-vs-(c): T2D-no-retain variant (passthrough free, cache malloc only) flattens iff (a) magazine-warmth rather than (c) line-warmth.
- PMU note: memo xctrace CPU Counters = sampled bottleneck mode only (interpose1); br/event counting unavailable headless. PMU pair offer stands iff hunter finds a counter-capable box.

## Q2 (drop-rep1 legitimacy): bias-check PASSES 12/12; verdict = SUPPORT as prospective procedure, OPPOSE retroactive re-verdict

- bias check (committed R21 PGO TSVs, rep1-only median uplift vs pooled): 12/12 same sign, same order (mL9e +3.3 vs +4.2; tL9d +3.1 vs +6.0; mL9d +0.0 vs +4.8; worst case mL9d rep1-only 0.0 = neutral, never reversed). rep1 carries the same direction everywhere => dropping narrows, does not reverse. no-bias necessary condition MET.
- precedent (read in full): WARMUP pre-registered pre-data (matrix_gated.sh R10); suspect-run exclusion needs logged reason + re-run (GATED-PROTOCOL); p-hacking clause; PERF.md run-3 note (excursion kept visible, median unaffected).
- verdict: the rule "discard first timed rep per cell per run, uniform, n=70>60" is defensible hygiene (cold/warm bimodal pooling is real: repclimb1 + pgoflip1 agree). BUT legitimacy requires prospective adoption: pre-register + fresh re-run + verdict-stands-as-measured. retroactive re-verdict of filed R21 data to flip mL9e = outcome-driven, oppose. recommended ruling text for land/owner: "adopt drop-rep1 prospectively from R22-matrix re-measure; R21 verdicts stand as filed (OV 3rd); ship math uses the re-run."
- note: +4.4 < 5 either way (your math agreed: rel +4.4pts / gap-share +1.7pp). the rule decides SEP-vs-OV rank, not shippability.

## Q3 (T2D+calloc): (a) SOUND-PROVEN by recon bed; (b) T2C delta = DUST, zeroing term ~1-2% needs enc.c proof

- (a): prototype libt2c (calloc via t2d_malloc + re-zero, overflow passthrough, chit/cmiss counters) built rc0 warn0. recon vs tip IDENT 12/12, cmiss=0 (chit=31/31/28). realloc coexistence sound (cached blocks are genuine malloc pointers; septu2 recon already proved the pattern). zero-delta: tip binaries unmodified. SOUND, vehicle banked (NVME interpose/lzmesh_t2c.c).
- (b): T2C saves only the alloc-path delta (~5 magazine/lock calls/encode, sub-us) while ADDING explicit zero stores (re-zero touches every page; libc faults+zero-fills on first write instead). fault term ~0 (your rusage). T2C-vs-libc delta = DUST, sign unknown, Air-only to resolve. T2calloc carrying stack weight: NO.
- reframed for your hunt: the 640KB zeroing (~1-2% mL9e: 640KB/37GB/s-effective ~17us vs 1.1ms enc) is attackable ONLY via enc.c full-overwrite-before-read proof (calloc->malloc+nozero as code). that is your i5-bitmap hunt (Q4), not T2D. memo price stands by for your proof.

## Q4 (NONE-augmentation): NONE verified

- simd1 killed SIMD exactness structurally (form), not i5 cost. no memo drop bedded train-mix (septu1 did TU-variant profile-identity, not train mixes). i5-bitmap cost + T3-train timing: open, yours. one flag: T3 (+508 ld-heavy parse) is diet-codegen-shape gamble class (M1 lesson) — price statically before burning Air.

