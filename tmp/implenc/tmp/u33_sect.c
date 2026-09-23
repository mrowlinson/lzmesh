/* === SHAPE-E5 2-token concat-sequential-periodic, levels 1/5/9 (owner: u33) ===
 * pack9: closes e5 (2-token gap). Input = Axa ++ Bxb, A=1..p1 (p1 in
 * 4..8), B=1..p2 (p2>=9), a,b>=2. Parse (e5-PROVEN, sequential-PROVEN):
 * t0 = p1 lits + new d=p1 maxext m1=a*p1 (extends one p1-block into B:
 * B[0:p1]==A, stops at B[p1]=p1+1 vs B[0]=1); t1 = (p2-p1) lits +
 * new d=p2 maxext m2=(b-1)*p2 to exact end. Both tokens 0xff
 * (lit-esc + mc-esc); tok-REPEAT; len-RAW (lc bytes); dist-RAW 2B
 * (d1=p1 sb0, d2=p2 sb2 1..7); suffix slot1 -> lane1 1B; index ib1
 * 4B (fields [0,1,0,0,0,0,0]); region 5B; footer (2,lc,p2,2) + END.
 * Gates: sequential (gap-take-free PROOF: gap bytes exceed all prior,
 * so no take of any length/dist/level inside the lit gap; take#1/#2
 * rep-miss proved; detection (p1,p2) UNIQUE); floors (u3), long-take
 * both (lazy-skip), take#1 u12_slots_clean, take#2 dense-VIS
 * (P2-P1<=256 L1-only, chain-positional inserts incl match regions:
 * e5 d44-read PROVES 70 inserted) last-writer dual-hb ANALOG of
 * slots_clean (hb(n),hb(n-P2)), no-backext-1, lit-rollback via pack1
 * bits (u4 solver is NOT oracle-identical on ties: pack9 probe),
 * modes (1,RAW-or-REPEAT,0,0), comp_keep (S5.3, no size compare).
 * Caps: p2<=2048 (U33-P2CAP, probe buf). Open (u34): general-A/B gap
 * takes, take#2 hb-dual PROOF, len-long+REPEAT footer convention.
 * S5.9.a single parse. PERF: O(1) fast-path (needs 1,2,3,4 prefix),
 * O(56n) worst detect; stack ~2.5KB. */
#define LZMESH_U33_P1MIN 4u
#define LZMESH_U33_P1MAX 8u
#define LZMESH_U33_P2MIN 9u
#define LZMESH_U33_P2CAP 2048u
#define LZMESH_U33_C1 0x995D97CB4C1DB100ULL /* CONST-TABLE #1 (u2-dup) */
#define LZMESH_U33_C2 0x97CB4C1DB1000000ULL /* CONST-TABLE #2 (u2-dup) */
#define LZMESH_U33_C3 0x3779B100U /* CONST-TABLE #3 (u2-dup) */

static uint64_t lzmesh_u33_load(const uint8_t *p, unsigned n) {
    uint64_t w = 0u;
    unsigned i;
    for (i = 0u; i < n; i++)
        w |= (uint64_t)p[i] << (8u * i); /* LE (S5.7/Q25) */
    return w;
}

static uint32_t lzmesh_u33_h1(uint64_t w, unsigned hb) {
    return (uint32_t)((w * LZMESH_U33_C1) >> (64u - hb));
}

static uint32_t lzmesh_u33_h2(uint64_t w, unsigned hb) {
    return (uint32_t)((w * LZMESH_U33_C2) >> (64u - hb));
}

static uint32_t lzmesh_u33_h3(uint32_t w) {
    return (w * LZMESH_U33_C3) >> 20u;
}

/* Maximal match extension of dist d from pos `from` (bytes). */
static size_t lzmesh_u33_maxext(const uint8_t *s, size_t n, size_t from,
                                size_t d) {
    size_t m = 0u;
    if (s == NULL || d == 0u || from < d || from >= n)
        return 0u;
    while (from + m < n && s[from + m] == s[from + m - d])
        m++;
    return m;
}

