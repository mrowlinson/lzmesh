
### Gap07B5 evidence (G07B5E)
CR-1171 gap07b5 design 84-cells pred-deck harness. [MEASURED]
- battery T2/T1/C9 predictor FRESH 84 cells B5-001..084. waves W1-trail12 W2-U3census8 W3-caps8 W4-Tformula-spend10 W5-RUNPER8-8 W6-U256-6 W7-S256text8 W8-C9SBE8 W9-rejoin6 W10-T1SRCE10.
- pred-deck PREDICTIONS.md committed BEFORE probes 289-lines sha59ef26da-pre-run 22805B.
- harness.py own ctypes dlopen /usr/lib/libcompression.dylib NULL-scratch. parser own S2.8-walk + S2.5-footer.
- MOK def dec_len==in_len AND bytes-equal. 84/84 MOK PASS nfail=0. transcripts run.log-85-lines + run_stdout.txt.
- results.jsonl 84-rows walks+footers+sha. analysis.txt 602-lines. GAP07B5.md 196-lines.
- seed-bug gen_U seed|1 aliases 2/3→3. B5-018/019 duplicate-input identical-sha = determinism-control not variance. all other seeds distinct.
- proxy px=tok+len+lit+5*dist. PROXY-flag throughout: true-S5.4b-spend iff len-counts-bytes.
- avg-match-proxy (ds-lit)/tok incl-term-len2-negligible. newdist-frac dist/tok.
- leg host27 single-build. no-lldb black-box-sufficed.
