# PLAN E6fc9 — DEPLOYE CR map
- tail obs: FINDINGS.md 5612 lines, ends CR-1321 complete. FIRST new = CR-1322.
- appended bytes = "\n" + DRAFT.md bytes (leading blank separates from CR-1321 block).
- CR-1322 runtime inventory (a)
- CR-1323 26.5 symbol census, zeros hold (b)
- CR-1324 battery core A/B/D + contrast P (c1, falsification)
- CR-1325 battery aux C/E/F/G/H/S/X1 + score (c2)
- CR-1326 DEPLOY-FLOOR verdict (d)
- CR-1327 port-constraint table (e)
- CR-1328 ruled-out kill-map (f)
- CR-1329 port-harness MUSTs (g)
- LAST_CR = CR-1329. CLAUSES = 8.
- append method: single bash, 9 heredoc blocks (blank+header, then CR-1322..CR-1329),
  python3 os.fsync between blocks. append-only, no overwrite, no renumber.
- verify: read_file o5613 l70 (expect 63 lines: blank + 62 draft lines, EOF 5675).
