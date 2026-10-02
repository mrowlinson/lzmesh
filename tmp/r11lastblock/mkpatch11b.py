#!/usr/bin/env python3
# mkpatch11b.py -- R11-LASTBLOCK outlined version: out-of-line noinline
# lz_u3_replay_eq() (room==ds replay-from-loop) + 4-line call site.
# v1 (inline duplicated loop) regressed matrix-shape decode 5-7% SEP with
# ZERO executed delta (Air n35 ab-std); cold-code layout pollution. This
# version keeps the 2.5KB outside lz_u3_replay's body.
import sys

P = "port/src/lzmesh_dec.c"

with open(P, "r") as f:
    src = f.read()

# --- 1. extract fast-loop region: locals comment through writeback ---
START = "        /* R10-TEXTDEC: recents + lane bitpos in locals."
END = ("        recent[0] = r0;\n"
       "        recent[1] = r1;\n"
       "        recent[2] = r2;\n"
       "        recent[3] = r3;\n")
assert src.count(START) == 1, "fast locals anchor"
assert src.count(END) == 1, "fast writeback anchor"
fast = src[src.index(START):src.index(END) + len(END)]
assert "for (ti = 0; ti < ss[0].n; ti++) {" in fast

# --- 2. derive helper body: dedent 8->4, fix room comments, add cap check ---
lines = fast.split("\n")
ded = []
for ln in lines:
    if ln.startswith("        "):
        ded.append(ln[4:])
    else:
        assert ln == "", "unexpected undented line %r" % ln[:40]
        ded.append(ln)
eq = "\n".join(ded)
fixes = [
    ("wblk<ds<room here, take<=ds-wblk<room-wblk after clamp",
     "wblk<ds<=room here (==: room==ds), take<=ds-wblk=room-wblk after clamp"),
    ("room checks dead: wblk<=ds<room,\n         * take<=ds-wblk<room-wblk",
     "room checks dead: wblk<=ds<=room (==),\n         * take<=ds-wblk=room-wblk"),
]
for old, new in fixes:
    assert eq.count(old) == 1, "comment fix: %r" % old[:40]
    eq = eq.replace(old, new)

ANCHOR = ("        take = (size_t)mlen;\n"
          "        if (take > (size_t)ds - wblk) {\n"
          "            take = (size_t)ds - wblk;\n"
          "        }\n"
          "        if ((size_t)d >= take) {")
assert eq.count(ANCHOR) == 1, "match clamp anchor"
CAP = ("        take = (size_t)mlen;\n"
       "        if (take > (size_t)ds - wblk) {\n"
       "            take = (size_t)ds - wblk;\n"
       "        }\n"
       "        /* R11-LASTBLOCK: room==ds cap-stop, generic match-leg\n"
       "         * wblk>=room check verbatim (same position AFTER\n"
       "         * dist/c13/mlen, so their FAILs keep precedence, same\n"
       "         * operands). With room==ds the other three cap checks\n"
       "         * are statically dead (lit legs see wblk<ds=room and\n"
       "         * take<=ds-wblk; match take<=ds-wblk=room-wblk); this\n"
       "         * one fires iff the lit leg exactly filled the block\n"
       "         * mid-token (S4.5 silent prefix, end checks skipped;\n"
       "         * recent/lanes dead: walker returns on cap_hit). */\n"
       "        if (wblk >= room) {\n"
       "            *out_n = room;\n"
       "            *cap_hit = 1;\n"
       "            return LZ_U3_OK;\n"
       "        }\n"
       "        if ((size_t)d >= take) {")
eq = eq.replace(ANCHOR, CAP)

# fixup: the R10 locals comment + writeback comment dedented with the rest;
# writeback tail in helper: keep writeback, then end checks + out_n.
WBTAIL = ("    recent[0] = r0;\n"
          "    recent[1] = r1;\n"
          "    recent[2] = r2;\n"
          "    recent[3] = r3;\n")
assert eq.count(WBTAIL) == 1, "helper writeback tail"
eq = eq.replace(WBTAIL, WBTAIL +
                "    /* End checks (replay tail verbatim; counters local). */\n"
                "    if (lz_u2_end_checks(ti, ss[0].n, lit_used, ss[2].n,\n"
                "                         len_used, ss[1].n, dist_used,\n"
                "                         ss[3].n, wblk,\n"
                "                         (size_t)ds) != LZ_U2_OK) {\n"
                "        return LZ_U3_FAIL;\n"
                "    }\n"
                "    *out_n = wblk;\n"
                "    return LZ_U3_OK;\n")

