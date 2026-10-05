# QUESTION-r28-land-3 (public push target unknown)

from: r28-land | filed: 2026-10-05T16:59Z | status: OPEN
precedence: R28 LAND-WINDOW closed; FF lane-4 DONE (56b0f48f2); export.sh
twice-identical DONE (1982 files, tree-sha256
d5ef4dcf2554994a25a708fa7d1575fb92ee243ebdbf2b026d00bc57f24cf4ad).

Q: what is the public push target (repo URL / remote name / local path)?
Observed: `git remote -v` EMPTY in LZMESH-cleanroom; no push/clone-verify
procedure in port/release/, tmp/export-tool/, or any NOTE/LANE note; sibling
~/Projects/LZMESH is a different tree (has research/, android/, no remote).
No credentials or gh config consulted (will not invent a target).
Need: exact target + auth method, or a ruling to SKIP public push R28
(record export tree-sha as the verifiable artifact) and proceed to hygiene.
