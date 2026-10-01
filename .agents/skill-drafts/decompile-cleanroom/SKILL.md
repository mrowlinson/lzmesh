---
name: decompile-cleanroom
description: Run a multi-agent cleanroom reimplementation of a software component from black-box behavior, from venue setup through dirty-side decompile, spec clauses, walled implementation, byte-identity and timing gates to landing.
---

# Cleanroom Decompile Project

Use when reimplementing a software component (codec, compressor, parser,
format tool) as behavior-identical cleanroom code. Two sides, one direction:
dirty-side readers decompile the vendor binary and write a BEHAVIORAL spec;
clean-side implementers write code from the spec alone, never seeing vendor
internals. Assumes Workflow multi-agent lanes plus git worktrees and the
claim protocol below. Numbers are observed precedent; adjust per project.

## 0. FIRST step: pick the compute venue

Before any other setup, ask the user: local or remote CPU for builds and
timing? Then record in the project notes:

- Venue choice (host, core count, OS/toolchain versions) and how to reach it
  (direct, SSH alias, job-submission CLI).
- Quiet-check rules: all timing on ONE quiet box; load-gate every timing run
  (refuse at high load1); check idle daemons (indexers, backups) before
  timing slots; timing slots strictly serial, announced so lanes never overlap.
- Remote rules if remote: ship binary + ready inputs, run, pull results, clean
  remote scratch after every pull; never switch the remote checkout's branch
  (build via archive); code editing stays local.
- Oracle-gate before trusting any new venue or OS bump: pinned oracle
  byte-compare battery fully green, else the venue's numbers are void.

## 1. Phase order

recon/web-research → harness+oracle → dirty-side decompile → spec clauses +
derivation log → cleanroom walls + implementer handoff → Q&A mailbox →
wave loop (code+memo+merge) → byte-identity gates → timing protocol (+v2) →
verify+land+push+cleanup → honesty discipline (all phases) →
power-benchmark coda (optional, post-perf).

## 2. Recon / web research

- Unlimited research volume; feeds targeting. Inside the wall only:
  vendor-published docs, black-box measurement, open-source craft for the
  domain, architecture guides, published papers.
- Standing exclusions for CLEAN-SIDE implementers: disassembly of the target,
  target-specific teardowns, patents. Disassembly is FORBIDDEN to clean-side
  implementers ONLY — the dirty/spec side decompiles freely (that is its job).
  The firewall direction is the point: dirty may read everything, clean may
  read only the spec. Volume authorization never lifts exclusions.
- The orchestrator runs direct research spikes for lane problems each wave, in
  parallel with waves (reads-only, no conflict). Lane research continues;
  spikes are additive.
- Quarantined tracks (patent survey, foreign-code survey) may EXIST as named,
  walled tracks: note existence plus wall rules only, never contents.
  Contents never flow to implementers.

## 3. Harness + oracle

- Build FIRST: CLI contract (stdio byte pipe with encode/decode selectors),
  battery framework (vendored + pinned; any resync invalidates prior
  campaigns), pinned oracle-adapter source, unit suite, smoke tier, full tier.
- Oracle = vendor binary behind the CLI adapter. Record hashes-not-bytes for
  vendor artifacts; never commit vendor bytes.
- Corpus: full (gated) + holdout (disjoint seeds, generalization guard) +
  fresh slice (further disjoint seeds, ungated frontier). Pin corpus hashes;
  the generator fails on drift.

## 4. Dirty-side decompile

- Toolset (generic, any target): disassembler/decompiler — Ghidra (pin
  version; note install path, never conclude absent from a PATH check),
  IDA / Binary Ninja / Hopper / radare2 equivalents allowed, same hygiene
  whichever used. Binutils-class CLI: symbol inventory (`nm`-class),
  segment/header dumpers (`otool`-class), fixup/metadata readers, arch
  inspectors (`lipo`/`file`-class), `shasum -a 256` for provenance.
  Dynamic: in-process own-harness debugger only, dedicated throwaway
  device/VM deleted at end; no tracers/agents on vendor processes, no
  host instrumentation changes.
