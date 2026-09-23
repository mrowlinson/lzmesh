/* l9diff_enc: L9-vs-L5 byte-compare + framing walk + RAW/REPEAT token dump.
 * Own clean-room harness. Links only against system libcompression.
 * Usage: l9diff_enc <inputfile> [prefix-for-outputs]
 * Encodes with 0xE05 (L5) and 0xE09 (L9), walks framing, compares bytes.
 * Exit 0 always (unless IO fail); prints machine-parseable report.
 */
#include <compression.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#ifndef COMPRESSION_LZMESH
#define COMPRESSION_LZMESH ((compression_algorithm)0xE05)
#endif
#define ALG_L5 ((compression_algorithm)0xE05)
#define ALG_L9 ((compression_algorithm)0xE09)
#define ALG_L0 ((compression_algorithm)0xE00)
#define ALG_L1 ((compression_algorithm)0xE01)

static uint16_t rd16(const uint8_t *p) { return (uint16_t)(p[0] | (p[1] << 8)); }
static uint32_t rd32(const uint8_t *p) {
    return (uint32_t)p[0] | ((uint32_t)p[1] << 8) | ((uint32_t)p[2] << 16) | ((uint32_t)p[3] << 24);
}

typedef struct {
    int tag; /* 0 raw, 1 comp */
    uint32_t decoded;
    uint16_t bitoff, footoff;
    size_t blklen;
    size_t pos;
    /* footer (comp only, if parseable) */
    int fok;
    uint16_t flags, tcnt, lencnt, litcnt, dcnt;
    int m_lit, m_tok, m_len, m_dis;
} Block;

/* Walk framing per S2.8. Returns nblocks, fills out (cap), sets *term_ok, *sumdec, *walkerr. */
static int walk(const uint8_t *s, size_t n, Block *out, int cap,
                int *term_ok, uint64_t *sumdec, int *walkerr, size_t *termpos) {
    size_t pos = 0;
    int nb = 0;
    uint64_t sum = 0;
    *term_ok = 0; *walkerr = 0; *termpos = 0;
    while (1) {
        if (pos >= n) { *walkerr = 1; break; } /* ran out, no terminator */
        uint8_t tag = s[pos];
        if (tag == 0xFF) { *term_ok = 1; *termpos = pos; break; }
        if (tag == 0x00) {
            if (pos + 5 > n) { *walkerr = 2; break; }
            uint32_t d = rd32(s + pos + 1);
            if (nb < cap) {
                out[nb].tag = 0; out[nb].decoded = d; out[nb].pos = pos;
                out[nb].blklen = 5 + (size_t)d; out[nb].fok = 0;
            }
            nb++;
            sum += d;
            pos += 5 + (size_t)d;
        } else if (tag == 0x01) {
            if (pos + 9 > n) { *walkerr = 3; break; }
            uint32_t d = rd32(s + pos + 1);
            uint16_t bo = rd16(s + pos + 5);
            uint16_t fo = rd16(s + pos + 7);
            if (nb < cap) {
                Block *b = &out[nb];
                b->tag = 1; b->decoded = d; b->bitoff = bo; b->footoff = fo;
                b->pos = pos; b->blklen = (size_t)fo + 10; b->fok = 0;
                if (pos + (size_t)fo + 10 <= n) {
                    const uint8_t *f = s + pos + fo;
                    b->flags = rd16(f); b->tcnt = rd16(f + 2);
                    b->lencnt = rd16(f + 4); b->litcnt = rd16(f + 6);
                    b->dcnt = rd16(f + 8);
                    b->m_lit = b->flags & 7; b->m_tok = (b->flags >> 3) & 7;
                    b->m_len = (b->flags >> 6) & 7; b->m_dis = (b->flags >> 9) & 7;
                    b->fok = 1;
                }
            }
            nb++;
            sum += d;
            pos += (size_t)fo + 10;
        } else { *walkerr = 4; break; }
        if (nb > 100000) { *walkerr = 5; break; }
    }
    *sumdec = sum;
    return nb;
}

static const char *mname(int m) {
    switch (m) {
    case 0: return "RAW"; case 1: return "REPEAT"; case 2: return "HUFF";
    default: return "RSV";
    }
}

