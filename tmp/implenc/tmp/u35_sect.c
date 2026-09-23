/* === SHAPE-H1 single-terminator lit-HUF, level 1 only (owner: u35) ===
 * pack9: closes h1 (HUF-payload gap). Input: L1-no-take-certified
 * (no repeated triple anywhere -> max ml 2 < 4 <= fresh floor (3,7];
 * no rep0-2B head at P<=257 (step1-zone takes; P>=258 always MISS:
 * even P unvis, odd P has S=P-1 even>=258 unvis; P>=513 S never
 * VIS); L1 probes rep0 + single-hash only, no lazy). Parse FORCED:
 * single token 0xc0 (lit-esc + rep0 mc0) + overhang-2 terminator
 * (u29 precedent, S5.3.a, G-TERM clamp): lits = input bytes
 * (1 pre + n-1), tc1 dc0 litc==ds. lit-HUF via pack1 solver
 * (ORACLE-IDENTICAL lengths, pack9 probe; u4 solver diverges on
 * ties — never use here), kept iff bits<8n (S5.5); header =
 * 11x3b meta + 32b bitmap (lane0, no-align: h1-PROVEN) + used vals
 * dealt i%8; 510 syms input-order dealt i%8 (h1-PROVEN); pads all 0
 * (distc=0 PAD1=0; B-TAB-listed (lastL,k) DECLINED: L00-ambiguity
 * containment, U35-BTAB); index via pack1_index_pack; footer
 * (1,lc_exp,n,0) + END. tok single-c0 REPEAT; len single-symbol
 * bytes-tested (all-eq->REPEAT else RAW: h1 5B RAW-PROVEN).
 * Emit takes level (re-certifies: never diverges from want).
 * Caps: n<=4096 (U35-NCAP, O(n^2) triple cert). Open (u34):
 * L5/L9 no-take certs, B-TAB-listed lanes (U3 discriminator),
 * meta-degenerate (E-B6), general HUF scheduler. PERF: O(n^2)
 * cert + O(n) emit, two-pass direct-to-dst (no lane bufs);
 * stack ~1.5KB. */
#define LZMESH_U35_NCAP 4096u
#define LZMESH_U35_P1VIS_MAX 257u

/* No repeated triple anywhere (max ml<=2). O(n^2); n<=NCAP. */
static int lzmesh_u35_no_triple(const uint8_t *s, size_t n) {
    size_t i, j;
    if (s == NULL || n > LZMESH_U35_NCAP)
        return 0;
    if (n < 3u)
        return 1;
    for (i = 0u; i + 2u < n; i++) {
        for (j = 0u; j < i; j++) {
            if (s[j] == s[i] && s[j + 1u] == s[i + 1u]
                && s[j + 2u] == s[i + 2u])
                return 0;
        }
    }
    return 1;
}

/* No rep0-2B head in the L1 step1-take zone (P<=257). Heads at P>=258
 * always MISS (P/S parity, Q28 chain, anchor 1 fixed: no takes to
 * shift it). P==0 impossible (needs s[-1]). */
static int lzmesh_u35_no_rep_take(const uint8_t *s, size_t n) {
    size_t p;
    if (s == NULL)
        return 0;
    if (n < 3u)
        return 1;
    for (p = 1u; p + 1u < n; p++) {
        if (s[p - 1u] == s[p] && s[p] == s[p + 1u]) {
            if (p <= (size_t)LZMESH_U35_P1VIS_MAX)
                return 0;
        }
    }
    return 1;
}

static int lzmesh_u35_cert(const uint8_t *s, size_t n) {
    if (n < 4u || n > LZMESH_U35_NCAP)
        return 0;
    if (!lzmesh_u35_no_triple(s, n))
        return 0;
    return lzmesh_u35_no_rep_take(s, n);
}

/* Lengths + codes + vals + per-lane bit counts. Caller bufs: lens[256],
 * codes[256], mlens[11], mcodes[11], vals[256]. Returns 1 with *used,
 * bitc[8], *ctot on full success, else 0. */