- Black-box first: differential measurement vs the running vendor binary
  beats static RE. Every static finding = hypothesis until the running
  binary confirms it.
- Stage order: gated recon (symbol inventory with per-section counts,
  provenance sha256+size+arch per binary, positive controls, gate checks —
  exit = gated PASS on all vendor builds) → table inventory BEFORE any
  disassembly (sorted symbol addresses yield each table's size+owner free;
  record symbol/addr/size/width/count/hex per table; spaced addresses bound
  size as upper bound only) → entropy verdict → dynamic structure (dispatch
  map, loops, cursors) → bitstream/behavior clauses → cross-validation vs
  ≥2 distinct vendor builds (single-build validation banned).
- Transcript method: 2 transcript files per binary (decompiler dump cited
  `D:<line>` + asm listing cited `E:<line>`); every claim carries
  first-hand cites. Per-topic R1 flush memos: header = status FIRST-FLUSH
  + exact transcripts read + base entry + imagebase + verdict paragraph;
  body = numbered sections per mechanism; end = Gaps list (what was NOT
  done). Memo read-allow = sibling transcripts + named prior memos only;
  never evidence dirs, port sources, or other-track files; state the
  allow-list in the header. Trust marking: re-derived-first-hand (own
  cites) vs trusted-from-prior (marked `trusted` with exact lines).
- Stages independent: track continues on open stages while blocked ones
  wait; each open stage = 1 OPEN row + 1 settling question file.

## 5. Spec clauses + derivation log

- Clause shape: `CR-<nnn>` + exactly ONE tag + stage + artifact path +
  numbers (counts/addrs/sizes) + verdict vs prior hypotheses. Untagged
  claim = inadmissible.
- Tags: MEASURED (own bytes/runs vs vendor binary) / SYMBOL (vendor binary
  name+addr) / INFERRED (chain + explicit strength STRONG/MODERATE) /
  VENDOR-DOC (vendor prose only; second-hand quotes CANNOT ground it).
- Prior-hypothesis rule: earlier spec claims enter only as CONFIRM /
  CORRECT / OPEN verdicts — never as evidence. Contradictions get explicit
  correction notes.
- OPEN-rows table: `# | question file | settling work (stage) | gates which
  verdict`. Every open stage + every unconfirmed bound gets a row.
- Sole-writer sessions: ONE agent writes shared spec files per run. Writer
  re-verifies 100% of stage numbers with fresh tool runs before writing;
  records pre-edit/post-edit sha256+bytes+deltas.
- Derivation log: append-only, 1 entry per session, updated IN THE SAME
  COMMIT as anything it describes. Entry = role + inputs consulted (fresh
  sha256 each, MATCH/values) + inputs explicitly NOT consulted + outputs
  (byte counts, clause IDs, tag mix) + findings. Commit without log touch
  = rejected. End-reconstruction = fiction.
- Hashes-not-bytes: vendor binaries never committed/copied out;
  sha256+size+source path only.

## 6. Cleanroom walls + implementer handoff

- Hint-firewall: dirty-side readers write BEHAVIORAL memos only (test beds +
  numbers + verdicts, derived never transcribed). Implementers read spec prose
  plus own-lane divergence reports only — never the vendor binary, never other
  lanes, never spec-side transcripts.
- Kickoff hygiene: paste the clean-side brief into a FRESH session with an
  empty transcript. Resume/fork/continue from a contaminated session voids
  the track irreversibly, no undo.
- Read-allow list: named files ONLY, some with hard line windows (one window
  per barriered doc, no second window). Read-forbid list: other side's
  kickoff, source dirs, other side's log, + ALL git history/diff/message
  content (`status --short` + `diff --numstat` metadata only).
- Line-barrier protocol: whole-file `shasum` allowed (hash ≠ content);
  content reads via explicit pinned windows ONLY. Search/grep BANNED on
  barriered docs.