/* Dump RAW/REPEAT substream bytes + token parse for one compressed block. */
static void dump_block_detail(const uint8_t *s, size_t n, const Block *b, const char *lbl) {
    if (b->tag != 1 || !b->fok) return;
    size_t base = b->pos;
    printf("  [%s blk@%zu] dec=%u bo=%u fo=%u flags=0x%04x modes=%s/%s/%s/%s counts t=%u len=%u lit=%u dis=%u\n",
           lbl, base, b->decoded, b->bitoff, b->footoff, b->flags,
           mname(b->m_lit), mname(b->m_tok), mname(b->m_len), mname(b->m_dis),
           b->tcnt, b->lencnt, b->litcnt, b->dcnt);
    /* byte region cursor */
    size_t cur = base + 9;
    size_t bend = base + b->bitoff;
    const uint8_t *litp = NULL, *tokp = NULL, *lenp = NULL, *disp = NULL;
    size_t litn = 0, tokn = 0, lenn = 0, disn = 0;
    int modes[4] = {b->m_lit, b->m_tok, b->m_len, b->m_dis};
    uint16_t cnts[4] = {b->litcnt, b->tcnt, b->lencnt, b->dcnt};
    const uint8_t **ptrs[4] = {&litp, &tokp, &lenp, &disp};
    size_t *ns[4] = {&litn, &tokn, &lenn, &disn};
    for (int i = 0; i < 4; i++) {
        if (cnts[i] == 0) { *ns[i] = 0; *ptrs[i] = NULL; continue; }
        if (modes[i] == 0) { *ns[i] = cnts[i]; *ptrs[i] = s + cur; cur += cnts[i]; }
        else if (modes[i] == 1) { *ns[i] = 1; *ptrs[i] = s + cur; cur += 1; }
        else { *ns[i] = 0; *ptrs[i] = NULL; }
    }
    printf("  [%s blk@%zu] byteregion cursor_end=%zu expected_end=%zu %s\n",
           lbl, base, cur, bend, cur == bend ? "EXACT" : "MISMATCH");
    if (litp && litn) {
        printf("  [%s] lit(%s,%u):", lbl, mname(b->m_lit), b->litcnt);
        size_t show = litn > 64 ? 64 : litn;
        for (size_t i = 0; i < show; i++) printf(" %02x", litp[i]);
        if (litn > 64) printf(" ...(%zu total)", litn);
        printf("\n");
    }
    if (tokp && tokn) {
        printf("  [%s] tok(%s,%u):", lbl, mname(b->m_tok), b->tcnt);
        size_t show = tokn > 64 ? 64 : tokn;
        for (size_t i = 0; i < show; i++) printf(" %02x", tokp[i]);
        if (tokn > 64) printf(" ...(%zu total)", tokn);
        printf("\n");
        /* token field parse (needs lengths for escapes; do best effort) */
        size_t li = 0; /* index into lenp (RAW) */
        int rep_ok = (b->m_len == 0 && lenp) || (b->m_len == 1 && lenp);
        uint32_t distinct_note = 0;
        (void)distinct_note;
        size_t ntok = (b->m_tok == 1) ? b->tcnt : tokn;
        if (ntok > 40) { printf("  [%s] tokparse: %zu tokens, showing first 40\n", lbl, ntok); ntok = 40; }
        for (size_t i = 0; i < ntok; i++) {
            uint8_t t = (b->m_tok == 1) ? tokp[0] : tokp[i];
            int lit_s = (t >> 6) & 3, nd = (t >> 5) & 1;
            if (nd) {
                int ls = t & 31;
                printf("  [%s] t[%zu]=%02x lit=%d nd=1 len5=%d%s", lbl, i, t, lit_s, ls,
                       ls == 31 ? "(ESC)" : "");
                if (lit_s == 3 || ls == 31) {
                    if (!rep_ok) printf(" lengths#%s-unreadable", mname(b->m_len));
                    else {
                        /* walk escapes */
                        if (lit_s == 3) {
                            if (b->m_len == 1) printf(" litExtra=REPEAT(%02x)", lenp[0]);
                            else if (li < lenn) {
                                uint8_t e = lenp[li++];
                                if (e == 255 && li + 4 <= lenn) {
                                    uint32_t v = rd32(lenp + li); li += 4;
                                    printf(" litExtra=255->u32=%u", v);
                                } else printf(" litExtra=%u", e);
                            } else printf(" litExtra=OVERRUN");
                        }
                        if (ls == 31) {
                            if (b->m_len == 1) printf(" lenExtra=REPEAT(%02x)", lenp[0]);
                            else if (li < lenn) {
                                uint8_t e = lenp[li++];
                                if (e == 255 && li + 4 <= lenn) {
                                    uint32_t v = rd32(lenp + li); li += 4;
                                    printf(" lenExtra=255->u32=%u", v);
                                } else printf(" lenExtra=%u", e);
                            } else printf(" lenExtra=OVERRUN");
                        }
                    }
                }
                printf("\n");
            } else {
                int rep = (t >> 3) & 3, ls = t & 7;
                printf("  [%s] t[%zu]=%02x lit=%d nd=0 rep=%d len3=%d%s", lbl, i, t, lit_s, rep, ls,
                       ls == 7 ? "(ESC)" : "");
                if (lit_s == 3 || ls == 7) {
                    if (!rep_ok) printf(" lengths#%s-unreadable", mname(b->m_len));
                    else {
                        if (lit_s == 3) {
                            if (b->m_len == 1) printf(" litExtra=REPEAT(%02x)", lenp[0]);
                            else if (li < lenn) {
                                uint8_t e = lenp[li++];
                                if (e == 255 && li + 4 <= lenn) {
                                    uint32_t v = rd32(lenp + li); li += 4;
                                    printf(" litExtra=255->u32=%u", v);
                                } else printf(" litExtra=%u", e);
                            } else printf(" litExtra=OVERRUN");
                        }
                        if (ls == 7) {
                            if (b->m_len == 1) printf(" lenExtra=REPEAT(%02x)", lenp[0]);
                            else if (li < lenn) {
                                uint8_t e = lenp[li++];
                                if (e == 255 && li + 4 <= lenn) {
                                    uint32_t v = rd32(lenp + li); li += 4;
                                    printf(" lenExtra=255->u32=%u", v);
                                } else printf(" lenExtra=%u", e);
                            } else printf(" lenExtra=OVERRUN");
                        }
                    }
                }
                printf("\n");
            }
        }
    }
    if (lenp && lenn && b->m_len != 2) {
        printf("  [%s] lenbytes(%s,%u):", lbl, mname(b->m_len), b->lencnt);
        size_t show = lenn > 64 ? 64 : lenn;
        for (size_t i = 0; i < show; i++) printf(" %02x", lenp[i]);
        if (lenn > 64) printf(" ...(%zu total)", lenn);
        printf("\n");
    }
    if (disp && disn && b->m_dis != 2) {
        printf("  [%s] dis(%s,%u):", lbl, mname(b->m_dis), b->dcnt);
        size_t show = disn > 32 ? 32 : disn;
        for (size_t i = 0; i < show; i++) {
            uint8_t sb = disp[i];
            printf(" %02x(sb=%d,low=%d)", sb, sb >> 3, sb & 7);
        }
        if (disn > 32) printf(" ...(%zu total)", disn);
        printf("\n");
    }
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: %s <input> [outprefix]\n", argv[0]); return 2; }
    const char *inpath = argv[1];
    const char *outpre = argc >= 3 ? argv[2] : NULL;
    FILE *f = fopen(inpath, "rb");
    if (!f) { perror("fopen in"); return 2; }
    fseek(f, 0, SEEK_END); long inlen = ftell(f); fseek(f, 0, SEEK_SET);
    uint8_t *in = malloc(inlen > 0 ? (size_t)inlen : 1);
    if (inlen > 0 && fread(in, 1, (size_t)inlen, f) != (size_t)inlen) { perror("fread"); return 2; }
    fclose(f);
    size_t enc_cap = (size_t)inlen + 4096 + (size_t)inlen / 10;
    if (enc_cap < 64) enc_cap = 64;
    uint8_t *e5 = malloc(enc_cap), *e9 = malloc(enc_cap);
    size_t n5 = compression_encode_buffer(e5, enc_cap, in, (size_t)inlen, NULL, ALG_L5);
    size_t n9 = compression_encode_buffer(e9, enc_cap, in, (size_t)inlen, NULL, ALG_L9);
    printf("input=%s inlen=%ld enc5=%zu enc9=%zu delta=%ld\n",
           inpath, inlen, n5, n9, (long)n9 - (long)n5);
    if (n5 == 0 || n9 == 0) {
        printf("ENCODE_FAIL e5=%zu e9=%zu\n", n5, n9);
        return 0;
    }
    if (outpre) {
        char p[1024];
        snprintf(p, sizeof p, "%s.e5", outpre);
        FILE *o = fopen(p, "wb"); if (o) { fwrite(e5, 1, n5, o); fclose(o); }
        snprintf(p, sizeof p, "%s.e9", outpre);
        o = fopen(p, "wb"); if (o) { fwrite(e9, 1, n9, o); fclose(o); }
    }
    /* byte compare */
    size_t minn = n5 < n9 ? n5 : n9;
    size_t firstdiff = minn;
    for (size_t i = 0; i < minn; i++) {
        if (e5[i] != e9[i]) { firstdiff = i; break; }
    }
    int identical = (n5 == n9 && firstdiff == minn);
    printf("identical=%d firstdiff=%s", identical, identical ? "-" : "");
    if (!identical) {
        if (firstdiff < minn) printf("%zu (e5=%02x e9=%02x)", firstdiff, e5[firstdiff], e9[firstdiff]);
        else printf("len-mismatch-only(min=%zu)", minn);
    }
    printf("\n");
    /* walks */
    static Block b5[4096], b9[4096];
    int t5, t9, w5, w9; uint64_t s5, s9; size_t tp5, tp9;
    int nb5 = walk(e5, n5, b5, 4096, &t5, &s5, &w5, &tp5);
    int nb9 = walk(e9, n9, b9, 4096, &t9, &s9, &w9, &tp9);
    printf("walk5: nblocks=%d term=%d walkerr=%d sumdec=%llu termpos=%zu lastbyte=%s\n",
           nb5, t5, w5, (unsigned long long)s5, tp5,
           (t5 && tp5 + 1 == n5) ? "EXACT" : "OFF");
    printf("walk9: nblocks=%d term=%d walkerr=%d sumdec=%llu termpos=%zu lastbyte=%s\n",
           nb9, t9, w9, (unsigned long long)s9, tp9,
           (t9 && tp9 + 1 == n9) ? "EXACT" : "OFF");
    printf("sumcheck5=%s sumcheck9=%s\n",
           (w5 == 0 && t5 && s5 == (uint64_t)inlen) ? "OK" : "FAIL",
           (w9 == 0 && t9 && s9 == (uint64_t)inlen) ? "OK" : "FAIL");
    /* block lists (brief) */
    int show = nb5 > 20 ? 20 : nb5;
    for (int i = 0; i < show; i++)
        printf("  b5[%d] %s pos=%zu dec=%u blklen=%zu\n", i,
               b5[i].tag ? "COMP" : "RAW", b5[i].pos, b5[i].decoded, b5[i].blklen);
    if (nb5 > 20) printf("  b5[... %d total]\n", nb5);
    show = nb9 > 20 ? 20 : nb9;
    for (int i = 0; i < show; i++)
        printf("  b9[%d] %s pos=%zu dec=%u blklen=%zu\n", i,
               b9[i].tag ? "COMP" : "RAW", b9[i].pos, b9[i].decoded, b9[i].blklen);
    if (nb9 > 20) printf("  b9[... %d total]\n", nb9);
    /* first differing block (by block index, comparing block bytes) */
    if (!identical) {
        int nbm = nb5 < nb9 ? nb5 : nb9;
        int fdblk = -1;
        for (int i = 0; i < nbm; i++) {
            size_t p5 = b5[i].pos, p9 = b9[i].pos;
            size_t l5 = b5[i].blklen, l9 = b9[i].blklen;
            size_t lm = l5 < l9 ? l5 : l9;
            if (l5 != l9) { fdblk = i; break; }
            if (p5 + l5 > n5 || p9 + l9 > n9) { fdblk = i; break; }
            if (memcmp(e5 + p5, e9 + p9, lm) != 0) { fdblk = i; break; }
        }
        if (fdblk < 0 && nb5 != nb9) fdblk = nbm;
        printf("firstdiffblock=%d\n", fdblk);
    }
    /* detail dumps for small block counts */
    if (nb5 <= 8 && nb9 <= 8) {
        for (int i = 0; i < nb5; i++) dump_block_detail(e5, n5, &b5[i], "L5");
        for (int i = 0; i < nb9; i++) dump_block_detail(e9, n9, &b9[i], "L9");
    } else if (!identical) {
        /* dump first differing block only */
        int nbm = nb5 < nb9 ? nb5 : nb9;
        for (int i = 0; i < nbm; i++) {
            size_t l5 = b5[i].blklen, l9 = b9[i].blklen;
            size_t lm = l5 < l9 ? l5 : l9;
            int diff = (l5 != l9) ||
                (b5[i].pos + l5 <= n5 && b9[i].pos + l9 <= n9 &&
                 memcmp(e5 + b5[i].pos, e9 + b9[i].pos, lm) != 0);
            if (diff) {
                dump_block_detail(e5, n5, &b5[i], "L5");
                dump_block_detail(e9, n9, &b9[i], "L9");
                break;
            }
        }
    }
    /* roundtrip verify */
    uint8_t *dec = malloc(inlen > 0 ? (size_t)inlen : 1);
    size_t d5 = compression_decode_buffer(dec, (size_t)inlen, e5, n5, NULL, COMPRESSION_LZMESH);
    int ok5 = (d5 == (size_t)inlen && (inlen == 0 || memcmp(dec, in, (size_t)inlen) == 0));
    size_t d9 = compression_decode_buffer(dec, (size_t)inlen, e9, n9, NULL, COMPRESSION_LZMESH);
    int ok9 = (d9 == (size_t)inlen && (inlen == 0 || memcmp(dec, in, (size_t)inlen) == 0));
    printf("roundtrip5=%d(%zu) roundtrip9=%d(%zu)\n", ok5, d5, ok9, d9);
    free(in); free(e5); free(e9); free(dec);
    return 0;
}
