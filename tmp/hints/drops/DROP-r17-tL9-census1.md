# DROP-r17-tL9-census1 (rep-alias/n2/J4 census + L1D PMU + STACK1 staged)

lane: r17-tL9 | tip c5ed7082 | text-256k e09 per-rep (bytes EXACT md5 823aa981).

## census C1 (counters-only variant, warn 0)
- rep3=32613: al01=12 al02=12 al12=27 (alias 0.1% => DEDUPE DEAD).
- n2=26589 n2hit=336 (1.3%): n2len2=246 n2len3p=90. D14 saves 246 extends
  (~0.02% => D14 KILLED, not stacked).
- j4=297 (0.9% gate pass!): bx0=296 bx1=0 bx2=1. backext ~never runs
  (litrun==0 after takes) => D12 KILLED (~0 on flagship).
- D13 m1hoist KILLED earlier (0 outline bl; callee inlined).

## L1D PMU (xctrace CPU Counters l1d.json, -n 200, recon EXACT 200/200)
- ld_uop 11.0M / st_uop 7.3M per rep (enc+dec); ld-miss 268k (2.4%),
  st-miss 1.41M (19%, store-buffer-hidden); ~8.2 ld-miss/query.
- reads: random big[] (1MB >> L1) queries miss L1, hit L2 (~12c).
  prefetch lead: hide ~1 miss/peek => D15a (peek-h1 prfm, hint-only).

## STACK1 = D11 sc-guard + D15a peek-prefetch (md5 634dea33)
- exact: sc-guard (score arms dead under m4+sbduel defaults; knob-off
  identical), prfm (hint-only).
- -S gate PASS: exactly 1 prfm emitted; sc-guard restructure (not noise).
- bytes: FULL 12784/0 + knoboff(m4/sbduel/u8 off) 12784/0 + HOLD 3008/0 +
  FRESH 3008/0 (units/smoke/d77 running).
- Air: r17ab.sh staged (WT port/bench/air/r17tL9/, pins c5ed7082/634dea33);
  CLAIM-POLL sent to dispatch; idle-check + CONFIRM pending.

## live stack expectation ~2-2.5% (below 5 bar); flood theorem (memo FORMAL
~2h, h1-skip first per PRELIM) is the >=5 path.

## consumes
- DROP-r17-tL9-drill1 (own; drill ranks).
- ANSWER-r17-tL9-1 PRELIM (memo; h1-skip first, FORMAL ~2h).
- tmp/p22pmu/opts+l1d.json + run_matrix.sh pattern (PMU invocation).