/* Sequential 1..p block at s (need p bytes). */
static int lzmesh_u33_seq(const uint8_t *s, size_t p) {
    size_t i;
    if (s == NULL)
        return 0;
    for (i = 0u; i < p; i++)
        if (s[i] != (uint8_t)(i + 1u))
            return 0;
    return 1;
}

/* Take#2 slot agreement: dense-inserts last-writer==S2 on every live
 * hash (slots_clean ANALOG; inserts 0..P2-1 dense: L5/L9 always (u12
 * precedent), L1 under want's density gate; e5: slot reads 70).
 * Dual-hb (hb(n),hb(n-P2)) mirrors U12-HB. */
static int lzmesh_u33_take2_clean(const uint8_t *s, size_t n, size_t p2pos,
                                  size_t s2, int level) {
    static const unsigned bigL[2] = { 7u, 5u };
    unsigned hbv[2];
    int hbi, q, h;
    size_t i;
    if (s == NULL || s2 >= p2pos || p2pos >= n)
        return 0;
    if (level == 1 && p2pos + 7u > n)
        return 0; /* G6-analog: L1 h1 must be loadable at P2 */
    if (n <= p2pos)
        return 0;
    hbv[0] = lzmesh_u2_hash_bits(n, level);
    hbv[1] = lzmesh_u2_hash_bits(n - p2pos, level);
    for (hbi = 0; hbi < 2; hbi++) {
        unsigned hb = hbv[hbi];
        if (hb == 0u || hb > 21u)
            return 0;
        for (q = 0; q < 2; q++) { /* big-table queries h1,h2 */
            unsigned Lq = bigL[q];
            uint64_t hqp;
            uint32_t S;
            if (level == 1 && q > 0)
                break; /* L1 h1-only */
            if (p2pos + Lq > n)
                continue; /* dead query */
            hqp = lzmesh_u33_load(s + p2pos, Lq);
            S = (q == 0) ? lzmesh_u33_h1(hqp, hb)
                : lzmesh_u33_h2(hqp, hb);
            for (i = 0u; i < p2pos; i++) {
                for (h = 0; h < 2; h++) { /* big-table inserts */
                    unsigned Lh = bigL[h];
                    uint32_t T;
                    if (level == 1 && h > 0)
                        break;
                    if (i + Lh > n)
                        continue;
                    T = (h == 0)
                        ? lzmesh_u33_h1(lzmesh_u33_load(s + i, Lh), hb)
                        : lzmesh_u33_h2(lzmesh_u33_load(s + i, Lh), hb);
                    if (T == S && i > s2)
                        return 0; /* last-writer-wins (e5-PROVEN:
                                   * slot reads 70, not 0); earlier
                                   * same-hash inserts overwritten. */
                }
            }
        }
        if (level != 1) { /* small-table query h3 */
            uint32_t S, T;
            if (p2pos + 3u > n)
                return 0; /* h3 must be live */
            S = lzmesh_u33_h3((uint32_t)lzmesh_u33_load(s + p2pos, 3u));
            for (i = 0u; i < p2pos; i++) {
                if (i + 3u > n)
                    continue;
                T = lzmesh_u33_h3((uint32_t)lzmesh_u33_load(s + i, 3u));
                if (T == S && i > s2)
                    return 0; /* last-writer-wins (same rule). */
            }
        }
    }
    return 1;
}

/* Speculative lit-HUF bit cost via pack1 (oracle-identical solver).
 * bits = 33 (meta) + 32 (bitmap) + meta-coded vals + coded syms.
 * Returns 1 with *bits on full build success, else 0 (decline). */