static int lzmesh_u35_lengths(const uint8_t *s, size_t n, uint8_t *lens,
                              uint16_t *codes, uint8_t *mlens,
                              uint16_t *mcodes, uint8_t *vals,
                              unsigned *used, unsigned *bitc,
                              uint64_t *ctot) {
    uint32_t freq[256], mfreq[11];
    uint32_t bm = 0u;
    unsigned u, i, k, nz;
    uint64_t tot;
    if (s == NULL || lens == NULL || codes == NULL || mlens == NULL
        || mcodes == NULL || vals == NULL || used == NULL || bitc == NULL
        || ctot == NULL || n == 0u || n > LZMESH_U35_NCAP)
        return 0;
    for (i = 0u; i < 256u; i++)
        freq[i] = 0u;
    for (i = 0u; i < (unsigned)n; i++)
        freq[s[i]]++;
    if (!lzmesh_pack1_lengths(freq, 256u, 10u, lens))
        return 0;
    if (!lzmesh_pack1_canon(lens, 256u, codes, 10u))
        return 0;
    if (!lzmesh_pack1_bitmap(lens, &bm))
        return 0;
    u = lzmesh_pack1_gather(lens, bm, vals);
    if (u == 0u || u > 256u || (u & 7u) != 0u)
        return 0;
    for (i = 0u; i < 11u; i++)
        mfreq[i] = 0u;
    for (i = 0u; i < u; i++) {
        if (vals[i] > 10u)
            return 0;
        mfreq[vals[i]]++;
    }
    if (!lzmesh_pack1_lengths(mfreq, 11u, 5u, mlens))
        return 0;
    if (!lzmesh_pack1_canon(mlens, 11u, mcodes, 5u))
        return 0;
    nz = 0u; /* E-B6 degenerate: exact shape unowned -> decline */
    for (i = 0u; i < 11u; i++)
        if (mfreq[i] != 0u)
            nz++;
    if (nz < 2u)
        return 0;
    for (k = 0u; k < 8u; k++)
        bitc[k] = 0u;
    bitc[0] = 33u + 32u; /* meta + bitmap, no-align (h1-PROVEN) */
    for (i = 0u; i < u; i++)
        bitc[i & 7u] += mlens[vals[i]];
    for (i = 0u; i < (unsigned)n; i++)
        bitc[i & 7u] += lens[s[i]];
    tot = 0u;
    for (k = 0u; k < 8u; k++) {
        if (bitc[k] == 0u)
            return 0; /* empty lane: shape unowned */
        tot += bitc[k];
    }
    *used = u;
    *ctot = tot;
    return 1;
}

/* SHAPE-H1 layout from bit counts: lane bytes, pads (must be 0-class),
 * index pack into idxbuf (cap>=24), len bytes into lenb5, modes/bo/fo.
 * *lenC = expanded len bytes (footer), *lenB = stored bytes. */
