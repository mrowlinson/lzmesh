#!/usr/bin/env python3
"""P17-pack implement S-SBSTASH (on top of S-ESC+S-SPLITSKIP). Asserts anchors."""
import sys

EDITS = [
    # ctx field
    ("    uint32_t bo;\n    uint32_t fo;\n    uint32_t payload;\n    uint32_t modes;\n} p16_huf_ctx;",
     "    uint32_t bo;\n    uint32_t fo;\n    uint32_t payload;\n    uint32_t modes;\n"
     "    uint8_t *sbb; /* P17-PACK S-SBSTASH: per-take sb stash (malloc/free) */\n"
     "} p16_huf_ctx;", 1),
    # measure entry init
    ("    if (lit == NULL || tok == NULL || len == NULL || dsym == NULL\n"
     "        || toks == NULL)\n        return 0u;\n    if (li != (size_t)litc",
     "    if (ctx != NULL)\n        ctx->sbb = NULL;\n"
     "    if (lit == NULL || tok == NULL || len == NULL || dsym == NULL\n"
     "        || toks == NULL)\n        return 0u;\n    if (li != (size_t)litc", 1),
    # measure sb loop: alloc + stash
    ("        for (t = start; t < end; t++) {\n            unsigned sb;\n"
     "            if (!toks[t].is_new)\n                continue;\n"
     "            sb = lzmesh_u3_sb_of(toks[t].dist);",
     "        /* P17-PACK S-SBSTASH: stash sb per NEW take for emit. */\n"
     "        if (ctx != NULL)\n"
     "            ctx->sbb = (distc == 0u) ? NULL : (uint8_t *)malloc(distc);\n"
     "        for (t = start; t < end; t++) {\n            unsigned sb;\n"
     "            if (!toks[t].is_new)\n                continue;\n"
     "            sb = lzmesh_u3_sb_of(toks[t].dist);\n"
     "            if (ctx != NULL && ctx->sbb != NULL && slot < distc)\n"
     "                ctx->sbb[slot] = (uint8_t)sb;", 1),
    # emit derive
    ("            lzmesh_u4_dist_split_nc(toks[t].dist, &sb, &low, &suf);\n"
     "            kk = slot % 8u;\n"
     "            /* P2-bitio: identical bit-OR via u35_put (was inline loop). */\n"
     "            lzmesh_u35_put(dst + bo + startb[kk], &pos[kk], suf, sb);",
     "            /* P17-PACK S-SBSTASH: sb stashed by measure; derive\n"
     "             * (low,suf) without sb_of (split_nc body sans clz).\n"
     "             * Guards fall back to split_nc (fail-safe). */\n"
     "            if (ctx != NULL && ctx->sbb != NULL && slot < distc) {\n"
     "                uint32_t d = toks[t].dist;\n"
     "                uint32_t base;\n"
     "                uint32_t tt;\n"
     "                sb = ctx->sbb[slot];\n"
     "                base = (sb >= 29u) ? 0u : (8u << sb);\n"
     "                tt = d + 7u - base;\n"
     "                low = (unsigned)(tt & 7u);\n"
     "                suf = tt >> 3;\n"
     "            } else {\n"
     "                lzmesh_u4_dist_split_nc(toks[t].dist, &sb, &low, &suf);\n"
     "            }\n"
     "            kk = slot % 8u;\n"
     "            /* P2-bitio: identical bit-OR via u35_put (was inline loop). */\n"
     "            lzmesh_u35_put(dst + bo + startb[kk], &pos[kk], suf, sb);", 1),
    # wrapper frees
    ("    if (hsz == 0u)\n        return 0u;\n    if (dst == NULL)\n        return hsz;\n"
     "    return p16_huf_emit(dst, dst_capacity, lit, li, tok, ti, len, eni,\n"
     "                        dsym, di, toks, start, end, litc, tokc, lenc,\n"
     "                        distc, ds, &ctx);",
     "    if (hsz == 0u) {\n        free(ctx.sbb);\n        return 0u;\n    }\n"
     "    if (dst == NULL) {\n        free(ctx.sbb);\n        return hsz;\n    }\n"
     "    { size_t hw = p16_huf_emit(dst, dst_capacity, lit, li, tok, ti,\n"
     "                               len, eni, dsym, di, toks, start, end,\n"
     "                               litc, tokc, lenc, distc, ds, &ctx);\n"
     "      free(ctx.sbb);\n      return hw; }", 1),
    # multi loop-2 frees
    ("                    if (hw == hsz) {\n                        s += hw;\n"
     "                        continue;\n                    }",
     "                    if (hw == hsz) {\n                        s += hw;\n"
     "                        free(p16c.sbb);\n"
     "                        continue;\n                    }", 1),
    ("                    if (hw == hsz) {\n                        s += hw;\n"
     "                        free(p16c.sbb);\n                        continue;\n"
     "                    }\n                }\n            }",
     "                    if (hw == hsz) {\n                        s += hw;\n"
     "                        free(p16c.sbb);\n                        continue;\n"
     "                    }\n                }\n"
     "                free(p16c.sbb); /* S-SBSTASH: gate-fail/hw-mismatch */\n"
     "            }", 1),
]


def main():
    path = sys.argv[1]
    src = open(path).read()
    for anchor, repl, want in EDITS:
        n = src.count(anchor)
        if n != want:
            print(f"ANCHOR-FAIL want={want} got={n}: {anchor[:70]!r}")
            sys.exit(1)
        src = src.replace(anchor, repl)
    open(path, "w").write(src)
    print(f"IMPL3-PATCHED {path} edits={len(EDITS)}")


main()