static int lzmesh_u33_lit_huff_bits(const uint8_t *lits, size_t n,
                                    uint64_t *bits) {
    uint32_t freq[256], mfreq[11];
    uint8_t lens[256], mlens[11], vals[256];
    uint32_t bm = 0u;
    uint64_t b;
    unsigned used, i, nz;
    if (lits == NULL || bits == NULL || n == 0u || n > 65536u)
        return 0;
    for (i = 0u; i < 256u; i++)
        freq[i] = 0u;
    for (i = 0u; i < (unsigned)n; i++)
        freq[lits[i]]++;
    if (!lzmesh_pack1_lengths(freq, 256u, 10u, lens))
        return 0;
    if (!lzmesh_pack1_bitmap(lens, &bm))
        return 0;
    used = lzmesh_pack1_gather(lens, bm, vals);
    if (used == 0u || used > 256u || (used & 7u) != 0u)
        return 0;
    for (i = 0u; i < 11u; i++)
        mfreq[i] = 0u;
    for (i = 0u; i < used; i++) {
        if (vals[i] > 10u)
            return 0;
        mfreq[vals[i]]++;
    }
    if (!lzmesh_pack1_lengths(mfreq, 11u, 5u, mlens))
        return 0;
    nz = 0u; /* degenerate single-value meta: bit shape unowned */
    for (i = 0u; i < 11u; i++)
        if (mfreq[i] != 0u)
            nz++;
    if (nz < 2u)
        return 0;
    b = 33u + 32u;
    for (i = 0u; i < used; i++)
        b += mlens[vals[i]];
    for (i = 0u; i < (unsigned)n; i++)
        b += lens[lits[i]];
    *bits = b;
    return 1;
}

/* Level-free structural scan: sequential A/B, mismatch-stopped m1 =
 * a*p1, m2 to exact end, both tokens 0xff, long-take both,
 * no-backext-1, len no-H mode, lit-rollback taken. Detection UNIQUE
 * (sequential). Returns 1 with (p1,p2,m1,m2), else 0. */
static int lzmesh_u33_scan(const uint8_t *src, size_t size, unsigned *p1,
                           unsigned *p2, size_t *m1, size_t *m2) {
    unsigned q1, q2;
    for (q1 = LZMESH_U33_P1MIN; q1 <= LZMESH_U33_P1MAX; q1++) {
        size_t e1, a, bs, brem;
        if ((size_t)q1 + 2u > size)
            continue;
        if (!lzmesh_u33_seq(src, q1))
            continue; /* A sequential */
        e1 = lzmesh_u33_maxext(src, size, q1, q1);
        if (e1 < 2u || (size_t)q1 + e1 >= size)
            continue; /* mismatch-stopped */
        if (e1 % (size_t)q1 != 0u)
            continue;
        a = e1 / (size_t)q1;
        if (a < 2u)
            continue;
        bs = a * (size_t)q1;
        if (size < bs)
            continue;
        brem = size - bs;
        if (brem < 2u * LZMESH_U33_P2MIN)
            continue;
        for (q2 = LZMESH_U33_P2MIN; q2 <= (unsigned)(brem / 2u); q2++) {
            size_t P2, S2, e2, lit0, mc0, lit1, mc1;
            uint8_t lb[16];
            uint8_t litprobe[LZMESH_U33_P2CAP];
            unsigned li = 0u, i, k, en;
            uint8_t eb[5];
            uint64_t hbits;
            unsigned ml;
            int alleq = 1;
            if (q2 > LZMESH_U33_P2CAP)
                break;
            if (brem % (size_t)q2 != 0u)
                continue;
            if (brem / (size_t)q2 < 2u)
                continue;
            if (!lzmesh_u33_seq(src + bs, q2))
                continue; /* B sequential */
            P2 = bs + (size_t)q2;
            S2 = bs;
            e2 = lzmesh_u33_maxext(src, size, P2, (size_t)q2);
            if (P2 + e2 != size || e2 != brem - (size_t)q2)
                continue; /* runs exactly to end */
            lit0 = (size_t)q1 - 1u;
            lit1 = (size_t)q2 - (size_t)q1;
            mc0 = e1 - 2u; /* e1>=2 (stop gate), e2>=9 (end gate) */
            mc1 = e2 - 2u;
            if (lit0 < 3u || mc0 < 31u || lit1 < 3u || mc1 < 31u)
                continue; /* both tokens 0xff */
            if (e1 > 0x7fffffffu || e2 > 0x7fffffffu)
                continue;
            if (!lzmesh_u3_long_take((uint32_t)e1))
                continue;
            if (!lzmesh_u3_long_take((uint32_t)e2))
                continue;
            if (src[P2 - 1u] == src[S2 - 1u])
                continue; /* no-backext-1 */
            lb[li++] = (uint8_t)(lit0 - 3u);
            en = lzmesh_u7_len_escape_write((uint32_t)(mc0 - 31u), eb);
            if (en == 0u || li + en > sizeof lb)
                continue;
            for (k = 0u; k < en; k++)
                lb[li++] = eb[k];
            lb[li++] = (uint8_t)(lit1 - 3u);
            en = lzmesh_u7_len_escape_write((uint32_t)(mc1 - 31u), eb);
            if (en == 0u || li + en > sizeof lb)
                continue;
            for (k = 0u; k < en; k++)
                lb[li++] = eb[k];
            for (i = 1u; i < li; i++)
                if (lb[i] != lb[0])
                    alleq = 0;
            ml = lzmesh_u4_mode_trivial(li, alleq);
            if (ml != LZMESH_U4_MODE_RAW && ml != LZMESH_U4_MODE_REPEAT)
                continue; /* no-H only */
            for (i = 0u; i < q1; i++)
                litprobe[i] = src[i];
            for (i = 0u; i < q2 - q1; i++)
                litprobe[q1 + i] = src[bs + (size_t)q1 + i];
            if (!lzmesh_u33_lit_huff_bits(litprobe, (size_t)q2, &hbits))
                continue;
            if (!lzmesh_u4_huff_rollback(hbits, (uint32_t)q2))
                continue; /* HUF-kept world: not our shape */
            *p1 = q1;
            *p2 = q2;
            *m1 = e1;
            *m2 = e2;
            return 1;
        }
    }
    return 0;
}

