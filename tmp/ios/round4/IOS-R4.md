# IOS-R4.md — absolute pins on silicon (M38 DUT run)

Date: 2026-09-17. Lane: ios-runner round4 (BIG). No src edits, no commits,
no oracle contact. Status: FINAL — 179/179 DUT legs, DUT==M38 IDENT 179/179.

## 0. DUT + freeze

- DUT: booted sim iPhone 17 Pro `7AF381E4-27D1-4E84-9F12-4B57C438E66C`,
  iOS 26.5 (== R3 DUT UDID). Spare `BE1547E8…` (17 Pro Max, 26.5) held,
  unused unless a leg records `(trans)` fallback. All legs so far: primary.
- DUT runner: `work/sim_m38` — fresh M38 build TODAY:
  `xcrun --sdk iphonesimulator clang -target arm64-apple-ios7.0-simulator
  -O2 -std=c11 -Wall -Wextra` (Makefile.ios sim-arm64 flags), zero warnings,
  ad-hoc signed. Spawn: `xcrun simctl spawn $UDID $SIM dec|enc e05 < pin`.
- M38 freeze (portrepo src TODAY): dec `549d27ab…` (H4), enc `c605ad41…`
  (== M35 pin verbatim, no enc change), cli `c1d663cb…` (== M21–M34),
  header `c5f46459…` (== M21–M34).
- Host column: `work/host_m38` (same sources/flags, macOS cc), zero warnings.
- Reference column: R3 `host_cli` (M35) — existing runner, read-only.
- Vectors: `vec-iosr1/` verbatim; MANIFEST-IOSR1 264/264 OK before run.
- CLI contract (port_cli.c): exit 0 = accept (bytes on stdout), 10 = refuse.
  sel `e05` = 0xE05 (dec ignores value, argv-checked only). stderr silent always.

## 1. Host column (M38 redrive TODAY, 179/179)

179/179 legs redrove on host_m38 (161 dec e05 + 18 enc raw×sel).
M35-vs-M38 drift on host: EXACTLY 29 legs — the WATCH set, all
refuse(rc10/0B) → accept(rc0, 50–100B, lens match pin n-numbers).
All other 150 legs M35==M38 byte-exact: OL 18/18 refuse both, CC 64/64
exact both (accepts u=2,3,4,u=18 @31B pair-identical + replicas),
R19 32/32 exact both (accepts u=18,19,20 @45B pair-identical + replicas),
ENC-dec 18/18 roundtrip-exact both, ENC-enc 18/18 golden-exact both
(e-flip sha `e6eeb6dd…` == table E; all 6 inputs sel-identical x3).
Vs M36-expected (IOS-PINSET-R1): 29 WATCH = H4 drift (predicted);
u=18 CC pair (c042/c043) = CAP-PATH artifact, not drift: M38 direct-decode
refuses @cap70000 (rig-style, == M36) but accepts @cap31=walk (CLI-style);
143-pin census proves u=18 the ONLY cap-sensitive pair (§4 FINDING 2).

## 2. DUT run (per-leg table, M38 expected vs DUT got)

