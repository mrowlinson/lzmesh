#!/usr/bin/env python3
"""R14-FULL GOLDEN-7: staged vec-r14 bytes vs Q15 filed JSON hex + ANSWERS shas."""
import json, hashlib

ROOT = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
Q = f"{ROOT}/tmp/queryprobe/q15"
V = f"{ROOT}/tmp/testlane/vec-r14"

ANS = {
    "e5": "7294a0f509c2156d098ecd33cc0ac1017eb7b687a0e3709f5831f3e165db7c4d",
    "h1": "71f3b152e01f5b8ca04f7b18e8c628b481b526066267ad91dd5989784c1fc221",
    "r43": "b8b3f3e11de0ea995be7390af44b02215369a0a42b00c3e1ea84318dabb29bad",
    "d8": "c8f23ec5b45a29674f2175ddd62c159e797acede404a2e28bdd083b1c9f4f82c",
    "d9": "ce84bc6ac7587695b6fa9e8e6a30fead59e46ba40bdfc4aaa7e89b00abc44efc",
    "t5a": "534a39706ee985bae5e68b8d7da2192a735c0d64c9331144e5c05450a32c4d7e",
    # NOTE: ANSWERS.md L106 prints 65 hex chars (extra 'a', ...8eaaac...);
    # JSON t5b.sha256 (64 chars, ...8eaac...) == sha(staged) exactly. L106 typo.
    "t5b": "33deeada8eaac3f426397a01d2d1a61153f673ecf07c4cd16793b9f9e4b55431",
}
J = {}
for fn in ("res_q15_p.json", "res_q15_q.json", "res_q15_r.json",
           "res_q15_s.json", "res_q15_t.json"):
    J.update(json.load(open(f"{Q}/{fn}")))

def gold_hex(v):
    d = J[{"e5": "e5", "h1": "h1", "r43": "r43", "d8": "d8",
           "d9": "d9", "t5a": "t5a", "t5b": "t5b"}[v]]
    return d.get("hex") or d.get("out_hex") or d.get("gold_hex")

ok = 0
for v in ("e5", "h1", "r43", "d8", "d9", "t5a", "t5b"):
    ib = open(f"{V}/{v}.in", "rb").read()
    gb = open(f"{V}/{v}.gold", "rb").read()
    jib = bytes.fromhex(J[{"e5": "e5", "h1": "h1", "r43": "r43", "d8": "d8",
                           "d9": "d9", "t5a": "t5a", "t5b": "t5b"}[v]]["in_hex"])
    jgb = bytes.fromhex(gold_hex(v))
    in_ok = ib == jib
    gold_ok = gb == jgb
    sha_ok = hashlib.sha256(gb).hexdigest() == ANS[v]
    print(f"{v}: in={len(ib)}B {'IN-MATCH' if in_ok else 'IN-DRIFT'} "
          f"gold={len(gb)}B {'GOLD-MATCH' if gold_ok else 'GOLD-DRIFT'} "
          f"sha={'MATCH' if sha_ok else 'SHA-DRIFT'} {hashlib.sha256(gb).hexdigest()[:8]}…")
    ok += in_ok and gold_ok and sha_ok
print(f"GOLDEN-7: {ok}/7")
raise SystemExit(0 if ok == 7 else 1)