/* SHAPE-E5 layout: modes (tok REPEAT, len trivial, lit RAW, dist RAW),
 * bo = 9+lit+1+lenb+2, fo = bo+1+4. */
int lzmesh_u33_layout(size_t size, unsigned p1, unsigned p2, size_t m1,
                      size_t m2, uint32_t *lenB, uint32_t *lenC,
                      uint32_t *modes, uint32_t *bo, uint32_t *fo) {
    uint8_t lb[16];
    unsigned li = 0u, i;
    uint32_t mc0, mc1, mlen, lenb;
    unsigned sb, low;
    uint32_t suf;
    int all_eq = 1;
    (void)size;
    if (lenB == NULL || lenC == NULL || modes == NULL || bo == NULL
        || fo == NULL)
        return 0;
    if (p1 < LZMESH_U33_P1MIN || p1 > LZMESH_U33_P1MAX
        || p2 < LZMESH_U33_P2MIN || p2 <= p1
        || p2 > LZMESH_U33_P2CAP)
        return 0;
    if (m1 < 33u || m1 > 0x7fffffffu || m2 < 33u || m2 > 0x7fffffffu)
        return 0;
    lzmesh_u4_dist_split((uint32_t)p2, &sb, &low, &suf);
    if (sb == 0u || sb > 7u)
        return 0; /* d2>=9 sb>=1; 1 lane byte fits sb<=7 */
    if (suf >= (1u << sb))
        return 0;
    (void)low;
    lb[li++] = (uint8_t)((size_t)p1 - 1u - 3u); /* lit0 esc3 rest */
    mc0 = (uint32_t)m1 - 2u;
    if (mc0 <= 30u)
        return 0;
    {
        uint8_t eb[5];
        unsigned en = lzmesh_u7_len_escape_write(mc0 - 31u, eb);
        if (en == 0u || li + en > sizeof lb)
            return 0;
        for (i = 0u; i < en; i++)
            lb[li++] = eb[i];
    }
    lb[li++] = (uint8_t)((size_t)p2 - (size_t)p1 - 3u); /* lit1 rest */
    mc1 = (uint32_t)m2 - 2u;
    if (mc1 <= 30u)
        return 0;
    {
        uint8_t eb[5];
        unsigned en = lzmesh_u7_len_escape_write(mc1 - 31u, eb);
        if (en == 0u || li + en > sizeof lb)
            return 0;
        for (i = 0u; i < en; i++)
            lb[li++] = eb[i];
    }
    for (i = 1u; i < li; i++)
        if (lb[i] != lb[0])
            all_eq = 0;
    mlen = lzmesh_u4_mode_trivial(li, all_eq);
    if (mlen != LZMESH_U4_MODE_RAW && mlen != LZMESH_U4_MODE_REPEAT)
        return 0;
    lenb = (mlen == LZMESH_U4_MODE_REPEAT) ? 1u : li;
    *modes = lzmesh_u4_modes_pack(LZMESH_U4_MODE_REPEAT, mlen,
                                  LZMESH_U4_MODE_RAW,
                                  LZMESH_U4_MODE_RAW);
    *bo = 9u + (uint32_t)p2 + 1u + lenb + 2u;
    *fo = *bo + 1u + 4u; /* lane1 1B + index 4B (ib1) */
    *lenB = lenb;
    *lenC = li;
    return 1;
}