HELPER = """/* R11-LASTBLOCK: out-of-line room==ds replay-from-loop (exact-cap last
 * block). Loop = fast body + the single live cap-stop above; end checks
 * inline (counters local). noinline: v1's inline 257-line duplication
 * regressed matrix-shape decode 5-7% SEP with zero executed delta (Air
 * n35 ab-std) via cold-code layout pollution, so the 2.5KB stays out of
 * lz_u3_replay's body. Called once per exact-cap last block (census: 1
 * block/decode, exits via cap-stop, never end checks on corpus). Entry
 * state: lit_used0/wblk0 from pre-emit (len/dist unused before the loop).
 * recent[] success-writeback mirrors the fast leg (stale on FAIL/cap:
 * dead, walker returns, no resume); lanes bitpos never written back
 * (comp_block frame-local, unread after replay on every exit). */
static __attribute__((noinline)) int lz_u3_replay_eq(
    uint8_t *dst, size_t w_tot, size_t room, uint32_t ds,
    const struct lz_u3_ss *ss, struct lz_u3_lanes *lanes, uint32_t *recent,
    uint32_t lit_used0, size_t wblk0, size_t *out_n, int *cap_hit) {
    uint32_t ti;
    uint32_t lit_used = lit_used0;
    uint32_t len_used = (uint32_t)0;
    uint32_t dist_used = (uint32_t)0;
    size_t wblk = wblk0;
    /* Hoisted views (replay prologue subset; modes/fills excluded by the
     * call-site guard, so only ptr legs are re-homed here). */
    const uint8_t *tok_p = ss[0].p;
    const uint8_t *lit_p = ss[2].p;
    const uint8_t *dist_p = ss[3].p;
    uint32_t dist_n = ss[3].n;
    uint32_t lit_n = ss[2].n;
    size_t lit_bound =
        (size_t)ss[0].n + (size_t)lz_u2_round32(ss[2].n) - (size_t)1;
    const uint8_t *lane_p[8];
    size_t lane_cbits[8];
    size_t lane_cby[8];
    int fq;
    for (fq = 0; fq < 8; fq++) {
        if (lanes == NULL || lanes->l[fq].p == NULL ||
            lanes->l[fq].bs_end == NULL ||
            lanes->l[fq].bs_end < lanes->l[fq].p) {
            lane_p[fq] = NULL;
            lane_cbits[fq] = (size_t)0;
            lane_cby[fq] = (size_t)0;
        } else {
            lane_p[fq] = lanes->l[fq].p;
            lane_cby[fq] =
                (size_t)(lanes->l[fq].bs_end - lanes->l[fq].p);
            lane_cbits[fq] = lane_cby[fq] * (size_t)8;
        }
    }
    *out_n = (size_t)0;
    *cap_hit = 0;
""" + eq + "}\n\n"

# --- 3. insert helper before replay; add call site ---
REPLAY = "/* E1 replay (S4.3/u2 contract)."
assert src.count(REPLAY) == 1, "replay anchor"
src = src.replace(REPLAY, HELPER + REPLAY)

SITE = ("        recent[0] = r0;\n"
        "        recent[1] = r1;\n"
        "        recent[2] = r2;\n"
        "        recent[3] = r3;\n"
        "    } else {\n")
assert src.count(SITE) == 1, "call-site anchor"
CALL = ("        recent[0] = r0;\n"
        "        recent[1] = r1;\n"
        "        recent[2] = r2;\n"
        "        recent[3] = r3;\n"
        "    } else if (tok_mode != (uint32_t)1 && tok_p != NULL &&\n"
        "               lit_mode != (uint32_t)1 && lit_p != NULL &&\n"
        "               dist_mode != (uint32_t)1 && dist_p != NULL &&\n"
        "               lanes != NULL && room == (size_t)ds) {\n"
        "        /* R11-LASTBLOCK: out-of-line exact-cap leg (one call per\n"
        "         * last block; census tmp/r11lastblock: exact-cap text\n"
        "         * 11.8/12.8/20.6% + mixed 9.8/11.0/11.9% of tokens).\n"
        "         * Slack-cap decodes (bench n+64) never enter here. */\n"
        "        return lz_u3_replay_eq(dst, w_tot, room, ds, ss, lanes,\n"
        "                               recent, lit_used, wblk, out_n,\n"
        "                               cap_hit);\n"
        "    } else {\n")
src = src.replace(SITE, CALL)

with open(P, "w") as f:
    f.write(src)
print("patched OK (outlined)")