int lzmesh_u35_layout(size_t n, const unsigned *bitc, uint32_t *lenB,
                      uint32_t *lenC, uint32_t *modes, uint32_t *bo,
                      uint32_t *fo, unsigned *laneb, uint8_t *idxbuf,
                      unsigned idxcap, uint8_t *lenb5, unsigned *idxsz) {
    uint64_t tot = 0u;
    unsigned k, payload = 0u, isz;
    uint8_t eb[5];
    unsigned li, i;
    uint32_t mlen;
    int alleq = 1;
    if (bitc == NULL || lenB == NULL || lenC == NULL || modes == NULL
        || bo == NULL || fo == NULL || laneb == NULL || idxbuf == NULL
        || lenb5 == NULL || idxsz == NULL)
        return 0;
    if (n < 4u || n > LZMESH_U35_NCAP || n > 0xffffu)
        return 0;
    /* len: single lit-rest symbol, bytes-tested (h1 5B RAW-PROVEN) */
    li = lzmesh_u7_len_escape_write((uint32_t)(n - 1u - 3u), eb);
    if (li == 0u || li > 5u)
        return 0;
    for (i = 0u; i < li; i++)
        lenb5[i] = eb[i];
    for (i = 1u; i < li; i++)
        if (lenb5[i] != lenb5[0])
            alleq = 0;
    mlen = lzmesh_u4_mode_trivial(li, alleq);
    if (mlen != LZMESH_U4_MODE_RAW && mlen != LZMESH_U4_MODE_REPEAT)
        return 0;
    if (lzmesh_u4_mode_trivial(1u, 1) != LZMESH_U4_MODE_REPEAT)
        return 0; /* tok singleton c0 REPEAT */
    for (k = 0u; k < 8u; k++) {
        unsigned c = bitc[k], L, m, kk;
        if (c == 0u)
            return 0;
        tot += c;
        L = (c + 7u) / 8u;
        m = c & 7u;
        kk = (8u - m) & 7u;
        if (!lzmesh_u4_k_in_range(kk))
            return 0;
        if (lzmesh_pack1_pad0(0u, k) != 0u)
            return 0; /* distc=0 PAD1=0 */
        if (lzmesh_pack1_btab(L, kk) != 0u)
            return 0; /* U35-BTAB: listed (lastL,k) declined */
        laneb[k] = L;
        payload += L;
    }
    if (tot >= (uint64_t)8u * (uint64_t)n)
        return 0; /* S5.5 rollback: HUF-kept iff bits<8n */
    isz = lzmesh_pack1_index_pack(laneb, idxbuf, idxcap);
    if (isz == 0u)
        return 0;
    *modes = lzmesh_u4_modes_pack(LZMESH_U4_MODE_REPEAT, mlen,
                                  LZMESH_U4_MODE_HUFFMAN,
                                  LZMESH_U4_MODE_RAW);
    *lenB = (mlen == LZMESH_U4_MODE_REPEAT) ? 1u : li;
    *lenC = li;
    *bo = 9u + 1u + *lenB; /* hdr + tok + len (lit-HUF: no lit bytes) */
    *fo = *bo + payload + isz;
    *idxsz = isz;
    if (*fo > 0xffffu)
        return 0; /* u16 header fields */
    return 1;
}

int lzmesh_u35_want(const uint8_t *src, size_t size, int level) {
    uint8_t lens[256], mlens[11], vals[256];
    uint16_t codes[256], mcodes[11];
    uint8_t idxbuf[24], lenb5[5];
    unsigned bitc[8], laneb[8], used, idxsz;
    uint64_t ctot;
    uint32_t lenB, lenC, modes, bo, fo;
    if (src == NULL || size < 4u || size > LZMESH_U35_NCAP
        || size > (size_t)LZMESH_U1_DS_MAX)
        return 0;
    if (level != 1)
        return 0; /* L1-only: fresh floor + rep0-only + VIS (S5.7c) */
    if (lzmesh_u9_is_run(src, size))
        return 0;
    if (lzmesh_u12_period(src, size) != 0)
        return 0; /* single-periodic owned by u12/u15/u18 */
    if (lzmesh_u18_period(src, size) != 0)
        return 0;
    if (!lzmesh_u35_cert(src, size))
        return 0;
    if (!lzmesh_u35_lengths(src, size, lens, codes, mlens, mcodes, vals,
                            &used, bitc, &ctot))
        return 0;
    (void)used;
    (void)ctot;
    if (!lzmesh_u35_layout(size, bitc, &lenB, &lenC, &modes, &bo, &fo,
                           laneb, idxbuf, (unsigned)sizeof idxbuf, lenb5,
                           &idxsz))
        return 0;
    (void)lenB;
    (void)lenC;
    (void)modes;
    (void)laneb;
    (void)idxbuf;
    (void)lenb5;
    (void)idxsz;
    return lzmesh_u7_comp_keep((uint32_t)size, fo, (size_t)fo + 10u,
                               size, (uint32_t)size, bo, (uint32_t)size,
                               1);
}

/* LSB-first bit put into zeroed lane base; *pos advances. */
static void lzmesh_u35_put(uint8_t *base, unsigned *pos, unsigned val,
                           unsigned n) {
    while (n-- > 0u) {
        unsigned p = (*pos)++;
        if ((val & 1u) != 0u)
            base[p >> 3] |= (uint8_t)(1u << (p & 7u));
        val >>= 1;
    }
}