int lzmesh_u33_want(const uint8_t *src, size_t size, int level) {
    unsigned p1, p2;
    size_t m1, m2, P2, S2;
    uint32_t lenB, lenC, modes, bo, fo;
    if (src == NULL || size <= 1u || size > (size_t)LZMESH_U1_DS_MAX)
        return 0;
    if (level != 1 && level != 5 && level != 9)
        return 0; /* L0 excluded: no finding (S5.7c) */
    if (lzmesh_u9_is_run(src, size))
        return 0;
    if (lzmesh_u12_period(src, size) != 0)
        return 0; /* single-periodic owned by u12/u15/u18 */
    if (lzmesh_u18_period(src, size) != 0)
        return 0;
    if (!lzmesh_u33_scan(src, size, &p1, &p2, &m1, &m2))
        return 0;
    if (!lzmesh_u3_take_floor_ok(level, 0, (uint32_t)m1))
        return 0;
    if (!lzmesh_u3_take_floor_ok(level, 0, (uint32_t)m2))
        return 0;
    if (!lzmesh_u12_slots_clean(src, size, (size_t)p1, level))
        return 0; /* take#1 */
    S2 = m1 / (size_t)p1 * (size_t)p1; /* a*p1 == Bstart */
    P2 = S2 + (size_t)p2;
    if (level == 1 && P2 - (size_t)p1 > 256u)
        return 0; /* L1 dense-VIS for take#2 inserts */
    if (!lzmesh_u33_take2_clean(src, size, P2, S2, level))
        return 0; /* take#2 */
    if (!lzmesh_u33_layout(size, p1, p2, m1, m2, &lenB, &lenC, &modes,
                           &bo, &fo))
        return 0;
    (void)lenB;
    (void)lenC;
    (void)modes;
    return lzmesh_u7_comp_keep((uint32_t)size, fo, (size_t)fo + 10u,
                               size, (uint32_t)size, bo, (uint32_t)p2,
                               1);
}