- One-direction artifacts: out of dirty side = prose/tables/measurements/
  symbols/hex/behavioral observations into spec. Nothing comes back. Need
  something underivable → file a question, continue other work, never
  receive a direct answer, never see implementers' code.
- Violation = STOP + report, never continue. Contaminated agent retires
  permanently from track files. Verbal laundering ("quick summary of the
  reference") = contamination, leaves no artifact — honest broken-wall
  record beats clean-looking fiction.
- Incident handling: log every contact (what lines/bytes, containment
  proof that artifacts predate contact, retire-or-continue verdict); each
  incident → a mechanism fix in all later briefs (observed precedent:
  search ban, single-pinned-window rule). Wall audits: periodic PASS/FAIL
  checks recorded in a status ledger.
- Handoff pass criterion (not a feeling): spec unproven until an
  implementation written ONLY from it handles vendor real output. Internal
  consistency proves nothing; spec↔implementation same-author agreement
  proves less.
- Tiebreaker: dirty-side measurement vs the shipping vendor binary wins
  behavior disputes — compared against observable behavior ONLY, never
  the other side's source.
- Perf-phase adaptation: no firewall on perf memos (may read own code,
  profiles, research freely); the vendor wall still binds everyone.
- Provenance: per-file derivation log; every session logs exhaustive inputs
  including the hash of the exact spec version read. Neutral identifiers (no
  vendor-private prefixes). No spec prose or constants reproduced in the repo.

## 7. Q&A mailbox mechanics

- Filesystem mailbox in scratch: `tmp/queries/QUESTION-<lane>-<n>.md`
  answered by `tmp/hints/answers/ANSWER-<lane>-<n>.md`. Protocol file at
  `tmp/queries/README.md`. Orchestrator keeps `tmp/queries/JOBS.md` = standing
  discovery backlog, hardest first.
- Durable tier (RECOMMENDED, committed): keep a committed Q/A log beside the
  spec for questions that outlive a wave (unanswered, disputed, or gating a
  verdict). Suggested shape per entry: status + owning side + the question +
  grounded facts (bullets with artifact paths) + concrete settling work +
  what stays unwritten until settled (other work continues meanwhile). The
  scratch `tmp/queries/` files stay ephemeral; promote only what a later
  wave or the final verdict must still be able to cite.
- Rules: questions behavior-only (cell + need + tried + exhibits,
  numbers-first). File BEFORE giving up on any cell; re-check answers/ before
  finalizing. Each fix lane cites ≥1 consumed ANSWER/HINT or states why none
  applied; the synth report carries per-lane Q counts + exchanges/Q.
- Event-driven core (sourced precedent — proven live, replaces
  poll-cadence): the orchestrator runs a persistent watcher on
  `tmp/queries/` (15s loop; state dir tracks the alerted set). Wake = any
  QUESTION lacking a matching ANSWER, noticed within ~15s. Still-open Qs
  re-alert at 20min intervals, max 3 re-alerts.
- On wake: orchestrator verifies the Q/A diff first-hand, checks for a
  live memo sidecar, then dispatches ONE sidecar covering ALL open Qs.
  Debounce bursts (several Qs landing together) into a single dispatch.
- Memo sidecars are per-dispatch workers: poll queries/ multi-round,
  answer every open Q in-wave, keep polling for follow-ups (hard cells
  run Q→A→followup→A2), exit at Q/A diff 0. "Stay alive forever" brief
  text DOES NOT WORK (3 observed failures: agents return when quiet).
  The watcher is the continuity mechanism, never the brief.
- Watcher dies with the orchestrator session: re-arm is a
  resume-checklist item. Resume order: re-arm watcher → verify Q/A diff
  → dispatch sidecar if Qs open.
- No-limit principle: question volume is UNLIMITED — fix lanes may ask
  as many questions as they want and memo workers answer without cap.
  The ONLY constraint is content direction: behavior observations,
  derived beds, and numbers flow back; code, algorithms, and internals
  never cross.
- Quotas (CHAT doctrine, code waves): each fix lane files >=2
  behavior-only QUESTIONs per wave (first <=30min in, always before
  give-up) — sourced precedent: tmp/queries/JOBS.md
  OWNER-DIRECTIVE-2026-09-25 lines 109-122. A silent lane is a
  violation, not efficiency. (Perf phase keeps the no-minimum-quota
  exception below.)
- Proactive pushes (CHAT doctrine): memo sidecars file HINT pushes
  (beds+numbers+verdicts) to the hardest open cells when the mailbox is
  quiet — never sit idle waiting for questions. Sourced precedent: a
  0-question wave stalled every fix lane (failure case); one
  proactive-push sidecar unblocked it with 3 HINTs + 1 answer (proven
  fix). Orchestrator dispatches a proactive-push sidecar on >1h
  mid-wave silence.
- Back-and-forth norm (owner directive, highest emphasis): the mailbox
  simulates two engineers in a room — one reading the spec, one writing
  code — in CONSTANT conversation. Default to asking (no minimum
  significance, micro-questions welcome; a quiet lane is stuck, not
  efficient); ask at the moment of need, never batched. Memo answers
  in-wave AND asks back: an answer may end with a NEEDS: line requesting
  a bed/counter/clarification, which the lane treats as a question owed.
  Follow-ups expected, not exceptional — hard cells run >=2 full
  exchanges (Q→A→followup→A2 minimum). Quotas above are the floor, this
  is the culture; the no-limit principle still governs volume. Synth
  tracks exchanges/Q per lane and flags 1.0x lanes.
- Perf-phase adaptation: no minimum quota (forced questions = noise); every
  filed Q must be real and block an approach. A 0-Q mature wave is allowed,
  not a violation.

## 8. Wave shape: code + memo + merge

- Overlap, never alternate: every wave embeds memo agents ALONGSIDE fix lanes.
- Lane = worktree `tmp/wt-<lane>` on branch `lanes/<lane>` from the
  integration tip. NEVER touch the main checkout. Claim protocol: skip lanes
  with a fresh CLAIM (<45min), write your own claim, remove it at the end.
  Commit local-only, never push. Scratch in `tmp/` only.
- Brief structure: STYLE + SCHEME (worktree/claim/commit/wall/gates) + VENUE +
  CURRENT-GAP + per-lane TERRITORY + SOURCES + kills to respect + evidence
  paths. Territories disjoint by design; shared mechanisms coordinate in ONE
  owning lane (no double-bed).
- Parallelism: probe waves fan WIDE (12+ queued, ~7 active); full-battery runs
  NARROW (≤2 lanes — parallel batteries contend and distort timing). Timing
  slots strictly serial.
- Merge lane: union-verify each head vs base, then union vs merged;
  projections must match merged reality; interaction gains/losses disclosed.
  Conflicts resolve to one side with byte-proof the other is redundant.
- Every wave states ONE falsifiable success criterion up front (count + NEW 0
  + memo/queue arms). Filings are not progress; flips/closes are progress. A
  miss with the same approach twice → HALT, escalate with root cause plus
  changed approach. A changed approach is mandatory after any miss.
- The synth/verify agent re-derives from commits + filings first-hand (child
  result bodies are unreliable). The orchestrator verifies every filing
  first-hand.

## 9. Byte-identity gates

- Gate: FULL 0 NEW + holdout 0 NEW + fresh-slice 0 NEW + units green (all
  configs) + sizes/pins unchanged. Setdiff-verified vs base batteries, full
  keys, both directions where claimed.
- Full-corpus NEW check mandatory for ALL lanes — pins-only lane runs have
  shipped regressions. No full-corpus NEW check = no ship.
- Knob-off / transplant pins prove causality both directions. Evolved-but-
  diffing cells tracked per head with lane-SAME byte-exact cross-checks;
  diverging cells priced explicitly, never silently shipped.
- Touch sources before merge build-checks (stale objects have masked fixes;
  the byte-check catches it).

## 10. Timing protocol + v2 speedups

- Gated bench protocol (landed as code): load gate (refuse at high load, a
  distinct gated exit code, authoritative), P-core pin (best-effort,
  recorded; mismatched pin voids the comparison), interleaved A/B (never all
  of A then all of B), provenance headers on every results file (every pasted
  table carries load context), exact SEPARATED (bands disjoint) / OVERLAP rule
  with a one-doubling-then-NOISE policy (re-run-until-green is p-hacking, no
  exceptions). Outlier runs stay in the data; exclusion needs a logged reason
  plus re-run.
- Verdicts ONLY from the comparison tool. Medians without separated bands =
  no claim.
- v2 speedups (apply when progress is too slow):
  1. SINGLE large-n round replaces small-n + large-n — saves ~1/3 of timing
     once large-n agrees with small-n on every ship/kill verdict across
     several waves. Fail-fast: 1 gated smoke run first (catches
     disaster-class regressions in minutes).
  2. Spot-check orchestrator verification replaces full re-run: a few full
     shards + holdout + fresh + units both modes, PLUS 100% audit of lanes'
     committed findings (key-level compare) + ALL comparison repros from raw
     data files. Lanes cannot fabricate: raw data committed + reproducible.
  3. Fold the README number refresh into the merge lane — kills a full
     round-trip per wave.
  4. 3–4 code lanes/wave (was 2) amortize merge/push overhead.
  5. Redirect memos from lane-backing to STRUCTURAL bets (whole-parse scale,
     algorithmic changes) once micro-wins thin.

## 11. Verify + land + push + cleanup

- Verify lane: 4 gates (UNION byte-identical to claimed heads; TIMING all
  comparisons EXACT vs committed; CORRECTNESS spot batteries + units;
  SHIP/HOLD list matches tree). Agents-only landing (no main-session work).
- Land: fast-forward or real merge onto the integration branch + orchestrator
  landing report (`LANE-Pn-PARENT.md`, force-added since scratch is ignored;
  never overwrite a lane file of colliding name — use `*-PARENT.md`).
  Ship/hold/kill decisions autonomous, recorded with numbers.
- Push EVERY landing to public (not just releases): deterministic export
  script rebuilds the public tree (sources minus research/scratch/
  build-outputs/vendor-bytes + license + refreshed README numbers); export
  twice-identical hash-verified; clone-verified TREES-IDENTICAL after push.
  No remote in the cleanroom repo — push via a separate public-checkout path.
- Public README: CURRENT numbers only (no wave-by-wave history); byte-claim
  scoped to the gated range with the frontier disclosed; evidence pointers =
  reproducible commands, not attached logs.
- Cleanup: prune stale worktrees; CAUTION: the worktree list is the source of
  truth, not dir names (plain dirs can hold tracked stale files). Remove
  remote scratch. Lanes must commit ship batteries + claim drafts (uncommitted
  merge batteries become unverifiable).
- Skips: every remainder parked in SKIPPED.md with why + reopen condition +
  source. Never silently drop.

## 12. Honesty discipline

- Asymmetric-harness rule: where the harness favors your side, NO CLAIM on
  cells where you read higher — the vendor side could be faster on any of
  them. Name floor artifacts (timer-quantum floor, spawn+pipe floor,
  overhead-only cells).
- Byte-identity stated with exact scope (gated N/N + HOW verified);
  cross-claims explicitly disclaimed when unrun.
- Sizes/pins must be unchanged for a perf ship; pre-existing diffs disclosed
  with stability proof. Held/killed work named with cause.
- Derived (not measured) numbers labeled DERIVED throughout. No median-only
  uplifts, no silent re-runs, no unmeasured README numbers (README untouched
  on unmeasured waves). Audit rounds fix wording overclaims.
- Missed criteria reported as MISSED with the flip that avoids halt; gates
  re-graded on proof, never on projection.

## 13. Power-benchmark coda (optional, post-perf)

- After the perf goal is met (numbers still move until then): joules-per-byte
  per cell (or per corpus/level), encode + decode, port vs vendor.
- Method TBD at runtime (likely OS energy counters or sampling; may need
  elevation — owner help on the quiet box). Do NOT run until perf work is
  finished.
