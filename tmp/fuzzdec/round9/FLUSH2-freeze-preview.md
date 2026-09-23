# R9 FLUSH2 — M31 rebuild + freeze + smoke + preview (task 2 DONE)

- Build: `make -B port_cli` clean, zero warnings, exit 0.
  Post-rebuild bytes = pre-rebuild tree binary (REPRODUCIBLE).
  sha256 5808118728dbea1fec42b72a1ec791dd7b172aa6411425de6a00fc628142eeff
  (differs from R8 beef761f as expected — M25-M30 enc landings;
  dec reverted to M24/M30 bytes).
- Freeze: round9/bin/port_cli.frozen 58081187 (M31-reverted);
  oracle = bit-copy of R8 frozen 5bd4fef5 (constant R2->R9 by
  construction; tree oracle_probe also matches pin).
- Build version: DECISIONS.md md5 9150afcc at freeze (M31 close
  entry; u6v-rework + u29 non-final, next-round work).
  src mtimes: dec 11:00:56 (M31 revert) / enc 10:37:36 (M30 u27)
  / cli 07:11:17 (M20). Campaign exercises `dec` only.
- Smoke: enc e05 of "test" -> 11B each side with newline
  (byte-identical hex both sides), 10B each side without
  (oracle==port==R8-port all three; M25-M30 enc moves nothing
  on tiny-e05, as E2/SHAPE arms only touch longer shapes).
- Preview (ALL 423 R8 rows redriven vs frozen R9 pair BEFORE
  campaign — preview_r9.log):
  - ZA-415: 415/415 still ZA; 0 flips.
  - REV-8: 8/8 still REV, all plen==raw (same lens).
- Headline: M31's refusal reverts to M30 dec = null-delta at
  preview; u6v closes 0 rows (0 bytes in tree). Full verdict
  needs the campaign (confirm the 423, watch for NEW rows
  elsewhere — revert + enc churn is exactly when strays appear).
- Next: 8-shard campaign, same pools/seeds, muts=48, workers=8
  (FLUSH3).