size_t lzmesh_u33_emit(uint8_t *dst, size_t dst_capacity,
                       const uint8_t *src, size_t size) {
    unsigned p1, p2;
    size_t m1, m2, need, s, bs;
    uint32_t lenB, lenC, modes, bo, fo, mc0, mc1;
    uint8_t lb[16], dsym1, dsym2, lane1, idx[4];
    unsigned li = 0u, i, sb, low;
    uint32_t suf;
    if (dst == NULL || src == NULL)
        return 0;
    if (!lzmesh_u33_scan(src, size, &p1, &p2, &m1, &m2))
        return 0; /* level-free; want() owns level gates (u18 prec.) */
    if (!lzmesh_u33_layout(size, p1, p2, m1, m2, &lenB, &lenC, &modes,
                           &bo, &fo))
        return 0;
    need = (size_t)fo + 10u + 1u;
    if (dst_capacity < need)
        return 0;
    if (!lzmesh_u4_comp_gates_ok((uint32_t)size, bo, fo))
        return 0;
    if (9u + (uint32_t)p2 + 1u + lenB + 2u != bo)
        return 0;
    if (fo != bo + 1u + 4u)
        return 0;
    bs = m1 / (size_t)p1 * (size_t)p1; /* a*p1 == Bstart */
    if (bs + (size_t)p2 > size)
        return 0;
    mc0 = (uint32_t)m1 - 2u;
    mc1 = (uint32_t)m2 - 2u;
    if (lzmesh_u7_token_new(3u, 31u) != 0xffu)
        return 0;
    lb[li++] = (uint8_t)((size_t)p1 - 1u - 3u);
    {
        uint8_t eb[5];
        unsigned en = lzmesh_u7_len_escape_write(mc0 - 31u, eb);
        if (en == 0u || li + en > sizeof lb)
            return 0;
        for (i = 0u; i < en; i++)
            lb[li++] = eb[i];
    }
    lb[li++] = (uint8_t)((size_t)p2 - (size_t)p1 - 3u);
    {
        uint8_t eb[5];
        unsigned en = lzmesh_u7_len_escape_write(mc1 - 31u, eb);
        if (en == 0u || li + en > sizeof lb)
            return 0;
        for (i = 0u; i < en; i++)
            lb[li++] = eb[i];
    }
    if (li != lenC)
        return 0;
    if (lenB == 1u) { /* REPEAT-fold: all bytes must agree */
        for (i = 1u; i < li; i++)
            if (lb[i] != lb[0])
                return 0;
    } else if (lenB != li) {
        return 0;
    }
    dsym1 = (uint8_t)((uint32_t)p1 - 1u); /* sb0: low = d-1 */
    lzmesh_u4_dist_split((uint32_t)p2, &sb, &low, &suf);
    if (sb == 0u || sb > 7u || suf >= (1u << sb))
        return 0;
    dsym2 = (uint8_t)((sb << 3) | (low & 7u));
    { /* lane1: suf sb-bits LSB-first + PAD1 + B-TAB hi (S5.6);
       * slot1 -> lane1 (slot0 sb0 advances, emits nothing). */
        unsigned m = sb & 7u;
        unsigned k = 8u - sb; /* L=1 byte */
        uint8_t data;
        uint32_t P;
        if (!lzmesh_u4_k_in_range(k))
            return 0;
        data = (uint8_t)(suf & ((1u << sb) - 1u)); /* sb<=7 above */
        if (lzmesh_u4_pad0_one(2u, 1u))
            data |= (uint8_t)(1u << m);
        P = lzmesh_u4_btab(1u, k); /* lastL = lane1 byte-len 1 */
        lane1 = lzmesh_u4_lane_final(data, P, m);
    }
    { /* index at END (S3.3): fields [0,1,0,0,0,0,0], ib=1. */
        unsigned f[7] = { 0u, 1u, 0u, 0u, 0u, 0u, 0u };
        unsigned ib = 1u;
        unsigned idxsz = (7u * ib + 12u) >> 3;
        if (idxsz < 4u)
            idxsz = 4u;
        if (idxsz != 4u)
            return 0;
        idx[0] = 0u;
        idx[1] = 0u;
        idx[2] = 0u;
        idx[3] = 0u;
        for (i = 0u; i < 7u; i++)
            idx[i * ib / 8u] |= (uint8_t)((f[i] & ((1u << ib) - 1u))
                << (i * ib % 8u));
        idx[idxsz - 1u] |= (uint8_t)(ib << 3);
    }
    lzmesh_u7_comp_header_emit(dst, (uint32_t)size, bo, fo);
    s = 9u;
    for (i = 0u; i < p1; i++)
        dst[s++] = src[i]; /* LIT: A */
    for (i = 0u; i < p2 - p1; i++)
        dst[s++] = src[bs + (size_t)p1 + i]; /* LIT: B tail */
    dst[s++] = 0xffu; /* TOK (REPEAT 1B) */
    if (lenB == 1u) {
        dst[s++] = lb[0]; /* LEN (REPEAT 1B) */
    } else {
        for (i = 0u; i < li; i++)
            dst[s++] = lb[i]; /* LEN (RAW lcB) */
    }
    dst[s++] = dsym1; /* DIST (RAW 2B) */
    dst[s++] = dsym2;
    if (s != bo)
        return 0;
    dst[s++] = lane1;
    for (i = 0u; i < 4u; i++)
        dst[s++] = idx[i];
    if (s != fo)
        return 0;
    lzmesh_u4_footer_emit(dst + fo, modes, 2u, lenC, (uint32_t)p2, 2u);
    dst[fo + 10u] = (uint8_t)LZMESH_U1_TAG_END;
    return need;
}