size_t lzmesh_u35_emit(uint8_t *dst, size_t dst_capacity,
                       const uint8_t *src, size_t size, int level) {
    uint8_t lens[256], mlens[11], vals[256];
    uint16_t codes[256], mcodes[11];
    uint8_t idxbuf[24], lenb5[5];
    unsigned bitc[8], laneb[8], start[8], pos[8], used, idxsz;
    uint64_t ctot;
    uint32_t lenB, lenC, modes, bo, fo;
    size_t need, s, payload = 0u;
    unsigned i, k;
    if (dst == NULL || src == NULL)
        return 0;
    if (level != 1)
        return 0; /* emit re-certifies (never diverges from want) */
    if (!lzmesh_u35_cert(src, size))
        return 0;
    if (!lzmesh_u35_lengths(src, size, lens, codes, mlens, mcodes, vals,
                            &used, bitc, &ctot))
        return 0;
    if (!lzmesh_u35_layout(size, bitc, &lenB, &lenC, &modes, &bo, &fo,
                           laneb, idxbuf, (unsigned)sizeof idxbuf, lenb5,
                           &idxsz))
        return 0;
    need = (size_t)fo + 10u + 1u;
    if (dst_capacity < need)
        return 0;
    if (!lzmesh_u4_comp_gates_ok((uint32_t)size, bo, fo))
        return 0;
    if (fo > 0xffffu)
        return 0;
    if (9u + 1u + lenB != bo)
        return 0;
    for (k = 0u; k < 8u; k++)
        payload += laneb[k];
    if (fo != bo + (uint32_t)payload + idxsz)
        return 0;
    lzmesh_u7_comp_header_emit(dst, (uint32_t)size, bo, fo);
    s = 9u;
    dst[s++] = 0xc0u; /* TOK (REPEAT 1B: lit-esc + rep0 mc0) */
    if (lenB == 1u) {
        if (lenC < 1u)
            return 0;
        dst[s++] = lenb5[0]; /* LEN (REPEAT 1B) */
    } else {
        if (lenB != lenC)
            return 0;
        for (i = 0u; i < lenC; i++)
            dst[s++] = lenb5[i]; /* LEN (RAW lcB) */
    }
    if (s != bo)
        return 0;
    for (k = 0u; k < 8u; k++) {
        start[k] = (unsigned)(s - bo);
        s += laneb[k];
        pos[k] = 0u;
    }
    for (i = 0u; i < (unsigned)payload; i++)
        dst[bo + i] = 0u; /* zero lanes (pads stay 0: PAD1=hi=0) */
    for (i = 0u; i < 11u; i++)
        lzmesh_u35_put(dst + bo + start[0], &pos[0], mlens[i], 3u);
    { /* 32b bitmap LSB-first: recompute from lens (single source) */
        uint32_t bm = 0u;
        unsigned g, j;
        for (g = 0u; g < 32u; g++) {
            for (j = 0u; j < 8u; j++) {
                if (lens[g * 8u + j] != 0u) {
                    bm |= (uint32_t)1u << g;
                    break;
                }
            }
        }
        if (bm == 0u)
            return 0;
        lzmesh_u35_put(dst + bo + start[0], &pos[0], bm, 32u);
    }
    for (i = 0u; i < used; i++)
        lzmesh_u35_put(dst + bo + start[i & 7u], &pos[i & 7u],
                       mcodes[vals[i]], mlens[vals[i]]);
    for (i = 0u; i < (unsigned)size; i++)
        lzmesh_u35_put(dst + bo + start[i & 7u], &pos[i & 7u],
                       codes[src[i]], lens[src[i]]);
    for (k = 0u; k < 8u; k++)
        if (pos[k] != bitc[k])
            return 0; /* count/emit skew guard */
    for (i = 0u; i < idxsz; i++)
        dst[s++] = idxbuf[i];
    if (s != fo)
        return 0;
    lzmesh_u4_footer_emit(dst + fo, modes, 1u, lenC, (uint32_t)size, 0u);
    dst[fo + 10u] = (uint8_t)LZMESH_U1_TAG_END;
    return need;
}
