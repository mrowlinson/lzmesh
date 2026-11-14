# Battery lane — CLI contract + run instructions

## CLI contract (BOTH sides implement exactly this)

```
<cli> enc <selector-hex>    stdin: raw input bytes     stdout: encoded bytes
<cli> dec <selector-hex>    stdin: encoded bytes       stdout: decoded bytes
```

- `selector-hex`: e.g. `e05`. Lowercase hex, no `0x`.
- `dec` receives `DECODE_SIZE` env: expected output length + 1024 slack. Size destination buffer from it.
- Exit 0: success, stdout holds exactly the output bytes, nothing else.
- Exit 10: codec returned 0 (clean refusal). Stdout ignored.
- Any other exit / signal / stderr traceback: harness failure, counts as CRASH against that side.
- Deterministic: same input + selector → same bytes, every run.
- No stdout chatter. No network. No reads outside argv/stdin/env.

Oracle side: build `oracle_probe` from `oracle_probe.c` (`clang -O2 -o oracle_probe oracle_probe.c`).
`ORACLE_LIB` env selects Apple build under test. Default `/usr/lib/libcompression.dylib`.

Port side: each implementer lane ships `<lane>/port_cli` meeting the contract above, built from lane source via lane BUILD notes.

## Runs

```
python3 battery.py --selftest                                        # framework sanity, no codec
python3 battery.py --oracle ./oracle_probe --port lanes/impl-a/port_cli \
  --out lanes/battery/results/impl-a --tier smoke                     # fast gate
python3 battery.py --oracle ./oracle_probe --port lanes/impl-a/port_cli \
  --out lanes/battery/results/impl-a --tier full --selectors e00,e01,e05,e09
```

Second Apple build: same command with `ORACLE_LIB=<other build>`, separate `--out`. Verdict needs both (see VERDICT.md).

## Outputs (per --out dir)

- `findings.jsonl`: one row per divergence (bucket, check, input id, sizes, shas).
- `summary.json`: cell count, bucket histogram, seconds, verdict PASS/FAIL.
- `vectors/`: failing input bytes only (name: `<input>-<selector>.bin`). Apple/port outputs NOT stored (reproducible by re-run).

## Corpus

Tier smoke: 9 sizes × 2 patterns. Tier full: ~90 sizes (0–64 dense, 2^k±1, large to 256 KiB) × rotating patterns (run/period/alphabet/random/textlike/sparse), 77 seeds. Deterministic from seed; same seed → same bytes, any machine.

Tier large (XL, 1.0.1): 5 sizes (256 KiB, 512 KiB, 768 KiB, 1 MiB, 2 MiB) × 2 rotating patterns from a 13-shape wheel (6 legacy + krun/longrun/html/json/mixedseg/repnoise/prose), 10 inputs/seed. Corpus-only addition; smoke/full bytes untouched.

Tier webarchive (WA, E01 base64 class): 6 inputs/seed, binary-plist webarchives at ~200K/300K/500K/750K/1M/1.5M plist totals. Each: WebMainResource = HTML prose + one inline rnd→b64 blob (50K/75K/100K/150K/200K/300K random bytes via stdlib base64, the 50KB+ trigger) + 1–3 subresources (CSS-like text, PNG-like rng bytes). Deterministic from seed, stdlib only (plistlib/base64), no external files. Corpus-only addition; smoke/full/large bytes untouched. Run: `python3 battery.py --oracle ./oracle_probe --port ./port_cli --out <dir> --tier webarchive --seeds N --selectors e01,e05,e09`.

Tier webarchive-raw (WARAW, 1.0.3 RAW class): 7 inputs/seed. 6 bplist vectors: raw0 exact (~750K plist; WebSubresources FIRST + WebMainResource LAST in file order via sort_keys=False, no subframes; 4 random subs 88584/129696/192998/171405, JSON 10510+189, near-incompressible 256+50938 PNG-magic+rng, binary 2134, HTML main 102674 = style 55996 + 5 scripts incl ld+json + markup fill), raw1 scaled 0.5× (~375K), raw2 scaled 2× (~1.5M), raw3 HTML/main FIRST (else raw0 sizes), raw4 blob-count sweep (2/4/6/8 random blobs seed-picked, same ~582K budget), raw5 no-JSON. Plus html8m addendum: 8 MiB pure HTML/text mix (tags/CSS/JS/text, seeded rng) — guards the 10MB +140B regression class. HTML/CSS/JS synthesized hermetically from seeded rng (stdlib only); no system files. 8 seeds × 7 shapes × 4 selectors (e00,e01,e05,e09) = 224 cells (192 plist + 32 html8m). Corpus-only addition; smoke/full/large/webarchive bytes untouched. Run: `python3 battery.py --oracle ./oracle_probe --port ./port_cli --out <dir> --tier webarchive-raw --seeds 8 --selectors e00,e01,e05,e09`.

Size-bound gate `gate_waraw.py` (enc-only, byte diffs allowed): PASS iff EVERY cell satisfies port ≤ oracle×1.01 OR ≤ oracle+512B (e00 included; both-refused = SKIP; port-refused/crash/timeout = FAIL). Prints worst-5 table + summary JSON; `--out-rows <path>` dumps per-cell JSONL. Per-cell timeout default 120s (raised from battery 60s for the 1.5M/8MiB vectors). Run: `python3 gate_waraw.py --oracle ./oracle_probe --port ./port_cli --seeds 8 --selectors e00,e01,e05,e09`. Invariant mode (`--invariant`, port-only): each vector must satisfy port_whole ≤ sum(port 64KiB windows)×1.01; prints per-vector table. Baseline: stock port fails both (63/224 size-fails, 79/224 invariant viol); oracle itself violates the invariant on 16/224 (all raw1), so a fix-tip PASS bar is oracle parity (≤16, raw1-only), not strict 0.

F6 addition (full tier only, smoke unchanged): +33 inputs/seed. `*-singlepox`: the 8 E2-fixed cells (n27p12, n31p16-19, n33p18-19, n34p19, bg00/pox41) every seed. `*-sparsepos`: 25/seed rotating (n,pos,bg,pox) slice over n16-40 (bg 00/FF/42, pox 01/41/FF/7F). Legacy rotation bytes untouched (append-only, no rng consumed).

## Rules for battery operator

- Black-box only. Never read lane source. Execute CLIs, compare bytes.
- Never edit framework mid-campaign. Rerun whole tier after any harness change.
- Delete `tmp-selftest-*` dirs after selftest.
