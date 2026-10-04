#!/usr/bin/env python3
"""mk_best.py — enc_tip.c -> enc_best.c (R20 bestcall fat census, Q3).

Rename-wrap: duel fns (m4/t4/j3: calls+wins), rep fns (calls+have),
extend (need x delta-len histogram), force-ternary counter.
Read-only probes; recon gates EXACT.
Usage: mk_best.py <enc_tip.c> <enc_best.c>
"""
import re
import sys

SRC, DST = sys.argv[1], sys.argv[2]
s = open(SRC).read()

GLOBALS = r'''
/* R20-BEST (memo bestcall census; read-only, bytes-neutral). */
static unsigned long long r20_b_m4_c, r20_b_m4_w;
static unsigned long long r20_b_t4_c, r20_b_t4_w;
static unsigned long long r20_b_j3_c, r20_b_j3_w;
static unsigned long long r20_b_rep_c, r20_b_rep_w;
static unsigned long long r20_b_rep0_c, r20_b_rep0_w;
static unsigned long long r20_b_rep1_c, r20_b_rep1_w;
static unsigned long long r20_b_force;
static unsigned long long r20_b_ext_c, r20_b_ext_fail;
static unsigned long long r20_b_ext_d[7];
static __attribute__((destructor)) void r20_breport(void) {
    int i;
    fprintf(stderr, "R20BEST m4_c=%llu m4_w=%llu t4_c=%llu t4_w=%llu j3_c=%llu j3_w=%llu\n",
        r20_b_m4_c, r20_b_m4_w, r20_b_t4_c, r20_b_t4_w, r20_b_j3_c, r20_b_j3_w);
    fprintf(stderr, "R20BEST rep_c=%llu rep_w=%llu rep0_c=%llu rep0_w=%llu rep1_c=%llu rep1_w=%llu force=%llu\n",
        r20_b_rep_c, r20_b_rep_w, r20_b_rep0_c, r20_b_rep0_w, r20_b_rep1_c, r20_b_rep1_w, r20_b_force);
    fprintf(stderr, "R20BEST ext_c=%llu ext_fail=%llu\n", r20_b_ext_c, r20_b_ext_fail);
    for (i = 0; i < 7; i++)
        fprintf(stderr, "R20BEST ext_d%d=%llu\n", i, r20_b_ext_d[i]);
}
'''

s = s.replace("#define LZMESH_U2_EMPTY 0xFFFFFFFFu\n",
              "#define LZMESH_U2_EMPTY 0xFFFFFFFFu\n" + GLOBALS, 1)


def wrap(fname, firstline, rettype, call_extra, win_extra=""):
    """Rename def fname->fname_inner; append counting wrapper after def."""
    global s
    assert s.count(firstline) == 1, fname
    i = s.index(firstline)
    j = s.index("{", i)
    head = s[i:j]
    # param names
    inside = head[head.index("(") + 1:]
    names = []
    for p in inside.split(","):
        p = p.strip().split()
        if not p:
            continue
        nm = re.sub(r"\[.*\]", "", p[-1]).strip().lstrip("*").rstrip(")")
        names.append(nm)
    # brace-match def close
    depth, k = 0, j
    while True:
        if s[k] == "{":
            depth += 1
        elif s[k] == "}":
            depth -= 1
            if depth == 0:
                break
        k += 1
    body = s[i:k + 1]
    inner = body.replace(fname + "(", fname + "_inner(", 1)
    call = fname + "_inner(" + ", ".join(names) + ")"
    sig = head.strip()
    wrapper = ("\n%s {\n    %s\n    %s _r = %s;\n    %s\n    return _r;\n}\n"
               % (sig, call_extra, rettype, call, win_extra))
    s = s[:i] + inner + wrapper + s[k + 1:]


WIN = "if (_r) %s++;"
wrap("lzmesh_m4_rep_win", "static int lzmesh_m4_rep_win(uint32_t clen, uint32_t cdist,",
     "int", "r20_b_m4_c++;", WIN % "r20_b_m4_w")
wrap("lzmesh_t4_hash_win", "static int lzmesh_t4_hash_win(int level, uint32_t hlen, uint32_t hdist,",
     "int", "r20_b_t4_c++;", WIN % "r20_b_t4_w")
wrap("lzmesh_j3_p2_win", "static int lzmesh_j3_p2_win(uint32_t clen, uint32_t cdist,",
     "int", "r20_b_j3_c++;", WIN % "r20_b_j3_w")
wrap("lzmesh_u37_rep_best", "static inline __attribute__((always_inline)) int\nlzmesh_u37_rep_best(const uint8_t *src, size_t size, size_t pos,",
     "int", "r20_b_rep_c++;", WIN % "r20_b_rep_w")
wrap("lzmesh_u37_rep_best_r0", "static inline __attribute__((always_inline)) int\nlzmesh_u37_rep_best_r0(const uint8_t *src, size_t size, size_t pos,",
     "int", "r20_b_rep0_c++;", WIN % "r20_b_rep0_w")
wrap("lzmesh_u37_rep_best_r1", "static inline __attribute__((always_inline)) int\nlzmesh_u37_rep_best_r1(const uint8_t *src, size_t size, size_t pp,",
     "int", "r20_b_rep1_c++;", WIN % "r20_b_rep1_w")

# extend: rename-wrap with (need, delta) histogram; needs `need` param.
EXT_ANC = "lzmesh_u37_extend(const uint8_t *src, size_t size,"
assert s.count(EXT_ANC) == 1
i = s.index(EXT_ANC)
i = s.rindex("static inline", 0, i)
j = s.index("{", i)
head = s[i:j]
names = []
for p in head[head.index("(") + 1:].split(","):
    p = p.strip().split()
    if p:
        names.append(re.sub(r"\[.*\]", "", p[-1]).strip().lstrip("*").rstrip(")"))
depth, k = 0, j
while True:
    if s[k] == "{":
        depth += 1
    elif s[k] == "}":
        depth -= 1
        if depth == 0:
            break
    k += 1
body = s[i:k + 1]
inner = body.replace("lzmesh_u37_extend(", "lzmesh_u37_extend_inner(", 1)
call = "lzmesh_u37_extend_inner(" + ", ".join(names) + ")"
sig = head.strip()
ext_extra = ("r20_b_ext_c++;\n    uint32_t _r = %s;\n"
             "    if (_r < need) r20_b_ext_fail++;\n"
             "    else { uint32_t _d = _r - need;\n"
             "        r20_b_ext_d[_d <= 1u ? 0 : (_d <= 3u ? 1 : (_d <= 7u ? 2 : (_d <= 15u ? 3 : (_d <= 31u ? 4 : (_d <= 63u ? 5 : 6)))))]++; }\n"
             "    return _r;" % call)
wrapper = "\n%s {\n    %s\n}\n" % (sig, ext_extra)
s = s[:i] + inner + wrapper + s[k + 1:]

# force-ternary: count r0 force-leg taken.
F_ANC = ("                        && (r0len >= clen\n"
         "                            || (r0dist == 1u && level != 9))\n"
         "                        ? 1\n")
assert s.count(F_ANC) == 1, "force"
s = s.replace(F_ANC, F_ANC.replace("? 1\n", "? (r20_b_force++, 1)\n"), 1)

open(DST, "w").write(s)
print("best patched OK")
