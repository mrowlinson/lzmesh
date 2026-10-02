#!/usr/bin/env python3
# mkpatch11.py -- insert the R11-LASTBLOCK room==ds specialized loop into
# port/src/lzmesh_dec.c (worktree). The EQ loop is a mechanical copy of the
# R10 fast loop with (a) room-relation comments fixed for ==, (b) ONE added
# check: the generic match-leg `wblk>=room` cap-stop verbatim (same position
# AFTER dist/c13/mlen, same operands). Fast guard/body + generic untouched.
import sys

P = "port/src/lzmesh_dec.c"

with open(P, "r") as f:
    src = f.read()

# --- extract fast-loop region: locals through success writeback ---
START = "        /* R10-TEXTDEC: recents + lane bitpos in locals."
END = ("        recent[0] = r0;\n"
       "        recent[1] = r1;\n"
       "        recent[2] = r2;\n"
       "        recent[3] = r3;\n"
       "    } else {\n")
assert src.count(START) == 1, "fast locals anchor"
assert src.count(END) == 1, "fast end anchor"
si = src.index(START)
ei = src.index(END)
fast = src[si:ei]
assert "R10-TEXTDEC: recents + lane bitpos in locals" in fast
assert "for (ti = 0; ti < ss[0].n; ti++) {" in fast

# --- derive EQ copy: comment fixes for room==ds ---
eq = fast
fixes = [
    ("wblk<ds<room here, take<=ds-wblk<room-wblk after clamp",
     "wblk<ds<=room here (==: room==ds), take<=ds-wblk=room-wblk after clamp"),
    ("room checks dead: wblk<=ds<room,\n             * take<=ds-wblk<room-wblk",
     "room checks dead: wblk<=ds<=room (==),\n             * take<=ds-wblk=room-wblk"),
]
for old, new in fixes:
    assert eq.count(old) == 1, "comment fix anchor: %r" % old[:40]
    eq = eq.replace(old, new)

# --- insert the single cap-stop check after match take clamp ---
ANCHOR = ("            take = (size_t)mlen;\n"
          "            if (take > (size_t)ds - wblk) {\n"
          "                take = (size_t)ds - wblk;\n"
          "            }\n"
          "            if ((size_t)d >= take) {")
assert eq.count(ANCHOR) == 1, "match clamp anchor"
CAP = ("            take = (size_t)mlen;\n"
       "            if (take > (size_t)ds - wblk) {\n"
       "                take = (size_t)ds - wblk;\n"
       "            }\n"
       "            /* R11-LASTBLOCK: room==ds cap-stop, generic match-leg\n"
       "             * wblk>=room check verbatim (same position AFTER\n"
       "             * dist/c13/mlen, so their FAILs keep precedence, same\n"
       "             * operands). With room==ds the other three cap checks\n"
       "             * are statically dead (lit legs see wblk<ds=room and\n"
       "             * take<=ds-wblk; match take<=ds-wblk=room-wblk); this\n"
       "             * one fires iff the lit leg exactly filled the block\n"
       "             * mid-token (S4.5 silent prefix, end checks skipped;\n"
       "             * recent/lanes dead: walker returns on cap_hit). */\n"
       "            if (wblk >= room) {\n"
       "                *out_n = room;\n"
       "                *cap_hit = 1;\n"
       "                return LZ_U3_OK;\n"
       "            }\n"
       "            if ((size_t)d >= take) {")
eq = eq.replace(ANCHOR, CAP)

# --- EQ leg header + guard ---
HEADER = """    } else if (tok_mode != (uint32_t)1 && tok_p != NULL &&
               lit_mode != (uint32_t)1 && lit_p != NULL &&
               dist_mode != (uint32_t)1 && dist_p != NULL &&
               lanes != NULL && room == (size_t)ds) {
        /* R11-LASTBLOCK exact-cap leg: last block with room==ds takes the
         * fast body (same ptr-direct code as above) plus the single live
         * cap-stop above. Census tmp/r11lastblock: exact-cap text
         * 11.8/12.8/20.6% of tokens and mixed 9.8/11.0/11.9% sit in this
         * one block per decode (sole generic cause: ROOM, all other
         * guard clauses 0; block always exits via match-leg cap-stop,
         * never end checks). Slack-cap decodes (bench n+64) never enter
         * here. Fast guard/body above and generic below are untouched. */
"""
TAIL = "    } else {\n"
new_end = HEADER + eq + TAIL
src = src[:ei] + new_end + src[ei + len(END):]

with open(P, "w") as f:
    f.write(src)
print("patched OK: +%d lines" % (new_end.count("\n") - END.count("\n")))