| leg | pin | M38 exp (rc/len/sha16) | DUT got (rc/len/sha16) | v |
|---|---|---|---|---|
| D001 | ol/r01-flip-rep.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D002 | ol/r02-u19-rep.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D003 | ol/r03-ol-u02.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D004 | ol/r04-ol-u03.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D005 | ol/r05-ol-u04.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D006 | ol/r06-ol-u18.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D007 | ol/r07-tw1b-u0.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D008 | ol/r08-tw1b-u1.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D009 | ol/r09-tw1b-u5.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D010 | ol/r10-tw1b-u27.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D011 | ol/r11-tw1b-u254.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D012 | ol/r12-ol-u0.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D013 | ol/r13-ol-u1.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D014 | ol/r14-ol-u5.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D015 | ol/r15-ol-u27.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D016 | ol/r16-ol-u254.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D017 | ol/r17-lit-ol.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D018 | ol/r18-n44-ol.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D019 | cc/c000.bin | rc0/31B/d302eaadabfbadb7 | rc0/31B/d302eaadabfbadb7 | IDENT |
| D020 | cc/c001.bin | rc0/31B/d302eaadabfbadb7 | rc0/31B/d302eaadabfbadb7 | IDENT |
| D021 | cc/c002.bin | rc0/31B/d302eaadabfbadb7 | rc0/31B/d302eaadabfbadb7 | IDENT |
| D022 | cc/c003.bin | rc0/44B/e7fe9fb487ba24ca | rc0/44B/e7fe9fb487ba24ca | IDENT |
| D023 | cc/c004.bin | rc0/44B/e7fe9fb487ba24ca | rc0/44B/e7fe9fb487ba24ca | IDENT |
| D024 | cc/c005.bin | rc0/44B/e7fe9fb487ba24ca | rc0/44B/e7fe9fb487ba24ca | IDENT |
| D025 | cc/c006.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D026 | cc/c007.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D027 | cc/c008.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D028 | cc/c009.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D029 | cc/c010.bin | rc0/31B/8311690bc1afc24c | rc0/31B/8311690bc1afc24c | IDENT |
| D030 | cc/c011.bin | rc0/31B/8311690bc1afc24c | rc0/31B/8311690bc1afc24c | IDENT |
| D031 | cc/c012.bin | rc0/31B/f249a62d8f66c34a | rc0/31B/f249a62d8f66c34a | IDENT |
| D032 | cc/c013.bin | rc0/31B/f249a62d8f66c34a | rc0/31B/f249a62d8f66c34a | IDENT |
| D033 | cc/c014.bin | rc0/31B/d302eaadabfbadb7 | rc0/31B/d302eaadabfbadb7 | IDENT |
| D034 | cc/c015.bin | rc0/31B/d302eaadabfbadb7 | rc0/31B/d302eaadabfbadb7 | IDENT |
| D035 | cc/c016.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D036 | cc/c017.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D037 | cc/c018.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D038 | cc/c019.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D039 | cc/c020.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D040 | cc/c021.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D041 | cc/c022.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D042 | cc/c023.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D043 | cc/c024.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D044 | cc/c025.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D045 | cc/c026.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D046 | cc/c027.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D047 | cc/c028.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D048 | cc/c029.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D049 | cc/c030.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D050 | cc/c031.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D051 | cc/c032.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D052 | cc/c033.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D053 | cc/c034.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D054 | cc/c035.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D055 | cc/c036.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D056 | cc/c037.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D057 | cc/c038.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D058 | cc/c039.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D059 | cc/c040.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D060 | cc/c041.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D061 | cc/c042.bin | rc0/31B/7fe76d376d783fcd | rc0/31B/7fe76d376d783fcd | IDENT |
| D062 | cc/c043.bin | rc0/31B/7fe76d376d783fcd | rc0/31B/7fe76d376d783fcd | IDENT |
| D063 | cc/c044.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D064 | cc/c045.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D065 | cc/c046.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D066 | cc/c047.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D067 | cc/c048.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D068 | cc/c049.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D069 | cc/c050.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D070 | cc/c051.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D071 | cc/c052.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D072 | cc/c053.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D073 | cc/c054.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D074 | cc/c055.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D075 | cc/c056.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D076 | cc/c057.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D077 | cc/c058.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D078 | cc/c059.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D079 | cc/c060.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D080 | cc/c061.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D081 | cc/c062.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D082 | cc/c063.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D083 | r19/r006.bin | rc0/45B/49e3aed362ab64a0 | rc0/45B/49e3aed362ab64a0 | IDENT |
| D084 | r19/r007.bin | rc0/46B/b22d36253444e572 | rc0/46B/b22d36253444e572 | IDENT |
| D085 | r19/r008.bin | rc0/47B/ac2a17cdc1a991ca | rc0/47B/ac2a17cdc1a991ca | IDENT |
| D086 | r19/r009.bin | rc0/68B/a92fd4558ba21657 | rc0/68B/a92fd4558ba21657 | IDENT |
| D087 | r19/r010.bin | rc0/65B/0ef0302c14200dc3 | rc0/65B/0ef0302c14200dc3 | IDENT |
| D088 | r19/r011.bin | rc0/31B/d302eaadabfbadb7 | rc0/31B/d302eaadabfbadb7 | IDENT |
| D089 | r19/r018.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D090 | r19/r019.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D091 | r19/r020.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D092 | r19/r021.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D093 | r19/r022.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D094 | r19/r023.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D095 | r19/r024.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D096 | r19/r025.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D097 | r19/r026.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D098 | r19/r027.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D099 | r19/r028.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D100 | r19/r029.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D101 | r19/r030.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D102 | r19/r031.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D103 | r19/r032.bin | rc0/45B/342390e0fd00d787 | rc0/45B/342390e0fd00d787 | IDENT |
| D104 | r19/r033.bin | rc0/45B/342390e0fd00d787 | rc0/45B/342390e0fd00d787 | IDENT |
| D105 | r19/r034.bin | rc0/45B/994caa6f2777878f | rc0/45B/994caa6f2777878f | IDENT |
| D106 | r19/r035.bin | rc0/45B/994caa6f2777878f | rc0/45B/994caa6f2777878f | IDENT |
| D107 | r19/r036.bin | rc0/45B/49e3aed362ab64a0 | rc0/45B/49e3aed362ab64a0 | IDENT |
| D108 | r19/r037.bin | rc0/45B/49e3aed362ab64a0 | rc0/45B/49e3aed362ab64a0 | IDENT |
| D109 | r19/r038.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D110 | r19/r039.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D111 | r19/r040.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D112 | r19/r041.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D113 | r19/r042.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D114 | r19/r043.bin | rc10/0B/e3b0c44298fc1c14 | rc10/0B/e3b0c44298fc1c14 | IDENT |
| D115 | r7r1/s00-n000057-runs.bin | rc0/57B/6e38b38dc9c0d1c5 | rc0/57B/6e38b38dc9c0d1c5 | IDENT |
| D116 | r7r1/s01-n000063-edge-v1.bin | rc0/63B/610426cc9ed69159 | rc0/63B/610426cc9ed69159 | IDENT |
| D117 | r7r1/s02-n000059-zeros-v1.bin | rc0/59B/e43c68a92ea69823 | rc0/59B/e43c68a92ea69823 | IDENT |
| D118 | r7r1/s05-n000064-runs.bin | rc0/64B/f444c9804bc17d28 | rc0/64B/f444c9804bc17d28 | IDENT |
| D119 | r7r1/s06-n000074-random.bin | rc0/74B/778d00be32c18223 | rc0/74B/778d00be32c18223 | IDENT |
| D120 | r7r1/s06-n000100-zeros.bin | rc0/100B/319b44c767f9a3fc | rc0/100B/319b44c767f9a3fc | IDENT |
| D121 | r7r1/s08-n000060-zeros.bin | rc0/60B/813c4018c9e53485 | rc0/60B/813c4018c9e53485 | IDENT |
| D122 | r7r1/s10-n000056-random-v1.bin | rc0/56B/7e6e8ad381093df2 | rc0/56B/7e6e8ad381093df2 | IDENT |
| D123 | r7r1/s12-n000057-runs.bin | rc0/57B/01904b7a9874ea0f | rc0/57B/01904b7a9874ea0f | IDENT |
| D124 | r7r1/s12-n000100-zeros.bin | rc0/100B/897e4bf3915fda42 | rc0/100B/897e4bf3915fda42 | IDENT |
| D125 | r7r1/s16-n000054-edge-v1.bin | rc0/54B/ae5e7ff8878b15f0 | rc0/54B/ae5e7ff8878b15f0 | IDENT |
| D126 | r7r1/s17-n000063-runs-v1.bin | rc0/63B/ee2de3fdac9a92d9 | rc0/63B/ee2de3fdac9a92d9 | IDENT |
| D127 | r7r1/s22-n000058-zeros.bin | rc0/58B/9ff49a59b6f67b76 | rc0/58B/9ff49a59b6f67b76 | IDENT |
| D128 | r7r1/s25-n000060-random.bin | rc0/60B/62f1a9e772efa69b | rc0/60B/62f1a9e772efa69b | IDENT |
| D129 | r7r1/s27-n000056-edge.bin | rc0/56B/15161e48a1178d59 | rc0/56B/15161e48a1178d59 | IDENT |
| D130 | r7r1/s30-n000062-runs-v1.bin | rc0/62B/f278fab6b68954fe | rc0/62B/f278fab6b68954fe | IDENT |
| D131 | r7r1/s32-n000058-random-v1.bin | rc0/58B/d3cbff78c8369f94 | rc0/58B/d3cbff78c8369f94 | IDENT |
| D132 | r7r1/s36-n000100-zeros.bin | rc0/100B/42b459813d2744d3 | rc0/100B/42b459813d2744d3 | IDENT |
| D133 | r7r1/s37-n000050-runs.bin | rc0/50B/97a5a3e90e9178de | rc0/50B/97a5a3e90e9178de | IDENT |
| D134 | r7r1/s37-n000060-random.bin | rc0/60B/4bc7a3e1a07f45ef | rc0/60B/4bc7a3e1a07f45ef | IDENT |
| D135 | r7r1/s38-n000073-zeros.bin | rc0/73B/7833b506fd903ba2 | rc0/73B/7833b506fd903ba2 | IDENT |
| D136 | r7r1/s40-n000064-zeros.bin | rc0/64B/3880d6c5d9806bd1 | rc0/64B/3880d6c5d9806bd1 | IDENT |
| D137 | r7r1/s51-n000058-random.bin | rc0/58B/63706dd2aaa503e7 | rc0/58B/63706dd2aaa503e7 | IDENT |
| D138 | r7r1/s52-n000059-runs.bin | rc0/59B/49176e33f89cbb07 | rc0/59B/49176e33f89cbb07 | IDENT |
| D139 | r7r1/s55-n000058-edge.bin | rc0/58B/d9e3dc6cb1176f31 | rc0/58B/d9e3dc6cb1176f31 | IDENT |
| D140 | r7r1/s57-n000059-zeros.bin | rc0/59B/49208de599480237 | rc0/59B/49208de599480237 | IDENT |
| D141 | r7r1/s57-n000064-random.bin | rc0/64B/7443901728200793 | rc0/64B/7443901728200793 | IDENT |
| D142 | r7r1/s58-n000055-edge.bin | rc0/55B/9f139a951a12874d | rc0/55B/9f139a951a12874d | IDENT |
| D143 | r7r1/s59-n000057-zeros.bin | rc0/57B/43cd5a402ac0f496 | rc0/57B/43cd5a402ac0f496 | IDENT |
| D144 | enc/e-abc100-e01.bin | rc0/100B/3186990dfda33b91 | rc0/100B/3186990dfda33b91 | IDENT |
| D145 | enc/e-abc100-e05.bin | rc0/100B/3186990dfda33b91 | rc0/100B/3186990dfda33b91 | IDENT |
| D146 | enc/e-abc100-e09.bin | rc0/100B/3186990dfda33b91 | rc0/100B/3186990dfda33b91 | IDENT |
| D147 | enc/e-flip-e01.bin | rc0/31B/d302eaadabfbadb7 | rc0/31B/d302eaadabfbadb7 | IDENT |
| D148 | enc/e-flip-e05.bin | rc0/31B/d302eaadabfbadb7 | rc0/31B/d302eaadabfbadb7 | IDENT |
| D149 | enc/e-flip-e09.bin | rc0/31B/d302eaadabfbadb7 | rc0/31B/d302eaadabfbadb7 | IDENT |
| D150 | enc/e-n44-e01.bin | rc0/44B/3232a75ab294b9fd | rc0/44B/3232a75ab294b9fd | IDENT |
| D151 | enc/e-n44-e05.bin | rc0/44B/3232a75ab294b9fd | rc0/44B/3232a75ab294b9fd | IDENT |
| D152 | enc/e-n44-e09.bin | rc0/44B/3232a75ab294b9fd | rc0/44B/3232a75ab294b9fd | IDENT |
| D153 | enc/e-run100-e01.bin | rc0/100B/d82c6aa133a0fc25 | rc0/100B/d82c6aa133a0fc25 | IDENT |
| D154 | enc/e-run100-e05.bin | rc0/100B/d82c6aa133a0fc25 | rc0/100B/d82c6aa133a0fc25 | IDENT |
| D155 | enc/e-run100-e09.bin | rc0/100B/d82c6aa133a0fc25 | rc0/100B/d82c6aa133a0fc25 | IDENT |
| D156 | enc/e-u19-e01.bin | rc0/24B/e7919a9b0ead00e0 | rc0/24B/e7919a9b0ead00e0 | IDENT |
| D157 | enc/e-u19-e05.bin | rc0/24B/e7919a9b0ead00e0 | rc0/24B/e7919a9b0ead00e0 | IDENT |
| D158 | enc/e-u19-e09.bin | rc0/24B/e7919a9b0ead00e0 | rc0/24B/e7919a9b0ead00e0 | IDENT |
| D159 | enc/e-zero64-e01.bin | rc0/64B/f5a5fd42d16a2030 | rc0/64B/f5a5fd42d16a2030 | IDENT |
| D160 | enc/e-zero64-e05.bin | rc0/64B/f5a5fd42d16a2030 | rc0/64B/f5a5fd42d16a2030 | IDENT |
| D161 | enc/e-zero64-e09.bin | rc0/64B/f5a5fd42d16a2030 | rc0/64B/f5a5fd42d16a2030 | IDENT |
| E01 | enc/e-flip.raw | rc0/31B/e6eeb6dd0452dfee | rc0/31B/e6eeb6dd0452dfee | IDENT |
| E02 | enc/e-flip.raw | rc0/31B/e6eeb6dd0452dfee | rc0/31B/e6eeb6dd0452dfee | IDENT |
| E03 | enc/e-flip.raw | rc0/31B/e6eeb6dd0452dfee | rc0/31B/e6eeb6dd0452dfee | IDENT |
| E04 | enc/e-u19.raw | rc0/25B/3f83cac231f3dc67 | rc0/25B/3f83cac231f3dc67 | IDENT |
| E05 | enc/e-u19.raw | rc0/25B/3f83cac231f3dc67 | rc0/25B/3f83cac231f3dc67 | IDENT |
| E06 | enc/e-u19.raw | rc0/25B/3f83cac231f3dc67 | rc0/25B/3f83cac231f3dc67 | IDENT |
| E07 | enc/e-n44.raw | rc0/32B/aa2a3c8c4a656ce2 | rc0/32B/aa2a3c8c4a656ce2 | IDENT |
| E08 | enc/e-n44.raw | rc0/32B/aa2a3c8c4a656ce2 | rc0/32B/aa2a3c8c4a656ce2 | IDENT |
| E09 | enc/e-n44.raw | rc0/32B/aa2a3c8c4a656ce2 | rc0/32B/aa2a3c8c4a656ce2 | IDENT |
| E10 | enc/e-run100.raw | rc0/23B/6f123198315fb3fe | rc0/23B/6f123198315fb3fe | IDENT |
| E11 | enc/e-run100.raw | rc0/23B/6f123198315fb3fe | rc0/23B/6f123198315fb3fe | IDENT |
| E12 | enc/e-run100.raw | rc0/23B/6f123198315fb3fe | rc0/23B/6f123198315fb3fe | IDENT |
| E13 | enc/e-zero64.raw | rc0/23B/eb6f4405c6cbc563 | rc0/23B/eb6f4405c6cbc563 | IDENT |
| E14 | enc/e-zero64.raw | rc0/23B/eb6f4405c6cbc563 | rc0/23B/eb6f4405c6cbc563 | IDENT |
| E15 | enc/e-zero64.raw | rc0/23B/eb6f4405c6cbc563 | rc0/23B/eb6f4405c6cbc563 | IDENT |
| E16 | enc/e-abc100.raw | rc0/26B/1a6506319e698248 | rc0/26B/1a6506319e698248 | IDENT |
| E17 | enc/e-abc100.raw | rc0/26B/1a6506319e698248 | rc0/26B/1a6506319e698248 | IDENT |
| E18 | enc/e-abc100.raw | rc0/26B/1a6506319e698248 | rc0/26B/1a6506319e698248 | IDENT |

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
