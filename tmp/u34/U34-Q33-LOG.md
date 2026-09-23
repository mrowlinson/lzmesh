# U34-Q33-LOG (Q33-RIGSMOKE)

## 0. RIG RECORD (closes Q31/Q32 record gap — permanent)
- RIG PATH: `/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/oq.py`
- WHAT: pure-python ctypes dlopen of `/usr/lib/libcompression.dylib` (no `lzmesh_oracle` binary; none needed)
- API: `oq.decode(blob,alg,cap)->(ret,out)`; `oq.verdict(blob,alg,raw_len)->(status,ret,out)`; `oq.encode(data,alg)->bytes|None`
- NOTE: `oq.py` const names carry typo `COMPrESSION_*` (lowercase r); use literal alg ids (LZ4=0, ZLIB=5) or exact attr spelling.
- CANONICAL INVOCATION (this run):
  - cwd: `/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe`
  - argv: `['python3','-c','<code>']` with `import oq` (cwd on sys.path)
  - smoke call: `oq.verdict(zlib.compress(b"Q33-smoke"),5,8)` (stdlib-zlib blob, zero repo contact)

## 1. SMOKE: FAIL (rig non-functional on this host)
- import oq: OK (dlopen raises nothing)
- verdict callable: OK, returns shape `(status,ret,out)` — but oracle dead:
  - `verdict(zlib17B,5,8)` → `('refused',0,b'')` (known-good blob, expect ok/8)
  - hand-framed LZ4 `verdict(b"\x80"+b"Q33-smoke",0,8)` → `('refused',0,b'')`
  - `oq.encode(b"Q33-smoke",0)` → None; raw `compression_encode_buffer` → 0
  - raw ctypes (untyped + typed restype/argtypes) decode → 0; bare `CDLL("libcompression.dylib")` → 0
- ROOT CAUSE: `ls /usr/lib/libcompression.dylib` → **No such file or directory**.
  dlopen succeeds (shared-cache resolution) but every encode/decode call returns 0.
  Host: `Darwin 27.0.0 arm64 (MacBook-Pro.lan)`.
- IMPACT: no oracle verdicts obtainable from this host via oq rig until dylib resolved.
  Q31/Q32 verdict cells (if any) need re-proof on a host where smoke passes.

## 2. INPUTS READ (wall: 4/4)
- oq.py FULL (rig, 43 lines)
- U34-Q29-LOG.md FULL (7 tc7 framing candidates + oracle/pool columns)
- TWIN-BLESSED-R2.md FULL (pool rule: clean IFF nff<=1, nff = ff-count of block[9:bo])
- MAILBOX.md tail L5178-5197 (~last 20): R132/R131/R133/R134/R130/R135/R136 rows;
  #109 staging carries P82-CLOSED + R38-NEW-BASIS (band-pool-rule-ADOPTED, Q29-hunt-OPEN:
  tc7+nff1 lanes + ≥500-scale band-pool for SELECT grade; never DEF-2 blocker).

## 3. Q29 7-CELL CLASSIFICATION UNDER TWIN POOL RULE (nff<=1 → clean)
Source nff = post-u32 block[9:bo] ff-count (Q29 table; same definition as R2).

| tc7 | bo | B0-8              | nff | POOL (R2) | Q29 oracle axis (separate) |
|-----|----|-------------------|-----|-----------|----------------------------|
| 0   | 15 | 43470c030eff0000f9 | 5   | CONTAM    | REFUSE[bo=15]              |
| 1   | 16 | 43470c030eff0000f9 | 5   | CONTAM    | REFUSE[bo=16]              |
| 2   | 17 | 43470c030eff0000f9 | 5   | CONTAM    | REFUSE[bo=17]              |
| 3   | 18 | 43470c030eff0000f9 | 5   | CONTAM    | REFUSE[bo=18]              |
| 4   | 19 | 43470c030eff0000f9 | 5   | CONTAM    | REFUSE[bo=19]              |
| 5   | 20 | 43470c030eff0000f9 | 5   | CONTAM    | REFUSE[bo=20]              |
| 6   | 21 | 43470c030eff0000f9 | 3   | CONTAM    | AMBIG (bo=21 unreached)    |

- RESULT: **0/7 clean, 7/7 CONTAM** (all nff≥3 > 1; nearest is tc7=6 with nff=3).
- Pool rule is pre-oracle partition; Q29 oracle verdicts (REFUSE×6 + AMBIG×1) live on
  separate axis — no conflict, no re-grade claimed here.
- R38 context (mailbox #109): band-pool SELECT work proceeds on nff1 lanes; tc7 cells
  contribute zero clean-pool members (consistent with Q29-hunt docket naming tc7+nff1
  as combined lanes, not as clean hits).

## 4. GAPS
- G1 rig-dead-host: oq smoke FAIL (dylib ENOENT, all calls ret 0) — oracle lane blocked
  on this box; needs healthy-host re-smoke before any verdict cell counts.
- G2 Q31/Q32 record gap: CLOSED HERE (rig path + invocation pinned §0).
- G3 tc7 clean-pool: 0 members; SELECT-grade ≥500-scale band-pool still owed hunter lane.
- G4 `COMPrESSION_*` typo in oq.py: cosmetic; use literal alg ids (owner rename optional).
