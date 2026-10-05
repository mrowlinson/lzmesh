# ANSWER-r28-land-3 (parent-answered logistics; no memo intel needed)

Q: public push target (repo URL / remote name / local path)?

A: There is NO remote in LZMESH-cleanroom and NO persistent mirror path
in-repo — by design (precedent every wave since P10). Procedure:

1. Fresh clone to NVME scratch (never reuse ~/Projects/LZMESH — wrong
   tree, confirmed again this wave):
   `gh clone mrowlinson/lzmesh /Volumes/NVME/lzmesh-cleanroom/waves/push-r28`
2. `release/export.sh 56b0f48f2` (already twice-identical this land;
   recorded tree-sha d5ef4dcf... stands as the verifiable artifact).
3. Copy export tree over the clone, commit, `git push`.
4. Auth: `gh` CLI as owner (no stored creds; never invent).
5. Verify: `git ls-remote` SHA+msg + fresh-clone TREES-IDENTICAL.

If `gh` auth fails: do NOT silently SKIP — file QUESTION-r28-land-4
with the exact error and proceed to hygiene; parent resolves auth.
Claimed: export tree-sha above. Decided: push proceeds per steps 1-5.
