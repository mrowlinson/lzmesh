# LICENSE-MEMO.md — license options for the clean-room port (MEMO, NO DECISION)

Date: 2026-09-17. Lane: STAGE-6 publish preparer (docs only).
Sources: portrepo DECISIONS.md (D10/O1) + README.md + PROMOTE-CHECKLIST.md
(G20) + VERDICT-DRAFT.md + IOS docs (static-lib embedding use case).
No .c contact. No commits.

THIS MEMO DOES NOT DECIDE. Coordinator names the license (D10/O1/G20).
No LICENSE, no NOTICE, no file headers until then — none invented here.

## 1. Facts constraining the choice

- Clean-room original code: written from spec prose only; no Apple code,
  no Apple binary linkage (D13), no third-party sources, neutral
  identifiers (no upstream `mesh_*`, no Apple `Msh*`/`msh_*`, D4/P10.7).
  Nothing in the tree forces a particular license; any OSI license is
  expressible.
- Guide layout (10 §10.2.3, via DECISIONS) shows NOTICE + LICENSE at
  root; P10.10/P10.11 require research/+tmp/ ignore and no path refs
  from shipped dirs into research/. Publish tree complies (see
  REPO-STRUCTURE.md).
- iOS use case is static-lib embedding inside a test-host/production app
  (IOS-BUILD.md §5: add liblzmesh.a + lzmesh.h to an Xcode target). The
  license must permit static linking into closed apps without surprises,
  or the iOS story needs a prominent caveat.
- The value of the port is byte-identity evidence + permissive reuse;
  the risk profile is a clean-room reimplementation of a vendor format
  (no checksum/integrity story — API docs must carry the no-integrity
  warning per 02 S4.6.c regardless of license).

## 2. Options

### A. MIT (permissive, minimal)

- Grants: do anything incl. closed static-link, keep copyright notice.
- Pros: shortest; zero friction for the iOS static-embed story and for
  adoption; no patent-clause debates; NOTICE stays small.
- Cons: no express patent grant; no Apache-style retaliation; weakest
  defensive posture if patent claims ever arise around the format.
- Fit: best friction/adoption fit; weakest legal armor.

### B. Apache-2.0 (permissive + patent grant)

- Grants: permissive reuse + express patent license + retaliation on
  patent litigation; requires NOTICE preservation + state-changes on
  modified files.
- Pros: permissive for closed static-link (incl. iOS embed) with a real
  patent grant; standard for codec/infra libs; NOTICE mechanism already
  matches the planned NOTICE file.
- Cons: longer; change-notice + NOTICE-redistribution duties for
  downstream (mild); license text + headers bigger than MIT.
- Fit: same adoption story as MIT with materially better patent posture.

### C. BSD-2-Clause (permissive, minimal, no-endorsement)

- Grants: like MIT + no-endorsement clause.
- Pros: short; closed-static-link friendly; no-endorsement clause mildly
  useful for a clean-room port that must not imply Apple endorsement.
- Cons: no express patent grant (same gap as MIT).
- Fit: MIT-equivalent adoption; tiny provenance-signalling edge over MIT.

### D. MPL-2.0 (weak copyleft, file-level)

- Grants: file-level copyleft — modified port files stay open; larger
  works (apps linking the lib) may stay closed.
- Pros: keeps improvements to the port files open while permitting
  closed apps (incl. iOS static embed, with file-level source duties).
- Cons: copyleft duties (source for modified port files) add friction
  vs A–C; dual-audience explanation burden (app vs port-file duties);
  least standard choice for a byte-identity reference port.
- Fit: defensible only if the coordinator affirmatively wants
  improvements-shared-back; otherwise friction without need.

### E. GPLv3 / AGPL (strong copyleft) — NOT RECOMMENDED

- Would force open-sourcing of statically linked iOS host apps (or
  complex separation), directly conflicting with the documented iOS
  static-embed use case. Listed for completeness only.

### Dual-license variants (e.g. MIT OR Apache-2.0)

- Possible but adds NOTICE/header complexity for no identified buyer;
  recommend single-license unless the coordinator has a downstream
  relicensing reason.

## 3. Recommendation (advisory only — coordinator decides)

**Recommend Apache-2.0**, first choice; **BSD-2-Clause** acceptable
fallback if brevity is preferred over the patent grant.

- Why Apache-2.0 first: keeps the iOS static-embed + closed-reuse story
  fully open (like MIT), adds the only express patent grant among the
  frictionless options, and its NOTICE mechanism fits the already-planned
  NOTICE file (provenance + 27-only scope + no-Apple-code statement).
- Why not MIT first: identical adoption, but no patent grant; for a
  clean-room codec port the grant is cheap insurance.
- Why not BSD-2 first: the no-endorsement clause is nice signalling but
  does not outweigh Apache's patent grant; take BSD-2 only if the
  coordinator values a two-paragraph license over patent posture.
- Why not MPL-2.0: file-level copyleft buys improvements-sharing at the
  cost of downstream friction, with no stated requirement for it.

## 4. What the decision unlocks (G20)

On decision, in one commit-shaped batch (coordinator-owned):

1. Root `LICENSE` (full text) + root `NOTICE` (copyright line,
   clean-room provenance, 27-only scope, no-Apple-code / no-endorsement
   statement, third-party none).
2. Per-file header on `include/lzmesh.h` + every `src/*.c` (+
   `tests/unit/*`, `bench/*` as they land): SPDX-style one-liner +
   copyright; keep bodies/values out of headers per D6.
3. README license section flipped from OPEN to the chosen license;
   DECISIONS D10/O1 + PROMOTE-CHECKLIST G20 marked with decision ref.
4. No other tree changes ride with the license batch (keep the gate
   re-green clean: `make all`/`unit`/`selftest`/`smoke` re-run after).

## 5. Open questions for the coordinator

- O1: license choice (this memo recommends Apache-2.0, BSD-2-Clause
  fallback; decision is the coordinator's).
- Copyright holder line for LICENSE/NOTICE/headers (name + year).
- NOTICE scope: provenance + scope only, or also byte-identity
  non-warranty + no-integrity (checksum) warning restated.
