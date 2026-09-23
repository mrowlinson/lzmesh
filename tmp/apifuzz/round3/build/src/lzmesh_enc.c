/* lzmesh_enc.c — clean-room LZMESH encoder (Stage-6 blind build).
 * Behavior source: SPECFINAL.md only. No Apple code seen.
 * Layout: scratch/levels/dispatch, finder, lazy, budgets/splits,
 * gates, Huffman encode, API glue. Subsystem owners append in
 * marked sections; keep -Wall -Wextra clean, C11. Encode must be
 * as fast as decode: honor PERF appendix MUSTs.
 */
#include "lzmesh.h"

/* === scratch sizes + level dispatch + RAW fallback (owner: u1) === */
#include <string.h> /* memmove for RAW copy (u1-owned include; hoist at merge) */

/* S1.5 encode scratch sizes. Boundary takes FULL 0xE00-form ONLY
 * (S1.3/Q20 PROVEN; flips GAPLOG-u1.md G1 bare-only choice). Interior
 * strips to bare below (S5.3/CONST#23); strip point is merge work. */
#define LZMESH_U1_SCRATCH_E00 323468u /* 0x4ef8c */
#define LZMESH_U1_SCRATCH_E01 1372044u /* 0x14ef8c */
#define LZMESH_U1_SCRATCH_E05 1388428u /* 0x152f8c */
#define LZMESH_U1_SCRATCH_E09 8728460u /* 0x852f8c */

/* S2.1 tags; S6.5 per-block ds ceiling (CONST-TABLE #22). */
#define LZMESH_U1_TAG_RAW 0x00
#define LZMESH_U1_TAG_END 0xff
#define LZMESH_U1_DS_MAX 0x7fffffffu
#define LZMESH_U1_RAW_OVERHEAD 6u /* tag + u32 ds + END */

/* Boundary level dispatch: plain cmp on FULL-form per S1.3/Q20 (entry
 * matches full-form; bare lives below the strip point per S5.3 /
 * CONST-TABLE #23). Single source of truth: nonzero scratch == valid
 * (S1.2 reject => encode 0, scratch 0). Wide/negative/bare values all
 * reject via default (S1.3 full-integer match, no low-byte masking). */
static size_t lzmesh_u1_scratch_for(int level) {
    switch (level) {
    case 0xE00: return (size_t)LZMESH_U1_SCRATCH_E00;
    case 0xE01: return (size_t)LZMESH_U1_SCRATCH_E01;
    case 0xE05: return (size_t)LZMESH_U1_SCRATCH_E05;
    case 0xE09: return (size_t)LZMESH_U1_SCRATCH_E09;
    default: return 0;
    }
}

static int lzmesh_u1_level_ok(int level) {
    return lzmesh_u1_scratch_for(level) != 0;
}

/* S1.3/Q20: strip FULL-form entry level to BARE interior value
 * (sub-0xE00). Returns 0/1/5/9, or -1 for anything else. Entry
 * callers validate full-form first (level_ok above); everything
 * below the strip point dispatches on bare (S5.3/CONST #23). */
static int lzmesh_u1_strip(int level) {
    switch (level) {
    case 0xE00: return 0;
    case 0xE01: return 1;
    case 0xE05: return 5;
    case 0xE09: return 9;
    default: return -1;
    }
}

/* === finder 6B/4B/3B + skip-parity (owner: u2) === */
/* --- S5.7/S5.8 match finder (heads 7B/5B/3B per S5.8; the "6B/4B/3B"
 * lane label is shorthand -- see GAPLOG-u2 G-FLEN). Tables: big 2^hb u32
 * shared by h1+h2 probes + small 2^12 u32 for h3 (layout identity vs
 * u1 scratch sizes in GAPLOG-u2 G-TAB). L1: h1 + rep0 only, no small
 * table. PERF: O(1) probes, head-verify before extend, no per-symbol
 * refill; caller gates pos+9<=size (S5.4 loop floor). Byte-identity
 * BLOCKED by R-002 (F5 stub below). */
#define LZMESH_U2_C1 0x995D97CB4C1DB100ULL /* CONST-TABLE #1 */
#define LZMESH_U2_C2 0x97CB4C1DB1000000ULL /* CONST-TABLE #2 */
#define LZMESH_U2_C3 0x3779B100U /* CONST-TABLE #3 */
#define LZMESH_U2_H3BITS 12u
#define LZMESH_U2_H3SIZE (1u << LZMESH_U2_H3BITS) /* h3: (w32*C3)>>20 */
#define LZMESH_U2_EMPTY 0xFFFFFFFFu
#define LZMESH_U2_HEAD1 7u
#define LZMESH_U2_HEAD2 5u
#define LZMESH_U2_HEAD3 3u

static const uint32_t lzmesh_u2_maxd[7] = /* S6.7 */
    { 0u, 0u, 0u, 16u, 65536u, 1048576u, 134217728u };

/* Take code (S5.8): rep0=0 rep1=-1 rep2=-2 fresh=dist>0; never sel3. */
typedef struct { int code; uint32_t dist; uint32_t len; } lzmesh_u2_cand;

typedef struct {
    uint32_t *big;   /* 2^hb u32 entries, carved by caller */
    uint32_t *small; /* 2^12 u32 (L5/L9); NULL on L1 */
    unsigned hb;
    int level;       /* bare 1/5/9; L0 never constructs (S5.7c) */
} lzmesh_u2_finder;

static unsigned lzmesh_u2_log2_u64(uint64_t v) {
    unsigned r = 0;
    while ((v >>= 1) != 0)
        r++;
    return r;
}

/* S5.7d: hb = min(cap, floor(log2(size+1))+5), cap 18 (L1/L5) / 21 (L9). */
unsigned lzmesh_u2_hash_bits(size_t size, int level) {
    unsigned cap, hb;
    if (level == 0)
        return 0;
    cap = (level == 9) ? 21u : 18u;
    hb = lzmesh_u2_log2_u64((uint64_t)size + 1u) + 5u;
    return hb < cap ? hb : cap;
}

size_t lzmesh_u2_table_bytes(unsigned hb, int level) {
    size_t n = (size_t)1 << hb;
    if (level == 1)
        return n * sizeof(uint32_t);
    return n * sizeof(uint32_t) + (size_t)LZMESH_U2_H3SIZE * sizeof(uint32_t);
}

void lzmesh_u2_init(lzmesh_u2_finder *f, uint32_t *big, uint32_t *small,
                    unsigned hb, int level) {
    size_t n, i;
    if (f == NULL || big == NULL || hb == 0 || hb > 21)
        return;
    f->big = big;
    f->small = (level == 1) ? NULL : small;
    f->hb = hb;
    f->level = level;
    n = (size_t)1 << hb;
    for (i = 0; i < n; i++)
        big[i] = LZMESH_U2_EMPTY;
    if (f->small != NULL)
        for (i = 0; i < (size_t)LZMESH_U2_H3SIZE; i++)
            f->small[i] = LZMESH_U2_EMPTY;
}

static uint64_t lzmesh_u2_load_n(const uint8_t *p, unsigned n) {
    uint64_t w = 0;
    unsigned i;
    for (i = 0; i < n; i++)
        w |= (uint64_t)p[i] << (8u * i); /* LE load (GAPLOG-u2 G-END) */
    return w;
}

static uint32_t lzmesh_u2_h1(uint64_t w, unsigned hb) {
    return (uint32_t)((w * LZMESH_U2_C1) >> (64u - hb));
}

static uint32_t lzmesh_u2_h2(uint64_t w, unsigned hb) {
    return (uint32_t)((w * LZMESH_U2_C2) >> (64u - hb));
}

static uint32_t lzmesh_u2_h3(uint32_t w) {
    return (w * LZMESH_U2_C3) >> 20u;
}

static int lzmesh_u2_head_eq(const uint8_t *a, const uint8_t *b, unsigned n) {
    unsigned i;
    for (i = 0; i < n; i++)
        if (a[i] != b[i])
            return 0;
    return 1;
}

static uint32_t lzmesh_u2_extend(const uint8_t *s, size_t size, size_t pos,
                                 uint32_t dist, uint32_t start) {
    uint32_t len = start;
    uint32_t max = (uint32_t)(size - pos);
    size_t src = pos - (size_t)dist;
    while (len < max && s[pos + len] == s[src + len])
        len++;
    return len;
}

/* S6.7: idx=min(truelen,6), reject iff dist>=cap (strict <). H2/H3 only. */
static int lzmesh_u2_maxd_ok(uint32_t dist, uint32_t len) {
    unsigned idx = len < 6u ? len : 6u;
    return dist < lzmesh_u2_maxd[idx];
}

/* Insert-at-visited: store pos at every loadable hash slot. Skipped
 * positions are never inserted (caller schedule owns skips; S5.7c L1
 * miss-gaps NOT filled). h1 slot written last so it wins h1/h2
 * same-slot collisions (Q26 OPEN-guess INTERIM: h1-last-write stands;
 * flip to h2 on collision-cell mismatch; no conformance claim meanwhile). */
void lzmesh_u2_insert(lzmesh_u2_finder *f, const uint8_t *s, size_t size,
                      size_t pos) {
    unsigned hb;
    if (f == NULL || s == NULL || pos > 0x7fffffffu)
        return;
    if (f->hb == 0 || f->hb > 21)
        return;
    hb = f->hb;
    if (f->level != 1 && f->small != NULL && pos + LZMESH_U2_HEAD3 <= size)
        f->small[lzmesh_u2_h3((uint32_t)lzmesh_u2_load_n(s + pos,
                                                        LZMESH_U2_HEAD3))]
            = (uint32_t)pos;
    if (f->level != 1 && pos + LZMESH_U2_HEAD2 <= size)
        f->big[lzmesh_u2_h2(lzmesh_u2_load_n(s + pos, LZMESH_U2_HEAD2), hb)]
            = (uint32_t)pos;
    if (pos + LZMESH_U2_HEAD1 <= size)
        f->big[lzmesh_u2_h1(lzmesh_u2_load_n(s + pos, LZMESH_U2_HEAD1), hb)]
            = (uint32_t)pos;
}

/* Query at pos (lazy unit probes p/p+1/p+2 explicitly = stride).
 * Order: rep probes (2B/4B/4B heads, codes 0/-1/-2; L1 rep0-only)
 * then hash lookup (7B/5B/3B heads; L1 h1-only). H2/H3 pass maxD.
 * Candidacy by probe-recency: hash dist matching a live recent codes
 * REP (lowest slot wins ties); else NEW (code=dist). No floors here
 * (u3 owns economic floors S7.3). Returns count in out[6]. */
int lzmesh_u2_query(lzmesh_u2_finder *f, const uint8_t *s, size_t size,
                    size_t pos, const uint32_t recent[4],
                    lzmesh_u2_cand *out) {
    static const unsigned heads[3] =
        { LZMESH_U2_HEAD1, LZMESH_U2_HEAD2, LZMESH_U2_HEAD3 };
    int n = 0;
    int nrep, nh, i;
    if (f == NULL || s == NULL || out == NULL || recent == NULL)
        return 0;
    if (size > 0x7fffffffu || pos >= size || f->hb == 0 || f->hb > 21)
        return 0;
    nrep = (f->level == 1) ? 1 : 3;
    for (i = 0; i < nrep; i++) {
        uint32_t r = recent[i];
        unsigned need = (i == 0) ? 2u : 4u;
        if (r == 0 || (size_t)r > pos || pos + need > size)
            continue;
        if (!lzmesh_u2_head_eq(s + pos, s + pos - r, need))
            continue;
        out[n].code = -i;
        out[n].dist = r;
        out[n].len = lzmesh_u2_extend(s, size, pos, r, need);
        n++;
    }
    nh = (f->level == 1) ? 1 : 3;
    for (i = 0; i < nh; i++) {
        unsigned hd = heads[i];
        uint32_t q, dist, len;
        int j, code;
        if (pos + hd > size)
            continue;
        if (i == 0)
            q = f->big[lzmesh_u2_h1(lzmesh_u2_load_n(s + pos, hd), f->hb)];
        else if (i == 1)
            q = f->big[lzmesh_u2_h2(lzmesh_u2_load_n(s + pos, hd), f->hb)];
        else if (f->small != NULL)
            q = f->small[lzmesh_u2_h3(
                (uint32_t)lzmesh_u2_load_n(s + pos, hd))];
        else
            continue;
        if (q == LZMESH_U2_EMPTY || (size_t)q >= pos)
            continue;
        dist = (uint32_t)pos - q;
        if (!lzmesh_u2_head_eq(s + pos, s + q, hd))
            continue;
        len = lzmesh_u2_extend(s, size, pos, dist, hd);
        if (i > 0 && !lzmesh_u2_maxd_ok(dist, len))
            continue;
        code = (int)dist;
        for (j = 0; j < nrep; j++) /* R==H REP-codes (GAPLOG-u2 G-REC) */
            if (recent[j] == dist) {
                code = -j;
                break;
            }
        out[n].code = code;
        out[n].dist = dist;
        out[n].len = len;
        n++;
    }
    return n;
}

/* L1 VIS stride (S5.7c/Q28): step = 1+(pos-anchor)>>8, anchor init 1,
 * 1-based chain (v0=1: 1..257, odds to 511, 513,516,519...).
 * Scheduler probes with pos+1; P-VIS/S-VIS gate + anchor update
 * caller-owned (GAPLOG G-VIS). */
uint32_t lzmesh_u2_l1_step(uint32_t pos, uint32_t anchor) {
    return 1u + ((pos - anchor) >> 8);
}

/* R-002 MAJOR OPEN: F5 finder-skip +1..+5 trigger unknown (NOT run
 * length; corr far-probe). Stub returns 0; NO byte-identity claim on
 * skip-affected cells until R-002 closes. */
unsigned lzmesh_u2_f5_skip(const uint8_t *s, size_t size, size_t pos) {
    (void)s;
    (void)size;
    (void)pos;
    return 0;
}

/* === lazy + budgets/splits + gates (owner: u3) === */
/* S5.4 budget machine. B1 by doubling, never immediate (CONST #19). */
#define LZMESH_U3_B0 0x4000u
#define LZMESH_U3_BCLAMP 0xF3F0u
#define LZMESH_U3_PRECHECK 0xF40u
#define LZMESH_U3_TOKCAP 16384u
#define LZMESH_U3_LENCAP 16384u
#define LZMESH_U3_REM39 39u
#define LZMESH_U3_SCANFLOOR 9u
/* S5.8 lazy: observed 38->39 flip per R-026 (text says >39). */
#define LZMESH_U3_LONG38 38u
#define LZMESH_U3_P_NOMINAL 12u
#define LZMESH_U3_P_MIN 10u
#define LZMESH_U3_L5_THRESH6 6u

uint32_t lzmesh_u3_budget_for(unsigned blk) {
    if (blk == 0)
        return LZMESH_U3_B0;
    if (blk == 1)
        return (uint32_t)(LZMESH_U3_B0 << 1); /* doubling per S5.4 */
    return LZMESH_U3_BCLAMP; /* B2+ sticky */
}

uint32_t lzmesh_u3_stop_after(uint32_t lit, uint32_t rem) {
    return lit + rem; /* recomputed AFTER every token; frozen on no-match */
}

int lzmesh_u3_loop_live(size_t pos, uint32_t stop, size_t size) {
    if (pos >= size)
        return 0;
    return pos < (size_t)stop && size - pos >= LZMESH_U3_SCANFLOOR;
}

unsigned lzmesh_u3_lenbytes(int extra_ge255) {
    return extra_ge255 ? 5u : 1u; /* 1, or 1+4 iff extra>=255 */
}

uint32_t lzmesh_u3_spend(uint32_t run, int extra_ge255, int is_new) {
    /* run + lenbytes + 1 + (5 iff new-dist); first byte FREE (caller). */
    return run + lzmesh_u3_lenbytes(extra_ge255) + 1u
        + (is_new ? 5u : 0u);
}

int lzmesh_u3_test2_absorb(uint32_t pos_or_stop, uint32_t E) {
    return (uint64_t)pos_or_stop + 9u > (uint64_t)E; /* 9B scan floor */
}

uint32_t lzmesh_u3_test2_x1(uint32_t E, uint32_t lpos, uint32_t rem,
                            uint32_t tc, uint32_t lc, int absorb) {
    uint32_t mx;
    if (absorb)
        return E;
    mx = tc > lc ? tc : lc;
    if (rem <= LZMESH_U3_REM39 || mx < LZMESH_U3_B0)
        return lpos + rem;
    return lpos; /* +0 branch (R-057 static-certain, dynamic unobserved) */
}

int lzmesh_u3_tail_absorb(size_t tail) {
    return tail <= 8u; /* <=8 absorbs, >=9 splits */
}

int lzmesh_u3_tok_interior_ok(uint32_t tok) {
    return tok <= LZMESH_U3_TOKCAP; /* tail race 16385 emissible (dec rejects) */
}

int lzmesh_u3_len_end(uint32_t len) {
    return len >= LZMESH_U3_LENCAP; /* post-account: ends after tok w/ len>=cap */
}

int lzmesh_u3_precheck_fail(uint32_t len, uint32_t lit, uint32_t tok,
                            uint32_t dist) {
    uint64_t sum = (uint64_t)len + (uint64_t)lit + (uint64_t)tok
        + (uint64_t)5 * (uint64_t)dist;
    return (sum >> 4) > (uint64_t)LZMESH_U3_PRECHECK; /* fail -1, not raw */
}

/* S5.3 TIER-1 / TIER-2 gates. No COMP-vs-RAW size compare anywhere. */
int lzmesh_u3_tier1_comp(uint32_t D, uint32_t fo) {
    return D > fo; /* D==fo -> RAW */
}

int lzmesh_u3_tier2_keep(size_t outpos, size_t n) {
    return outpos <= n; /* pre-ff outpos; <= keeps */
}

/* S5.3.a terminator: rep0 len-2 token + class + lc. */
uint8_t lzmesh_u3_term_token(unsigned run) {
    unsigned m = run < 3u ? run : 3u;
    return (uint8_t)((m << 6) | 0x00u);
}

uint32_t lzmesh_u3_term_class(unsigned R, unsigned lit) {
    if (R == 0u)
        return 0x00u;
    if (R == 1u)
        return (uint32_t)lit + 40u;
    if (R == 2u)
        return 0x80u;
    return 0xC0u; /* escape base; payload u4-owned (G-TERM) */
}

unsigned lzmesh_u3_term_lc(unsigned R, int first) {
    unsigned base = (R >= 3u && R - 3u >= 255u) ? 5u : 1u;
    return base + (first ? 1u : 0u);
}

/* S5.7c level parse rows. */
int lzmesh_u3_level_parse_ok(int level) {
    return level == 0 || level == 1 || level == 5 || level == 9;
}

int lzmesh_u3_lazy_on(int level) {
    return level == 5 || level == 9; /* L0/L1 no lazy */
}

int lzmesh_u3_nrep(int level) {
    if (level == 1)
        return 1;
    if (level == 5 || level == 9)
        return 3;
    return 0; /* L0: no finding */
}

int lzmesh_u3_nhash(int level) {
    if (level == 1)
        return 1;
    if (level == 5 || level == 9)
        return 3;
    return 0;
}

int lzmesh_u3_fresh_floor(int level) {
    if (level == 5 || level == 9)
        return 3;
    if (level == 1)
        return 6; /* S5.7c; S7.3 (3,7] window noted in GAPLOG */
    return -1; /* L0 never takes */
}

int lzmesh_u3_rep_floor(int level) {
    if (level == 1 || level == 5 || level == 9)
        return 2;
    return -1;
}

int lzmesh_u3_take_floor_ok(int level, int is_rep, uint32_t len) {
    int fl;
    if (level == 0)
        return 0;
    fl = is_rep ? lzmesh_u3_rep_floor(level) : lzmesh_u3_fresh_floor(level);
    if (fl < 0)
        return 0;
    return len >= (uint32_t)fl;
}

/* L1 VIS: take iff P-VIS AND S-VIS; predicates caller-owned (G-VIS open). */
int lzmesh_u3_l1_vis_take(int p_vis, int s_vis) {
    return p_vis && s_vis;
}

uint32_t lzmesh_u3_l1_anchor_init(uint32_t start) {
    (void)start;
    /* Q28 PROVEN: anchor init 1 (absolute, 1-based VIS chain: v0=1
     * gives 1..257, odds to 511, then 513,516,519... exactly as
     * specified; start-1 fails both step-1 and step-3 shapes).
     * Multiblock carry-vs-reset OPEN; scheduler owns. (u7 flip) */
    return 1u;
}

/* S5.8 lazy primitives. */
unsigned lzmesh_u3_bitlen(uint32_t v) {
    unsigned n = 0;
    while (v != 0) {
        n++;
        v >>= 1;
    }
    return n;
}

/* sb(dist) inverse of S3.11 d=(8<<sb)+low+8*suf-7, suf width=sb (G-SB).
 * max(sb)=2^(sb+4)-8; min(sb)=2^(sb+3)-7. d==0 -> 0 (no dist). */
unsigned lzmesh_u3_sb_of(uint32_t d) {
    unsigned sb;
    if (d <= 8u)
        return 0u;
    for (sb = 1u; sb <= 28u; sb++) {
        uint64_t mx = ((uint64_t)1 << (sb + 4u)) - 8u;
        if ((uint64_t)d <= mx)
            return sb;
    }
    return 28u;
}

int64_t lzmesh_u3_score(uint32_t len, uint32_t dist, uint32_t extralits) {
    return (int64_t)4 * (int64_t)len
        - (int64_t)(lzmesh_u3_bitlen(dist) + 5u)
        - (int64_t)4 * (int64_t)extralits;
}

int lzmesh_u3_long_take(uint32_t len) {
    return len > LZMESH_U3_LONG38; /* observed; text >39 is off-by-one */
}

/* L5 short (S5.8/Q33): caller gates len_next<=6 and dl>0. Dlen/Dsb are
 * SIGNED next-minus-cur diffs; Dsb<0 (next closer than current) must
 * flow raw into 4*Dlen>Dsb+4+P, never clamp >=0 (E-B4). */
int lzmesh_u3_l5_skip(int32_t Dlen, int32_t Dsb, unsigned P) {
    return (int64_t)4 * (int64_t)Dlen
        > (int64_t)Dsb + 4 + (int64_t)P;
}

/* L9 short H0-exact: L<=4 short-blocked TAKE; else strict >. */
int lzmesh_u3_l9_skip(int32_t L, int32_t sb_diff) {
    if (L <= 4)
        return 0;
    return (int64_t)4 * ((int64_t)L - 7) > (int64_t)sb_diff + 4;
}

/* Backext extend-to-mismatch (cap-7 DEAD, no cap). 0 == N/A. */
uint32_t lzmesh_u3_backext(const uint8_t *s, size_t pos, uint32_t dist) {
    uint32_t n = 0;
    size_t base;
    if (s == NULL || dist == 0u || (size_t)dist >= pos || pos == 0u)
        return 0u;
    base = pos - (size_t)dist;
    while (n < base && s[pos - 1u - n] == s[base - 1u - n])
        n++;
    return n;
}

int lzmesh_u3_p1_hash_wins(int64_t cur, int64_t nxt) {
    return nxt > cur; /* strict >; ties stay */
}

int lzmesh_u3_rep_tie_pick(int a_slot, int b_slot) {
    return a_slot < b_slot ? a_slot : b_slot; /* lowest-slot-wins */
}

/* R-002: F5 trigger unknown; forward u2 stub, never invent (G-F5). */
unsigned lzmesh_u3_f5_delay(const uint8_t *s, size_t size, size_t pos) {
    return lzmesh_u2_f5_skip(s, size, pos);
}

/* Lazy decide: 0 take-cur/emit-lit, 1 skip to +1, 2 skip to +2.
 * Order: floors -> backext -> long -> E01-nolazy -> short-gates ->
 * +1 true-rep0 -> +1 cost -> +2 rep0-only. +1 search scope (single vs
 * full) is caller finder work; cost model identical (S5.9).
 * No byte-identity claim on order-sensitive cells: Q36 leaves
 * cost-vs-+1rep0 fine order OPEN (R-020/R-039/R-044); interim order
 * (rep0-check before cost) stands until those close (E-B5). */
int lzmesh_u3_lazy_decide(int level, uint32_t cur_len, uint32_t cur_dist,
                          int cur_is_rep, uint32_t n1_len, uint32_t n1_dist,
                          int n1_is_true_rep0, int n1_is_rep,
                          uint32_t n2_rep0_len, int n2_rep0_live,
                          uint32_t extralits, unsigned P, int backext_applies,
                          int n1_recency_wins_tie) {
    int64_t sc, sn;
    int n1_live;
    if (!lzmesh_u3_take_floor_ok(level, cur_is_rep, cur_len))
        return 0;
    if (backext_applies)
        return 0; /* take immediately, +1 ignored */
    if (lzmesh_u3_long_take(cur_len))
        return 0;
    if (!lzmesh_u3_lazy_on(level))
        return 0; /* E01 no lazy */
    n1_live = n1_len != 0u
        && lzmesh_u3_take_floor_ok(level, n1_is_rep, n1_len);
    if (n1_live && level == 5 && n1_len <= LZMESH_U3_L5_THRESH6) {
        /* Signed next-minus-cur diffs (G-SHORTDIR). */
        int64_t dl = (int64_t)n1_len - (int64_t)cur_len;
        int64_t ds = (int64_t)lzmesh_u3_sb_of(n1_dist)
            - (int64_t)lzmesh_u3_sb_of(cur_dist);
        unsigned pp = P < LZMESH_U3_P_MIN ? LZMESH_U3_P_MIN : P;
        /* Raw signed ds per S5.8/Q33 (4*Dlen>Dsb+4+P); clamping ds>=0
         * takes where the spec skips when next-sb < cur-sb (E-B4). */
        if (!(dl > 0
                && (int64_t)4 * dl > ds + 4 + (int64_t)pp))
            return 0;
    }
    if (n1_live && level == 9) {
        int32_t diff = (int32_t)lzmesh_u3_sb_of(n1_dist)
            - (int32_t)lzmesh_u3_sb_of(cur_dist);
        if (!lzmesh_u3_l9_skip((int32_t)n1_len, diff))
            return 0; /* L<=4 blocked or H0 loses -> TAKE */
        if (n1_len <= 4u)
            return 0;
    }
    if (n1_live && n1_is_true_rep0)
        return 1; /* TRUE-rep0 wins, REP-coded d>=-1 */
    if (n1_live) {
        sc = lzmesh_u3_score(cur_len, cur_dist, extralits);
        sn = lzmesh_u3_score(n1_len, n1_dist, extralits + 1u);
        if (sn > sc)
            return 1;
        if (sn == sc && n1_recency_wins_tie)
            return 1; /* duel-ties to recency; else incumbent stays */
    }
    if (n2_rep0_live
        && lzmesh_u3_take_floor_ok(level, 1, n2_rep0_len))
        return 2; /* +2 rep0-ONLY; rep1@+2 never (caller filters) */
    return 0;
}

/* === Huffman encode + block writer (owner: u4) === */
/* S2.3/S2.5/S3.1-S3.12/S5.3.a/S5.5/S5.6. Pure helpers + Huffman core +
 * footer/COMP emit + lzmesh_encode COMP seam. Byte-identity BLOCKED by
 * R-002 (u2 F5 stub), R-100 (fo model), G-BOFO/G-HDRBIT (see GAPLOG-u4d);
 * S5.9 non-parity labeling applies (u1 G10). PERF: one-shot table build
 * per substream, O(n) table-driven emit, no per-symbol alloc/refill. */
#define LZMESH_U4_MODE_RAW 0u
#define LZMESH_U4_MODE_REPEAT 1u
#define LZMESH_U4_MODE_HUFFMAN 2u
#define LZMESH_U4_HDR73 73u /* S5.5 const73 header cost */
#define LZMESH_U4_MAXLEN_SYM 10u /* S3.7 symbols */
#define LZMESH_U4_MAXLEN_META 5u /* S3.7 meta */
#define LZMESH_U4_KRAFT16 0x10000u /* S3.7 exact gate, 2^16 units */
#define LZMESH_U4_KRAFT_META 1024u /* S3.8 exact gate both levels */
#define LZMESH_U4_TAG_COMP 0x01

/* S2.5 footer pack (Q2): mode lanes ascend lit,tok,len,dist in bits
 * 2:0/5:3/8:6/11:9; count slots stay footer order (tok,len,lit,dist). */
uint32_t lzmesh_u4_modes_pack(unsigned m_tok, unsigned m_len,
                              unsigned m_lit, unsigned m_dist) {
    return (m_lit & 7u) | ((m_tok & 7u) << 3) | ((m_len & 7u) << 6)
        | ((m_dist & 7u) << 9);
}

int lzmesh_u4_mode_ok(unsigned m) {
    return m <= LZMESH_U4_MODE_HUFFMAN; /* 3-7 reject (S3.2/S7.2) */
}

/* S2.6: count0 MUST be RAW. */
int lzmesh_u4_empty_mode_ok(unsigned m, uint32_t count) {
    if (count == 0u)
        return m == LZMESH_U4_MODE_RAW;
    return lzmesh_u4_mode_ok(m);
}

/* S3.9 token = (lit<<6)|(sel<<3)|len; sel = new?4:rep.
 * u9: new-dist callers with len_short>=8 MUST use lzmesh_u7_new_sel
 * or lzmesh_u7_token_new (Q17 len-hi in bits 4:3); this returns 4
 * (correct only for short<8). Rep path unchanged. */
uint32_t lzmesh_u4_sel(int is_new, unsigned rep) {
    return is_new ? 4u : (rep & 7u);
}

uint8_t lzmesh_u4_token(unsigned lit, uint32_t sel, unsigned len) {
    /* lit is 2-bit (0..3, escape 3 per S3.10); &7 overflows into sel. */
    return (uint8_t)(((lit & 3u) << 6) | ((sel & 7u) << 3) | (len & 7u));
}

int lzmesh_u4_rep_emittable(unsigned rep) {
    return rep <= 2u; /* never sel 3 (S3.9); dec still accepts (P-D9) */
}

/* S3.10: value>=0xff takes ff + full u32 (5B); inline 3/7|0x1f map = G-LENENC. */
int lzmesh_u4_len_is_long(uint32_t v) {
    return v >= 0xffu;
}

unsigned lzmesh_u4_len_nbytes(uint32_t v) {
    return lzmesh_u4_len_is_long(v) ? 5u : 1u;
}

uint32_t lzmesh_u4_lit_run(unsigned lit) {
    return (uint32_t)lit - 1u; /* lit_run = lit-1; L195 step at 258 */
}

/* S3.11 inverse: d=(8<<sb)+low+8*suf-7 -> (sb,low,suf). sb via u3 (G-SB);
 * (8<<sb) in u32, 0 for sb>=29 (S6.3). */
void lzmesh_u4_dist_split(uint32_t d, unsigned *sb, unsigned *low,
                          uint32_t *suf) {
    unsigned s;
    uint32_t base, t;
    if (sb == NULL || low == NULL || suf == NULL)
        return;
    s = lzmesh_u3_sb_of(d);
    base = (s >= 29u) ? 0u : (8u << s);
    t = d + 7u - base; /* u32 wrap per S6.3 */
    *sb = s;
    *low = (unsigned)(t & 7u);
    *suf = t >> 3;
}

int lzmesh_u4_dist_has_suffix(uint32_t d) {
    return d >= 9u; /* d<=8 sb=0 no lane bits; d=9 first suffix bit */
}

/* S3.12 recents: init {1,1,1,1}, MTF-dedup update (G-MTF), save/restore.
 * OPEN E-B8: v2 silent on dedup-vs-plain-shift; decode lane uses
 * plain-shift (G-u3-1). Stands interim; needs spec-query (rep-token
 * recents trace) before byte-identity claims on repeat-dist cells. */
void lzmesh_u4_recents_init(uint32_t r[4]) {
    if (r == NULL)
        return;
    r[0] = 1u;
    r[1] = 1u;
    r[2] = 1u;
    r[3] = 1u;
}

void lzmesh_u4_recents_update(uint32_t r[4], uint32_t dist) {
    uint32_t v[4];
    unsigned i, o;
    if (r == NULL)
        return;
    v[0] = r[0];
    v[1] = r[1];
    v[2] = r[2];
    v[3] = r[3];
    r[0] = dist;
    o = 1u;
    for (i = 0; i < 4u && o < 4u; i++) {
        if (v[i] == dist)
            continue;
        r[o++] = v[i];
    }
}

void lzmesh_u4_recents_save(const uint32_t r[4], uint32_t out[4]) {
    unsigned i;
    if (r == NULL || out == NULL)
        return;
    for (i = 0; i < 4u; i++)
        out[i] = r[i]; /* RAW path save/restore (S3.12); encoder restores */
}

/* S5.5 mode tests. Order: 0->RAW; all-equal->REPEAT; n<=10 (8n<=n+73)->RAW;
 * else HUF candidate subject to speculative rollback (bits>=8n restores).
 * tok (13,14] step is a consistency consequence, not a separate rule. */
unsigned lzmesh_u4_mode_trivial(uint32_t n, int all_equal) {
    if (n == 0u)
        return LZMESH_U4_MODE_RAW;
    if (all_equal)
        return LZMESH_U4_MODE_REPEAT;
    if ((uint64_t)8 * (uint64_t)n <= (uint64_t)n + LZMESH_U4_HDR73)
        return LZMESH_U4_MODE_RAW;
    return LZMESH_U4_MODE_HUFFMAN; /* candidate; rollback gate below */
}

int lzmesh_u4_huff_rollback(uint64_t bits, uint32_t n) {
    return bits >= (uint64_t)8 * (uint64_t)n; /* counts restored, bytes stay */
}

/* S5.6 RULE-PAD1: pad bit0 = 1 iff lane suffix-assigned. */
int lzmesh_u4_pad0_one(uint32_t distc, unsigned lane) {
    return (distc >= 8u) || (lane < distc);
}

/* S5.6 RULE-PADHI B-TAB(lastL,k); unlisted -> 0 (G-PADTAB). */
uint32_t lzmesh_u4_btab(unsigned lastL, unsigned k) {
    if (lastL == 7u && k == 6u)
        return 32u;
    if (lastL == 7u && k == 7u)
        return 96u;
    if (lastL == 9u && (k == 4u || k == 5u || k == 6u))
        return 8u;
    if (lastL == 9u && k == 7u)
        return 72u;
    if (lastL == 10u && (k == 4u || k == 5u))
        return 8u;
    if (lastL == 10u && (k == 6u || k == 7u))
        return 40u;
    return 0u;
}

int lzmesh_u4_k_in_range(unsigned k) {
    return k <= 7u; /* k MUST stay in 0..7 */
}

uint8_t lzmesh_u4_lane_final(uint8_t data, uint32_t P, unsigned m) {
    return (uint8_t)(data | (uint8_t)((P << (m & 7u)) & 0xffu));
}

/* S5.3.a u4-owned remainder (G-TERM): escape payload past C0 + overhang-2. */
int lzmesh_u4_term_is_escape(unsigned R) {
    return R >= 3u;
}

uint32_t lzmesh_u4_term_clamp(uint32_t end, uint32_t ds) {
    return end > ds ? ds : end; /* overhang +2 clamps to ds, never rejects */
}

/* S2.3 COMP header gates (C2/C3/C4/C5/C6). */
int lzmesh_u4_comp_gates_ok(uint32_t ds, uint32_t bo, uint32_t fo) {
    if (ds == 0u)
        return 0; /* C2 */
    if (ds > LZMESH_U1_DS_MAX)
        return 0; /* C3 per-block ds ceiling (S6.5) */
    if (bo < 9u)
        return 0; /* C4 */
    if (bo > fo)
        return 0; /* C5 */
    if (fo >= ds)
        return 0; /* C6 strict */
    return 1;
}

/* --- Huffman core (S3.7): package-merge + w23 + Kraft + canonical rbit --- */
static uint32_t lzmesh_u4_clz32(uint32_t v) {
    uint32_t n = 0;
    uint32_t bit = 1u << 31;
    if (v == 0u)
        return 32u;
    while ((v & bit) == 0u) {
        n++;
        bit >>= 1;
    }
    return n;
}

unsigned lzmesh_u4_w23(unsigned nsym, unsigned maxlen) {
    unsigned w;
    if (nsym == 0u)
        return 0u;
    w = 34u - lzmesh_u4_clz32((uint32_t)nsym);
    return w < maxlen ? w : maxlen;
}

/* One package-merge pass at limit L (KMT with parent pointers).
 * Caller scratch: idx[nsym] + items[9*L*nsym u32] + sel[2*L*nsym B]
 * (see lzmesh_u4_build_items_u32/sel_bytes; PERF: no alloc).
 * Item triple: (weight, childA, childB); childA==EMPTY => singleton
 * with symbol in childB. Returns 1 on usable lengths. */
#define LZMESH_U4_PM_EMPTY 0xffffffffu

static int lzmesh_u4_pm_pass(const uint32_t *freq, unsigned nsym, unsigned L,
                             unsigned char *lens, unsigned *idx,
                             uint32_t *items, unsigned char *sel) {
    unsigned i, d, m, n;
    if (L == 0u || L > 32u || freq == NULL || lens == NULL || idx == NULL
        || items == NULL || sel == NULL)
        return 0;
    for (i = 0; i < nsym; i++)
        idx[i] = i;
    for (i = 1; i < nsym; i++) { /* insertion sort by (freq, sym) */
        unsigned t = idx[i];
        unsigned j = i;
        while (j > 0u
               && (freq[idx[j - 1u]] > freq[t]
                   || (freq[idx[j - 1u]] == freq[t] && idx[j - 1u] > t))) {
            idx[j] = idx[j - 1u];
            j--;
        }
        idx[j] = t;
    }
    m = 0u;
    while (m < nsym && freq[idx[m]] == 0u)
        m++;
    n = nsym - m; /* live symbols */
    if (n == 0u)
        return 0;
    /* Degenerate n==1: single len-1 code (Kraft 0x8000). The S3.8 two-1-bit
     * shape is meta-level (needs a dummy symbol); symbol-level n==1 fails
     * the exact Kraft gate in build -> caller rolls back to RAW (S5.5).
     * Unreachable via mode_trivial all-equal->REPEAT in any case. */
    if (n == 1u) {
        for (i = 0; i < nsym; i++)
            lens[i] = 0u;
        lens[idx[m]] = 1u;
        return 1;
    }
    for (i = 0; i < nsym; i++)
        lens[i] = 0u;
    if (nsym > 256u)
        return 0;
    {
        /* KMT lists with parent pointers; strides sized by nsym. */
        unsigned ss = 3u * nsym; /* triples per level (cap + stage) */
        unsigned bs = 2u * nsym; /* sel bytes per level */
        unsigned nlc[32];
        unsigned cap = 2u * n - 2u;
        unsigned dcur, k;
        for (dcur = 0; dcur < L; dcur++)
            nlc[dcur] = 0u;
        for (i = 0; i < n; i++) { /* lists[0] = sorted singletons */
            items[3u * i] = freq[idx[m + i]];
            items[3u * i + 1u] = LZMESH_U4_PM_EMPTY;
            items[3u * i + 2u] = idx[m + i];
        }
        nlc[0] = n;
        for (dcur = 1; dcur < L; dcur++) {
            uint32_t *pv = items + 3u * ss * (dcur - 1u);
            uint32_t *cu = items + 3u * ss * dcur;
            unsigned nl = nlc[dcur - 1u];
            unsigned np = 0u;
            unsigned a, b, c;
            for (a = 0; a + 1u < nl; a += 2u) { /* package pairs */
                cu[3u * (cap + np)] = pv[3u * a] + pv[3u * (a + 1u)];
                cu[3u * (cap + np) + 1u] = a;
                cu[3u * (cap + np) + 2u] = a + 1u;
                np++;
            }
            a = 0u; /* merge packages with singletons, keep cap */
            b = 0u;
            c = 0u;
            while (c < cap && (a < np || b < n)) {
                uint32_t wa =
                    (a < np) ? cu[3u * (cap + a)] : 0xffffffffu;
                uint32_t wb = (b < n) ? freq[idx[m + b]] : 0xffffffffu;
                if (wa <= wb) {
                    cu[3u * c] = wa;
                    cu[3u * c + 1u] = cu[3u * (cap + a) + 1u];
                    cu[3u * c + 2u] = cu[3u * (cap + a) + 2u];
                    a++;
                } else {
                    cu[3u * c] = wb;
                    cu[3u * c + 1u] = LZMESH_U4_PM_EMPTY;
                    cu[3u * c + 2u] = idx[m + b];
                    b++;
                }
                c++;
            }
            nlc[dcur] = c;
        }
        for (d = 0; d < L; d++) /* selection bitmaps clear */
            for (k = 0; k < bs; k++)
                sel[bs * d + k] = 0u;
        for (k = 0; k < nlc[L - 1u]; k++) /* top level: all selected */
            sel[bs * (L - 1u) + k] = 1u;
        d = L;
        while (d-- > 1u) { /* packages pull children down */
            uint32_t *cu = items + 3u * ss * d;
            for (k = 0; k < nlc[d]; k++) {
                if (sel[bs * d + k] != 0u
                    && cu[3u * k + 1u] != LZMESH_U4_PM_EMPTY) {
                    sel[bs * (d - 1u) + cu[3u * k + 1u]] = 1u;
                    sel[bs * (d - 1u) + cu[3u * k + 2u]] = 1u;
                }
            }
        }
        for (d = 0; d < L; d++) /* len = selected-singleton levels */
            for (k = 0; k < nlc[d]; k++) {
                uint32_t *cu = items + 3u * ss * d;
                if (sel[bs * d + k] != 0u
                    && cu[3u * k + 1u] == LZMESH_U4_PM_EMPTY)
                    lens[cu[3u * k + 2u]]++;
            }
    }
    return 1;
}

/* Forward: Kraft gate used by build below, defined after (C11, no implicits). */
uint32_t lzmesh_u4_kraft16(const unsigned char *lens, unsigned nsym);

/* Caller scratch sizes for lzmesh_u4_build (PERF: carve from u1 scratch;
 * idx needs nsym u32 on top). */
size_t lzmesh_u4_build_items_u32(unsigned nsym, unsigned maxlen) {
    return (size_t)9 * (size_t)nsym * (size_t)maxlen;
}

size_t lzmesh_u4_build_sel_bytes(unsigned nsym, unsigned maxlen) {
    return (size_t)2 * (size_t)nsym * (size_t)maxlen;
}

/* Full build: w23 limit, doubling rebuild on overflow (S3.7). Kraft gate
 * is EXACT (==0x10000 else fail per S3.7); infeasible returns 0 and the
 * caller rolls back to RAW (S5.5). Correct PM output is complete for n>=2
 * so the exact gate passes; n==1 degenerate fails here by design. */
int lzmesh_u4_build(const uint32_t *freq, unsigned nsym, unsigned maxlen,
                    unsigned char *lens, unsigned *idx,
                    uint32_t *items, unsigned char *sel) {
    unsigned lim;
    if (freq == NULL || lens == NULL || nsym == 0u || nsym > 256u
        || maxlen == 0u || maxlen > 32u || idx == NULL || items == NULL
        || sel == NULL)
        return 0;
    lim = lzmesh_u4_w23(nsym, maxlen);
    if (lim == 0u)
        lim = 1u;
    for (;;) {
        if (lzmesh_u4_pm_pass(freq, nsym, lim, lens, idx, items, sel)
            && lzmesh_u4_kraft16(lens, nsym) == LZMESH_U4_KRAFT16)
            return 1;
        if (lim >= maxlen)
            return 0;
        lim *= 2u; /* overflow doubles quantum and rebuilds */
        if (lim > maxlen)
            lim = maxlen;
    }
}

uint32_t lzmesh_u4_kraft16(const unsigned char *lens, unsigned nsym) {
    uint64_t sum = 0u;
    unsigned i;
    if (lens == NULL)
        return 0u;
    for (i = 0; i < nsym; i++)
        if (lens[i] != 0u && lens[i] <= 16u)
            sum += (uint64_t)1 << (16u - lens[i]);
    return sum > 0xffffffffu ? 0xffffffffu : (uint32_t)sum;
}

int lzmesh_u4_kraft_ok(const unsigned char *lens, unsigned nsym) {
    return lzmesh_u4_kraft16(lens, nsym) == LZMESH_U4_KRAFT16;
}

uint32_t lzmesh_u4_rbit(uint32_t code, unsigned len) {
    uint32_t r = 0u;
    unsigned i;
    for (i = 0; i < len; i++) {
        r = (r << 1) | (code & 1u);
        code >>= 1;
    }
    return r;
}

/* Canonical ascending per-length, stored bit-reversed LSB-first (S3.7).
 * Caller gates Kraft-exact via lzmesh_u4_kraft_ok (P-D4/P-E3). */
void lzmesh_u4_canon(const unsigned char *lens, unsigned nsym,
                     uint32_t *codes) {
    uint32_t count[33];
    uint32_t nextcode[33];
    uint32_t code;
    unsigned i, l;
    if (lens == NULL || codes == NULL)
        return;
    for (l = 0; l < 33u; l++)
        count[l] = 0u;
    for (i = 0; i < nsym; i++)
        if (lens[i] != 0u && lens[i] < 33u)
            count[lens[i]]++;
    code = 0u;
    nextcode[0] = 0u;
    for (l = 1; l < 33u; l++) {
        code = (code + count[l - 1u]) << 1;
        nextcode[l] = code;
    }
    for (i = 0; i < nsym; i++)
        codes[i] = 0u;
    for (i = 0; i < nsym; i++) {
        if (lens[i] != 0u && lens[i] < 33u) {
            codes[i] = lzmesh_u4_rbit(nextcode[lens[i]], lens[i]);
            nextcode[lens[i]]++;
        }
    }
}

/* S3.8 meta-degenerate emit-time shape (E-B6): a single distinct meta
 * value MUST map to two 1-bit codes (value + dummy). lzmesh_u4_build
 * rejects n==1 via the exact Kraft gate by design (symbol level rolls
 * back to RAW per S5.5; no meta rollback exists), so merge emit MUST
 * call this instead of build when the 11 meta values are all equal.
 * Dummy = lowest unused index (byte-identity of the pick is merge /
 * battery work). Resulting Kraft: 2*2^15 == 0x10000 exact. */
void lzmesh_u4_meta_single_lens(unsigned value, unsigned nsym,
                                unsigned char *lens) {
    unsigned i;
    if (lens == NULL || nsym < 2u || value >= nsym)
        return;
    for (i = 0; i < nsym; i++)
        lens[i] = 0u;
    lens[value] = 1u;
    for (i = 0; i < nsym; i++)
        if (i != value) {
            lens[i] = 1u;
            break;
        }
}

/* Bit cost of a Huffman candidate over counts (rollback input, S5.5). */
uint64_t lzmesh_u4_huff_bits(const uint32_t *freq,
                             const unsigned char *lens, unsigned nsym) {
    uint64_t bits = 0u;
    unsigned i;
    if (freq == NULL || lens == NULL)
        return 0u;
    bits = LZMESH_U4_HDR73; /* const73 header cost */
    for (i = 0; i < nsym; i++)
        bits += (uint64_t)freq[i] * (uint64_t)lens[i];
    return bits;
}

/* S2.5 footer emit: five u16 LE (endianness G-FOOTEND). */
void lzmesh_u4_footer_emit(uint8_t *p, uint32_t modes, uint32_t tok,
                           uint32_t len, uint32_t lit, uint32_t dist) {
    uint32_t v[5];
    unsigned i;
    if (p == NULL)
        return;
    v[0] = modes;
    v[1] = tok;
    v[2] = len;
    v[3] = lit;
    v[4] = dist;
    for (i = 0; i < 5u; i++) {
        p[2u * i] = (uint8_t)(v[i] & 0xffu);
        p[2u * i + 1u] = (uint8_t)((v[i] >> 8) & 0xffu);
    }
}

/* u9 forward decls (defined below/after; C11 needs decls before
 * want_comp/encode use them). */
int lzmesh_u7_comp_keep(uint32_t D, uint32_t fo, size_t outpos, size_t n,
                        uint32_t ds, uint32_t bo, uint32_t litc,
                        int first_block);
int lzmesh_u9_is_run(const uint8_t *src, size_t size);
int lzmesh_u9_run_layout(size_t size, uint32_t *lenB, uint32_t *modes,
                         uint32_t *bo, uint32_t *fo);
size_t lzmesh_u9_run_emit(uint8_t *dst, size_t dst_capacity, size_t size,
                          uint8_t value);
int lzmesh_u10_l0_layout(size_t size, uint32_t *lenB, uint32_t *modes,
                         uint32_t *bo, uint32_t *fo);
size_t lzmesh_u10_l0_emit(uint8_t *dst, size_t dst_capacity, size_t size,
                          uint8_t value);
int lzmesh_u12_want(const uint8_t *src, size_t size, int level);
size_t lzmesh_u12_emit(uint8_t *dst, size_t dst_capacity,
                       const uint8_t *src, size_t size);
/* u15 fwd decl (SHAPE-P-LONG G4-relaxed; defined at end, reuses u12 emit). */
int lzmesh_u15_want(const uint8_t *src, size_t size, int level);
/* u16 fwd decls (M12 multi-block L0; defined at end). */
#define LZMESH_U16_LITMAX 62880u /* S4.2 REPEAT-lit ceiling exact */
int lzmesh_u16_l0_nblocks(size_t size);
size_t lzmesh_u16_l0_blocksize(size_t size, unsigned k, unsigned i);
int lzmesh_u16_l0_want(const uint8_t *src, size_t size);
size_t lzmesh_u16_l0_emit(uint8_t *dst, size_t dst_capacity, size_t size,
                          uint8_t value);
/* COMP-attempt seam for lzmesh_encode (u9: run-shape live).
 * v2 CLOSES: G-BOFO (Q1) / G-MAP (Q2) / G-LENENC-long (Q5+Q6) /
 * G-SB (Q32) / G-END (Q25) / G-H2W (Q31) / G-SHORT (Q30) / entry
 * (Q20 full-form; `level` here is BARE post-strip) / anchor (Q28).
 * LIVE: all-equal runs n>=22 at levels 1/5/9 emit single-token
 * rep0 no-H COMP (TIER-1+TIER-2+Q1+Q18 via comp_keep; no size
 * compare); level 0 runs n>=22 emit L0 litonly COMP (u10: tc1/
 * dc0/litc==ds, tok 0xC0 per S3.13+S5.7c, n<=65535 u16-count
 * ceiling U10-CNT); p-periodic non-runs (p 2..8) at levels 1/5/9
 * emit single-token new-dist no-H COMP (u12 SHAPE-P, same gates).
 * STILL RAW fail-safe (S5.9.a): non-periodic, n<22 (TIER-2 veto),
 * general COMP (scheduler, R-100 general fo, R-002 F5, Huffman
 * lane/bit packer). U9-R1/R2/R3 need oracle cells at merge. */
int lzmesh_u4_want_comp(const uint8_t *src, size_t size, int level,
                        void *scratch) {
    uint32_t lenB, modes, bo, fo;
    (void)scratch; /* run path is scratch-free (scan + O(1) layout). */
    if (!lzmesh_u3_level_parse_ok(level))
        return 0;
    if (src == NULL || size <= 1u)
        return 0;
    if (size > (size_t)LZMESH_U1_DS_MAX)
        return 0; /* Q23: >MAX rejects (RAW path agrees). */
    if (!lzmesh_u9_is_run(src, size)) {
        if (lzmesh_u12_want(src, size, level))
            return 1; /* u12 SHAPE-P (frozen). */
        return lzmesh_u15_want(src, size, level); /* u15 LONG or 0. */
    }
    if (level == 0) {
        /* u10 L0 litonly run (S5.7c tc1/dc0/litc==ds, S3.13 tok
         * 0xC0): same measure-then-gate, litc=size (Q18).
         * u16: size>LITMAX single litc breaches S4.2 (M12 both
         * reject) -> multi-block path (n<=65535; above stays RAW). */
        if (size > (size_t)LZMESH_U16_LITMAX)
            return lzmesh_u16_l0_want(src, size);
        if (!lzmesh_u10_l0_layout(size, &lenB, &modes, &bo, &fo))
            return 0;
        (void)lenB;
        (void)modes;
        return lzmesh_u7_comp_keep((uint32_t)size, fo, (size_t)fo + 10u,
                                   size, (uint32_t)size, bo,
                                   (uint32_t)size, 1);
    }
    if (!lzmesh_u9_run_layout(size, &lenB, &modes, &bo, &fo))
        return 0; /* size<10: no run shape (TIER-2 vetoes anyway). */
    (void)lenB;
    (void)modes;
    /* u9 measure-then-gate (R-100 sidestep for runs): D=ds single
     * block (U9-R3); outpos=fo+10 pre-ff; no size compare (S5.3). */
    return lzmesh_u7_comp_keep((uint32_t)size, fo, (size_t)fo + 10u, size,
                               (uint32_t)size, bo, 1u, 1);
}

/* u7 v2 wiring: Q1 header emit + Q17 new-sel + S5.3/Q18 keep-decision.
 * Pure helpers for the merge scheduler; no behavior change (fail-safe
 * RAW stands until parse + lane/bit packer land; u9 run-COMP live). */
void lzmesh_u7_comp_header_emit(uint8_t *p, uint32_t ds, uint32_t bo,
                               uint32_t fo) {
    if (p == NULL)
        return;
    p[0] = 0x01; /* COMP tag (S2.1); header Q1: ds u32LE @1, bo u16LE
                  * @5, fo u16LE @7; block len = fo+10. Caller gates
                  * C2/C4/C5/C6 via lzmesh_u4_comp_gates_ok first. */
    p[1] = (uint8_t)(ds & 0xffu);
    p[2] = (uint8_t)((ds >> 8) & 0xffu);
    p[3] = (uint8_t)((ds >> 16) & 0xffu);
    p[4] = (uint8_t)((ds >> 24) & 0xffu);
    p[5] = (uint8_t)(bo & 0xffu);
    p[6] = (uint8_t)((bo >> 8) & 0xffu);
    p[7] = (uint8_t)(fo & 0xffu);
    p[8] = (uint8_t)((fo >> 8) & 0xffu);
}

uint32_t lzmesh_u7_new_sel(unsigned len_short) {
    /* Q17 (S3.9): new-dist len_short 0..31 -> sel 4..7 (bits 4:3 are
     * len-hi; no sel field for new). Caller packs via
     * lzmesh_u4_token(lit, sel, len_short & 7), gates len_short<=31
     * (Q6: 0..30 direct, 31 escape). */
    return 4u + ((len_short >> 3) & 3u);
}

int lzmesh_u7_comp_keep(uint32_t D, uint32_t fo, size_t outpos, size_t n,
                       uint32_t ds, uint32_t bo, uint32_t litc,
                       int first_block) {
    /* S5.3 + Q1 + Q18: TIER-1 D>fo (D==fo->RAW) + TIER-2 pre-ff
     * outpos<=n + Q1/C6 validity + Q18 first-block litc!=0. Returns 1
     * iff COMP kept, 0 takes RAW. Scheduler supplies D/fo/outpos from
     * speculative emit (R-100 sidestepped by measure-then-gate); no
     * COMP-vs-RAW size compare anywhere. */
    if (!lzmesh_u4_comp_gates_ok(ds, bo, fo))
        return 0;
    if (!lzmesh_u3_tier1_comp(D, fo))
        return 0;
    if (!lzmesh_u3_tier2_keep(outpos, n))
        return 0;
    if (first_block && litc == 0u)
        return 0;
    return 1;
}

/* === API glue (owner: u1) === */
size_t lzmesh_encode(uint8_t *dst, size_t dst_capacity,
                     const uint8_t *src, size_t src_size,
                     void *scratch, int level) {
    (void)scratch; /* RAW fallback is scratch-free; NULL==explicit identical. */

    /* Pre-S0 dispatch: entry matches FULL-form only (S1.2/S1.3/Q20);
     * invalid levels fail 0 before zero-handling (Q21). NOTE: header
     * still documents bare levels (O4 pre-freeze); coordinator must
     * update lzmesh.h. Bare/wide/negative all fail 0 (no masking). */
    if (!lzmesh_u1_level_ok(level))
        return 0;
    level = lzmesh_u1_strip(level); /* bare below strip point (S5.3) */
    if (level < 0)
        return 0;

    /* NULL gates (S1.7/API-SAFETY M1): src NULL legal iff len 0; dst NULL
     * returns 0 (Apple SIGSEGVs when cap suffices; port stays safe, G5). */
    if (src == NULL && src_size != 0)
        return 0;
    if (dst == NULL)
        return 0;

    /* Empty input -> single END byte (S1.7/S2.7). */
    if (src_size == 0) {
        if (dst_capacity < 1)
            return 0;
        dst[0] = (uint8_t)LZMESH_U1_TAG_END;
        return 1;
    }

    /* u9/u10/u12 COMP seam: want_comp is nonzero only for kept
     * run-shape COMP (levels 0/1/5/9, all-equal,
     * TIER-1+TIER-2+Q1+Q18) or kept u12 SHAPE-P (levels 1/5/9,
     * p-periodic non-run). Emit below; everything else falls
     * through to u1 RAW (S5.9.a). General COMP still blocked
     * (scheduler/R-100/R-002/HDRBIT). */
    if (lzmesh_u4_want_comp(src, src_size, level, scratch)) {
        size_t w;
        if (level == 0) {
            if (src_size > (size_t)LZMESH_U16_LITMAX)
                w = lzmesh_u16_l0_emit(dst, dst_capacity, src_size,
                                       src[0]);
            else
                w = lzmesh_u10_l0_emit(dst, dst_capacity, src_size,
                                       src[0]);
        } else if (lzmesh_u9_is_run(src, src_size))
            w = lzmesh_u9_run_emit(dst, dst_capacity, src_size, src[0]);
        else
            w = lzmesh_u12_emit(dst, dst_capacity, src, src_size);
        return w; /* 0 iff cap short (S4.5 no-trunc); never partial. */
    }

    /* Single-RAW-block ceiling: ds must fit u32 LE and ds <= MAX (S6.5 C3). */
    if (src_size > (size_t)LZMESH_U1_DS_MAX)
        return 0;

    /* Framing needs tag + u32 + payload + END = n+6; encode never
     * truncates (S4.5). n+6 cannot wrap: n <= MAX checked above. */
    if (dst_capacity < src_size + (size_t)LZMESH_U1_RAW_OVERHEAD)
        return 0;

    /* u32 LE layout derived from S1.7 enc1 vector (G7). */
    dst[0] = (uint8_t)LZMESH_U1_TAG_RAW;
    dst[1] = (uint8_t)(src_size & 0xffu);
    dst[2] = (uint8_t)((src_size >> 8) & 0xffu);
    dst[3] = (uint8_t)((src_size >> 16) & 0xffu);
    dst[4] = (uint8_t)((src_size >> 24) & 0xffu);
    memmove(dst + 5, src, src_size); /* memmove: alias-safe (G12). */
    dst[5 + src_size] = (uint8_t)LZMESH_U1_TAG_END;
    return src_size + (size_t)LZMESH_U1_RAW_OVERHEAD;
}

size_t lzmesh_encode_scratch_size(int level) {
    return lzmesh_u1_scratch_for(level);
}

/* === v2 wiring: COMP header/token/escape/mode helpers (owner: u7) === */
/* Applies Q1 (header widths), Q6/Q17 (token len fields), Q5 (escape
 * chain), Q18 (first-block litc), S5.5 (mode order). Q2 verified in
 * u4 pack/emit (no change). R-100/R-002/scheduler/lane-bit packer
 * still block COMP bytes; want_comp stays fail-safe. */

/* NOTE: lzmesh_u7_comp_header_emit lives in the seam section above
 * (sibling u7-racer copy, Q1-identical bytes); kept once to avoid a
 * duplicate definition. This section holds the rest. */

/* Q1 PROVEN: COMP block length = fo+10. */
uint32_t lzmesh_u7_comp_block_len(uint32_t fo) {
    return fo + 10u;
}

/* Q6 PROVEN rep token: (lit<<6)|(rep<<3)|len_short, rep in {0,1,2}
 * (never 3; caller gates via lzmesh_u4_rep_emittable), len_short
 * 0..6 direct, 7 -> escape (payload via len_escape_write below). */
uint8_t lzmesh_u7_token_rep(unsigned lit, unsigned rep,
                            unsigned len_short) {
    /* u9: lit is 2-bit (S3.9/Q17); &3 matches u4_token (was &7,
     * overflowed into sel for lit>=4). */
    return (uint8_t)(((lit & 3u) << 6) | ((rep & 7u) << 3)
        | (len_short & 7u));
}

/* Q17 PROVEN: new-dist tokens carry 5-bit len_short in token bits
 * 4:0 (bit5 = new flag; bits 4:3 = len-hi, NOT sel). len_short
 * 0..30 direct, 31 -> escape (Q6). u4_sel(new)=4 alone drops
 * len-hi for len_short >= 8; this constructor keeps it. */
uint8_t lzmesh_u7_token_new(unsigned lit, unsigned len_short) {
    /* u9: lit &3 (2-bit grammar; was &7, bit8 silently dropped). */
    return (uint8_t)(((lit & 3u) << 6) | (1u << 5)
        | (len_short & 0x1fu));
}

/* Q5/Q6 PROVEN escape payload: rest = value - escape; rest <= 254
 * -> 1B; rest >= 255 -> marker 0xFF + u32LE(rest). Returns bytes
 * written (1 or 5); out must hold 5B. S3.13 check: mc 16777213,
 * escape 7 -> rest 16777206 -> ff f6 ff ff 00. */
unsigned lzmesh_u7_len_escape_write(uint32_t rest, uint8_t *out) {
    if (out == NULL)
        return 0u;
    if (rest <= 254u) {
        out[0] = (uint8_t)rest;
        return 1u;
    }
    out[0] = 0xffu;
    out[1] = (uint8_t)(rest & 0xffu);
    out[2] = (uint8_t)((rest >> 8) & 0xffu);
    out[3] = (uint8_t)((rest >> 16) & 0xffu);
    out[4] = (uint8_t)((rest >> 24) & 0xffu);
    return 5u;
}

/* Q18 PROVEN: first COMP block with literal_count == 0 MUST reject
 * on decode. Encoder MUST NOT emit it. Later blocks: any litc
 * legal at this gate (replay gates are decoder-side). */
int lzmesh_u7_first_block_litc_ok(uint32_t litc, int is_first) {
    if (is_first && litc == 0u)
        return 0;
    return 1;
}

/* S5.5 mode order per stream: 0 -> RAW; all-equal -> REPEAT;
 * 8n <= n+73 (n <= 10) -> RAW; else HUFFMAN candidate (caller
 * runs speculative HUF, rolls back iff bits >= 8n via
 * lzmesh_u4_huff_rollback). Streams in Q2 lane order:
 * [lit,tok,len,dist]. litc==0 + is_first MUST NOT reach COMP
 * at all (first_block_litc_ok above, Q18). */
void lzmesh_u7_block_modes(const uint32_t count[4], const int all_eq[4],
                           unsigned modes[4]) {
    unsigned i;
    if (count == NULL || all_eq == NULL || modes == NULL)
        return;
    for (i = 0u; i < 4u; i++)
        modes[i] = lzmesh_u4_mode_trivial(count[i], all_eq[i]);
}

/* === run-shape no-H COMP (owner: u9) === */
/* Single-token rep0 run COMP for all-equal inputs (levels 1/5/9).
 * Shape: lit[B]/c1/REPEAT, tok[0x07]/c1/REPEAT, len escape
 * c1-REPEAT (n<=264) or c5-RAW (n>=265), dist/c0/RAW; bo==fo
 * (no-H lane region empty, S3.3/S3.13); footer + END. Gates via
 * lzmesh_u7_comp_keep (S5.3, no size compare). S5.9.a non-parity
 * single parse; byte-identity NOT claimed (U9-R1 order / U9-R2 LE /
 * U9-R3 D-def need oracle cells). PERF: one early-exit O(n) scan +
 * O(1) emit; scratch-free; alias-safe (scan completes before any
 * dst write). */
int lzmesh_u9_is_run(const uint8_t *src, size_t size) {
    size_t i;
    uint8_t v;
    if (src == NULL || size == 0u)
        return 0;
    v = src[0];
    for (i = 1u; i < size; i++)
        if (src[i] != v)
            return 0;
    return 1;
}

int lzmesh_u9_run_layout(size_t size, uint32_t *lenB, uint32_t *modes,
                         uint32_t *bo, uint32_t *fo) {
    uint32_t rest, lb, m;
    int len_eq;
    if (size < 10u || size > (size_t)LZMESH_U1_DS_MAX)
        return 0;
    if (lenB == NULL || modes == NULL || bo == NULL || fo == NULL)
        return 0;
    rest = (uint32_t)size - 10u; /* ml=size-1, mc=size-3, esc 7 */
    lb = rest <= 254u ? 1u : 5u;
    if (lb == 1u) {
        len_eq = 1; /* single value trivially all-equal */
    } else {
        uint8_t b0 = 0xffu;
        uint8_t b1 = (uint8_t)(rest & 0xffu);
        uint8_t b2 = (uint8_t)((rest >> 8) & 0xffu);
        uint8_t b3 = (uint8_t)((rest >> 16) & 0xffu);
        uint8_t b4 = (uint8_t)((rest >> 24) & 0xffu);
        len_eq = (b0 == b1 && b1 == b2 && b2 == b3 && b3 == b4);
    }
    m = lzmesh_u4_mode_trivial(lb, len_eq);
    *modes = lzmesh_u4_modes_pack(LZMESH_U4_MODE_REPEAT, m,
                                  LZMESH_U4_MODE_REPEAT,
                                  LZMESH_U4_MODE_RAW);
    *bo = 9u + 1u + 1u + lb; /* hdr + lit1B + tok1B + len + dist0B */
    *fo = *bo;
    *lenB = lb;
    return 1;
}

size_t lzmesh_u9_run_emit(uint8_t *dst, size_t dst_capacity, size_t size,
                          uint8_t value) {
    uint32_t lenB, modes, bo, fo, ds;
    uint8_t tok, lenb[5];
    size_t need, s;
    if (dst == NULL)
        return 0;
    if (!lzmesh_u9_run_layout(size, &lenB, &modes, &bo, &fo))
        return 0;
    need = (size_t)fo + 10u + 1u; /* block + END */
    if (dst_capacity < need)
        return 0;
    ds = (uint32_t)size;
    if (!lzmesh_u4_comp_gates_ok(ds, bo, fo))
        return 0; /* belt-and-braces; comp_keep already gated */
    if (9u + 2u + lenB != bo)
        return 0; /* layout invariant; emit nothing */
    tok = lzmesh_u4_token(0u, 0u, 7u); /* lit0/rep0/esc = 0x07 (Q6+Q18; U7-LIT0: lit field 0 for litc==1, first byte pre-token per MERGE-M7) */
    if (lzmesh_u7_len_escape_write((uint32_t)size - 10u, lenb) != lenB)
        return 0;
    lzmesh_u7_comp_header_emit(dst, ds, bo, fo);
    /* Payload in [9,bo): fetch order lit,tok,len (U9-R1 flip site:
     * reorder these stores if the oracle cell rejects). */
    s = 9u;
    dst[s++] = value; /* LIT (REPEAT 1B = first byte, Q18) */
    dst[s++] = tok; /* TOK (REPEAT 1B) */
    if (lenB == 1u) {
        dst[s++] = lenb[0]; /* LEN (REPEAT 1B) */
    } else {
        dst[s++] = lenb[0]; /* LEN (RAW 5B) */
        dst[s++] = lenb[1];
        dst[s++] = lenb[2];
        dst[s++] = lenb[3];
        dst[s++] = lenb[4];
    }
    /* DIST c0: 0 bytes. */
    lzmesh_u4_footer_emit(dst + fo, modes, 1u, lenB, 1u, 0u);
    dst[fo + 10u] = (uint8_t)LZMESH_U1_TAG_END;
    return need;
}

/* === L0 litonly run-shape no-H COMP (owner: u10) === */
/* Single-token L0 COMP for all-equal inputs at level 0 (S5.7c L0
 * row: no match finding, tc1 dc0 litc==ds; S3.13 E00-'A'22 pin).
 * Shape: lit[B]/cn/REPEAT, tok[0xC0]/c1/REPEAT, len escape
 * c1-REPEAT (n<=258) or c5-RAW (n>=259), dist/c0/RAW; bo==fo
 * (no-H lane region empty, S3.3/S3.13); footer + END. Token 0xC0
 * = lit3-esc/rep0/ml2 (Q6/Q16/Q17); lit_run=n-1 via extra=n-4
 * (Q5; C18-forced), rep0 ml2 overhangs exactly 2 -> truncate to
 * ds (Q14/S4.4). Gates via lzmesh_u7_comp_keep (S5.3, no size
 * compare; litc=n passes Q18). n<=65535 u16-count ceiling
 * (U10-CNT); shares U9-R1/R2/R3 assumptions. S5.9.a non-parity
 * single parse. PERF: O(1) past u9 is_run scan; scratch-free. */
int lzmesh_u10_l0_layout(size_t size, uint32_t *lenB, uint32_t *modes,
                         uint32_t *bo, uint32_t *fo) {
    uint32_t rest, lb, m;
    int len_eq;
    if (size < 10u || size > 65535u)
        return 0; /* TIER-2 vetoes <22 anyway; u16 litc (U10-CNT) */
    if (lenB == NULL || modes == NULL || bo == NULL || fo == NULL)
        return 0;
    rest = (uint32_t)size - 4u; /* lit_run=size-1, esc 3 (Q5) */
    lb = rest <= 254u ? 1u : 5u;
    if (lb == 1u) {
        len_eq = 1; /* single value trivially all-equal */
    } else {
        uint8_t b0 = 0xffu;
        uint8_t b1 = (uint8_t)(rest & 0xffu);
        uint8_t b2 = (uint8_t)((rest >> 8) & 0xffu);
        uint8_t b3 = (uint8_t)((rest >> 16) & 0xffu);
        uint8_t b4 = (uint8_t)((rest >> 24) & 0xffu);
        len_eq = (b0 == b1 && b1 == b2 && b2 == b3 && b3 == b4);
    }
    m = lzmesh_u4_mode_trivial(lb, len_eq);
    *modes = lzmesh_u4_modes_pack(LZMESH_U4_MODE_REPEAT, m,
                                  LZMESH_U4_MODE_REPEAT,
                                  LZMESH_U4_MODE_RAW);
    *bo = 9u + 1u + 1u + lb; /* hdr + lit1B + tok1B + len + dist0B */
    *fo = *bo;
    *lenB = lb;
    return 1;
}

size_t lzmesh_u10_l0_emit(uint8_t *dst, size_t dst_capacity, size_t size,
                          uint8_t value) {
    uint32_t lenB, modes, bo, fo, ds;
    uint8_t tok, lenb[5];
    size_t need, s;
    if (dst == NULL)
        return 0;
    if (!lzmesh_u10_l0_layout(size, &lenB, &modes, &bo, &fo))
        return 0;
    need = (size_t)fo + 10u + 1u; /* block + END */
    if (dst_capacity < need)
        return 0;
    ds = (uint32_t)size;
    if (!lzmesh_u4_comp_gates_ok(ds, bo, fo))
        return 0; /* belt-and-braces; comp_keep already gated */
    if (9u + 2u + lenB != bo)
        return 0; /* layout invariant; emit nothing */
    tok = lzmesh_u4_token(3u, 0u, 0u); /* lit3-esc/rep0/ml2 = 0xC0 (S3.13) */
    if (lzmesh_u7_len_escape_write((uint32_t)size - 4u, lenb) != lenB)
        return 0;
    lzmesh_u7_comp_header_emit(dst, ds, bo, fo);
    /* Payload in [9,bo): fetch order lit,tok,len (U9-R1 CONFIRMED). */
    s = 9u;
    dst[s++] = value; /* LIT (REPEAT 1B = first byte, Q18) */
    dst[s++] = tok; /* TOK (REPEAT 1B) */
    if (lenB == 1u) {
        dst[s++] = lenb[0]; /* LEN (REPEAT 1B) */
    } else {
        dst[s++] = lenb[0]; /* LEN (RAW 5B) */
        dst[s++] = lenb[1];
        dst[s++] = lenb[2];
        dst[s++] = lenb[3];
        dst[s++] = lenb[4];
    }
    /* DIST c0: 0 bytes. */
    lzmesh_u4_footer_emit(dst + fo, modes, 1u, lenB, (uint32_t)size, 0u);
    dst[fo + 10u] = (uint8_t)LZMESH_U1_TAG_END;
    return need;
}

/* === periodic single-new-dist no-H COMP, levels 1/5/9 (owner: u12) === */
/* SHAPE-P: p-periodic non-run input (smallest p in 2..8) emits one
 * new-dist token: lit = first p bytes (c-p RAW), tok =
 * token_new(V1=p-1, mc=n-p-2) c1 REPEAT, len = lit-extra? +
 * len-extra? (c-lc RAW/REPEAT), dist = [p-1] sb0 (d=p) c1 REPEAT;
 * bo==fo (no suffix bits, d<=8), footer (1,lc,p,1) + END. S3.10
 * N35 `7f`+`00` (mc31 ml33) pins this class (period-2 n=35).
 * First token consumes V+1=p lits (M10/M11-forced); total n exact.
 * Parse: single take at p (backext none; +1hash cost always stays;
 * +1/+2rep0 gated dead; floors via u3_take_floor_ok); finder
 * determinism via exact per-table slot check (Q26/Q31, dual-hb).
 * Gates via comp_keep (S5.3, no size compare). S5.9.a single parse;
 * byte-identity NOT claimed (U12-P0/U12-L1VIS/U12-HB/R-002/L9-low-
 * alpha gaps). PERF: early-exit scans + O(1) emit; scratch-free. */
#define LZMESH_U12_PMIN 2u
#define LZMESH_U12_PMAX 8u /* d=p<=8 -> sb0, no suffix (S3.11) */
#define LZMESH_U12_C1 0x995D97CB4C1DB100ULL /* CONST-TABLE #1 (u2-dup) */
#define LZMESH_U12_C2 0x97CB4C1DB1000000ULL /* CONST-TABLE #2 (u2-dup) */
#define LZMESH_U12_C3 0x3779B100U /* CONST-TABLE #3 (u2-dup) */

/* Smallest p in 2..8 with s[i]==s[i-p] for all i>=p; 0 if none.
 * Runs never reach here (want_comp is_run arm first). */
int lzmesh_u12_period(const uint8_t *src, size_t size) {
    unsigned p;
    size_t i;
    if (src == NULL)
        return 0;
    for (p = LZMESH_U12_PMIN; p <= LZMESH_U12_PMAX; p++) {
        if (size < (size_t)p + 2u)
            continue; /* FORMAT min ml>=2 (S3.9.b) */
        for (i = (size_t)p; i < size; i++)
            if (src[i] != src[i - (size_t)p])
                break;
        if (i == size)
            return (int)p;
    }
    return 0;
}

/* 2B rep-d1 head live at q (S5.8 slot0)? Unloadable/pos0 -> 0. */
int lzmesh_u12_rep2_live(const uint8_t *s, size_t n, size_t q) {
    if (s == NULL || q == 0u || q + 2u > n)
        return 0;
    return s[q] == s[q - 1u] && s[q + 1u] == s[q];
}

static uint64_t lzmesh_u12_load(const uint8_t *p, unsigned n) {
    uint64_t w = 0u;
    unsigned i;
    for (i = 0u; i < n; i++)
        w |= (uint64_t)p[i] << (8u * i); /* LE (S5.7/Q25) */
    return w;
}

static uint32_t lzmesh_u12_h1(uint64_t w, unsigned hb) {
    return (uint32_t)((w * LZMESH_U12_C1) >> (64u - hb));
}

static uint32_t lzmesh_u12_h2(uint64_t w, unsigned hb) {
    return (uint32_t)((w * LZMESH_U12_C2) >> (64u - hb));
}

static uint32_t lzmesh_u12_h3(uint32_t w) {
    return (w * LZMESH_U12_C3) >> 20u;
}

/* Exact finder-slot agreement at take pos p (S5.7/S5.8, Q26/Q31).
 * Inserts at 0..p-1 (dense, pos0 visited U12-P0); query at p must
 * read q=0 (d=p) on every live hash. Any insert (i,H) with i>=1
 * aliasing a live query slot -> outcome differs -> reject (RAW).
 * Big table (h1/h2) and small table (h3) scoped separately.
 * Checked under hb(n) AND hb(n-p) (S5.7d size-input OPEN U12-HB).
 * L1 (h1-only) needs h1 live: n>=p+7; L5/L9 h3 live via floor. */
int lzmesh_u12_slots_clean(const uint8_t *s, size_t n, size_t p,
                           int level) {
    static const unsigned bigL[2] = { 7u, 5u };
    unsigned hbv[2];
    int hbi, q, h;
    size_t i;
    if (s == NULL || p < 2u || p > 8u || n < p + 2u)
        return 0;
    if (level == 1 && p + 7u > n)
        return 0; /* G6: L1 h1 must be loadable at p */
    hbv[0] = lzmesh_u2_hash_bits(n, level);
    hbv[1] = lzmesh_u2_hash_bits(n - p, level);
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
            if (p + Lq > n)
                continue; /* dead query */
            hqp = lzmesh_u12_load(s + p, Lq);
            S = (q == 0) ? lzmesh_u12_h1(hqp, hb)
                : lzmesh_u12_h2(hqp, hb);
            for (i = 0u; i < p; i++) {
                for (h = 0; h < 2; h++) { /* big-table inserts */
                    unsigned Lh = bigL[h];
                    uint32_t T;
                    if (level == 1 && h > 0)
                        break;
                    if (i + Lh > n)
                        continue;
                    T = (h == 0)
                        ? lzmesh_u12_h1(lzmesh_u12_load(s + i, Lh), hb)
                        : lzmesh_u12_h2(lzmesh_u12_load(s + i, Lh), hb);
                    if (T == S && i != 0u)
                        return 0;
                }
            }
        }
        if (level != 1) { /* small-table query h3 */
            uint32_t S, T;
            if (p + 3u > n)
                return 0; /* h3 must be live */
            S = lzmesh_u12_h3((uint32_t)lzmesh_u12_load(s + p, 3u));
            for (i = 0u; i < p; i++) {
                if (i + 3u > n)
                    continue;
                T = lzmesh_u12_h3((uint32_t)lzmesh_u12_load(s + i, 3u));
                if (T == S && i != 0u)
                    return 0;
            }
        }
    }
    return 1;
}

int lzmesh_u12_layout(size_t size, unsigned p, uint32_t *lenB,
                      uint32_t *lenC, uint32_t *modes, uint32_t *bo,
                      uint32_t *fo) {
    uint32_t mc, lc, mlen, lenb;
    uint8_t lb[6];
    unsigned li = 0u, i;
    int all_eq = 1;
    if (p < LZMESH_U12_PMIN || p > LZMESH_U12_PMAX
        || size < (size_t)p + 2u || size > (size_t)LZMESH_U1_DS_MAX)
        return 0;
    if (lenB == NULL || lenC == NULL || modes == NULL || bo == NULL
        || fo == NULL)
        return 0;
    if (p - 1u > 2u) /* V1=p-1>2 -> lit esc3, extra p-4 1B */
        lb[li++] = (uint8_t)(p - 4u);
    mc = (uint32_t)size - (uint32_t)p - 2u;
    if (mc > 30u) { /* new-len esc31 (Q6); rest<=254->1B else 5B */
        uint8_t eb[5];
        unsigned eb_n = lzmesh_u7_len_escape_write(mc - 31u, eb);
        for (i = 0u; i < eb_n; i++)
            lb[li++] = eb[i];
    }
    lc = li;
    for (i = 1u; i < li; i++)
        if (lb[i] != lb[0])
            all_eq = 0;
    mlen = lzmesh_u4_mode_trivial(lc, all_eq);
    if (mlen == LZMESH_U4_MODE_HUFFMAN)
        return 0; /* lc<=6: unreachable; no-H only */
    lenb = (mlen == LZMESH_U4_MODE_REPEAT) ? 1u : lc;
    *modes = lzmesh_u4_modes_pack(LZMESH_U4_MODE_REPEAT, mlen,
                                  LZMESH_U4_MODE_RAW,
                                  LZMESH_U4_MODE_REPEAT);
    *bo = 9u + (uint32_t)p + 1u + lenb + 1u; /* hdr+lit+tok+len+dist */
    *fo = *bo;
    *lenB = lenb;
    *lenC = lc;
    return 1;
}

int lzmesh_u12_want(const uint8_t *src, size_t size, int level) {
    int p;
    size_t pp;
    uint32_t ml, lenB, lenC, modes, bo, fo;
    if (src == NULL || size <= 1u || size > (size_t)LZMESH_U1_DS_MAX)
        return 0;
    if (level != 1 && level != 5 && level != 9)
        return 0; /* L0 excluded: no finding (S5.7c) */
    p = lzmesh_u12_period(src, size);
    if (p < 2 || p > 8)
        return 0;
    pp = (size_t)p;
    ml = (uint32_t)size - (uint32_t)p;
    if (!lzmesh_u3_take_floor_ok(level, 0, ml))
        return 0; /* L1 fresh6 nominal (Q34), L5/L9 fresh3 */
    if (lzmesh_u12_rep2_live(src, size, pp)
        || lzmesh_u12_rep2_live(src, size, pp + 1u)
        || lzmesh_u12_rep2_live(src, size, pp + 2u))
        return 0; /* G4: +1/+2 rep0 + candidacy (S5.8) */
    if (!lzmesh_u12_slots_clean(src, size, pp, level))
        return 0; /* finder agreement (Q26/Q31/U12-HB) */
    if (!lzmesh_u12_layout(size, (unsigned)p, &lenB, &lenC, &modes,
                           &bo, &fo))
        return 0;
    (void)lenB;
    (void)lenC;
    (void)modes;
    return lzmesh_u7_comp_keep((uint32_t)size, fo, (size_t)fo + 10u,
                               size, (uint32_t)size, bo, (uint32_t)p,
                               1);
}

size_t lzmesh_u12_emit(uint8_t *dst, size_t dst_capacity,
                       const uint8_t *src, size_t size) {
    int p;
    uint32_t lenB, lenC, modes, bo, fo, ds, mc;
    uint8_t tok, lb[6];
    size_t need, s;
    unsigned li = 0u, i;
    if (dst == NULL || src == NULL)
        return 0;
    p = lzmesh_u12_period(src, size);
    if (p < 2 || p > 8)
        return 0;
    if (!lzmesh_u12_layout(size, (unsigned)p, &lenB, &lenC, &modes,
                           &bo, &fo))
        return 0;
    need = (size_t)fo + 10u + 1u; /* block + END */
    if (dst_capacity < need)
        return 0;
    ds = (uint32_t)size;
    if (!lzmesh_u4_comp_gates_ok(ds, bo, fo))
        return 0;
    if (9u + (uint32_t)p + 1u + lenB + 1u != bo)
        return 0;
    mc = ds - (uint32_t)p - 2u;
    tok = lzmesh_u7_token_new(
        ((unsigned)p - 1u > 2u) ? 3u : (unsigned)p - 1u,
        (mc > 30u) ? 31u : mc);
    if ((unsigned)p - 1u > 2u)
        lb[li++] = (uint8_t)((unsigned)p - 4u);
    if (mc > 30u) {
        uint8_t eb[5];
        unsigned eb_n = lzmesh_u7_len_escape_write(mc - 31u, eb);
        for (i = 0u; i < eb_n; i++)
            lb[li++] = eb[i];
    }
    if (li != lenC)
        return 0;
    if (lenC == 0u && lenB != 0u)
        return 0;
    if (lenC > 0u && lenB != 1u && lenB != li)
        return 0;
    lzmesh_u7_comp_header_emit(dst, ds, bo, fo);
    s = 9u;
    for (i = 0u; i < (unsigned)p; i++)
        dst[s++] = src[i]; /* LIT (RAW pB) */
    dst[s++] = tok; /* TOK (REPEAT 1B) */
    if (lenC > 0u) {
        if (lenB == 1u) {
            dst[s++] = lb[0]; /* LEN (REPEAT 1B) */
        } else {
            for (i = 0u; i < li; i++)
                dst[s++] = lb[i]; /* LEN (RAW lcB) */
        }
    }
    dst[s++] = (uint8_t)((unsigned)p - 1u); /* DIST sym sb0 (d=p) */
    if (s != bo)
        return 0; /* layout invariant; emit nothing */
    lzmesh_u4_footer_emit(dst + fo, modes, 1u, lenC, (uint32_t)p, 1u);
    dst[fo + 10u] = (uint8_t)LZMESH_U1_TAG_END;
    return need;
}

/* === L0 multi-block run COMP for n>LITMAX (owner: u16) === */
/* M12 closer: L0 runs n in (62880,65535] emit k=ceil(n/62880)
 * COMP blocks (even split; 62881 -> 31441+31440), each block a
 * u10-identical L0 shape (litc=ds_i<=62880 REPEAT, tok 0xC0,
 * extra=ds_i-4, footer 1/lenB/ds_i/0) + single END. Per-block
 * TIER-1 D=ds_i>fo (U9-R3 extended = U16-R3); TIER-2 total
 * pre-ff outpos<=n; Q18 first litc!=0; S2.8 walk sum==n.
 * Requires per-block first-byte pre-emit on later blocks (S4.1
 * block-entry rule; self-contained blocks). Split point halves
 * (oracle schedule unknown -> byte-identity open G8). n>65535
 * stays RAW (U10-CNT stands). S5.9.a single parse. PERF: O(n)
 * is_run scan (once, in want) + O(k) layout/emit; scratch-free. */
int lzmesh_u16_l0_nblocks(size_t size) {
    if (size < 10u || size > 65535u)
        return 0;
    if (size <= (size_t)LZMESH_U16_LITMAX)
        return 1;
    return (int)((size + (size_t)LZMESH_U16_LITMAX - 1u)
        / (size_t)LZMESH_U16_LITMAX);
}

size_t lzmesh_u16_l0_blocksize(size_t size, unsigned k, unsigned i) {
    size_t base, rem;
    if (k == 0u || i >= k)
        return 0u;
    base = size / (size_t)k;
    rem = size % (size_t)k;
    return base + (i < rem ? 1u : 0u);
}

int lzmesh_u16_l0_want(const uint8_t *src, size_t size) {
    int k;
    unsigned i;
    size_t outpos = 0u;
    if (src == NULL || !lzmesh_u9_is_run(src, size))
        return 0;
    k = lzmesh_u16_l0_nblocks(size);
    if (k < 2)
        return 0; /* single-block owned by frozen u10 path */
    for (i = 0u; i < (unsigned)k; i++) {
        size_t bs = lzmesh_u16_l0_blocksize(size, (unsigned)k, i);
        uint32_t lenB, modes, bo, fo;
        if (!lzmesh_u10_l0_layout(bs, &lenB, &modes, &bo, &fo))
            return 0;
        (void)lenB;
        (void)modes;
        if (!lzmesh_u4_comp_gates_ok((uint32_t)bs, bo, fo))
            return 0;
        if (!lzmesh_u3_tier1_comp((uint32_t)bs, fo))
            return 0;
        outpos += (size_t)fo + 10u;
    }
    if (!lzmesh_u3_tier2_keep(outpos, size))
        return 0;
    return 1; /* Q18: first litc=bs0!=0 */
}

size_t lzmesh_u16_l0_emit(uint8_t *dst, size_t dst_capacity, size_t size,
                          uint8_t value) {
    int k;
    unsigned i;
    size_t s = 0u, need = 1u; /* +END */
    uint8_t tok, lenb[5];
    if (dst == NULL)
        return 0;
    k = lzmesh_u16_l0_nblocks(size);
    if (k < 2)
        return 0;
    for (i = 0u; i < (unsigned)k; i++) { /* validate-all pass */
        size_t bs = lzmesh_u16_l0_blocksize(size, (unsigned)k, i);
        uint32_t lenB, modes, bo, fo;
        if (!lzmesh_u10_l0_layout(bs, &lenB, &modes, &bo, &fo))
            return 0;
        if (!lzmesh_u4_comp_gates_ok((uint32_t)bs, bo, fo))
            return 0;
        if (9u + 2u + lenB != bo)
            return 0;
        if (lzmesh_u7_len_escape_write((uint32_t)bs - 4u, lenb) != lenB)
            return 0;
        need += (size_t)fo + 10u;
    }
    if (dst_capacity < need)
        return 0;
    tok = lzmesh_u4_token(3u, 0u, 0u); /* 0xC0 */
    for (i = 0u; i < (unsigned)k; i++) { /* write pass */
        size_t bs = lzmesh_u16_l0_blocksize(size, (unsigned)k, i);
        uint32_t lenB, modes, bo, fo, ds;
        size_t t;
        if (!lzmesh_u10_l0_layout(bs, &lenB, &modes, &bo, &fo))
            return 0;
        ds = (uint32_t)bs;
        if (!lzmesh_u4_comp_gates_ok(ds, bo, fo))
            return 0;
        if (9u + 2u + lenB != bo)
            return 0;
        if (lzmesh_u7_len_escape_write(ds - 4u, lenb) != lenB)
            return 0;
        lzmesh_u7_comp_header_emit(dst + s, ds, bo, fo);
        t = s + 9u;
        dst[t++] = value; /* LIT (REPEAT 1B) */
        dst[t++] = tok; /* TOK (REPEAT 1B) */
        if (lenB == 1u) {
            dst[t++] = lenb[0];
        } else {
            dst[t++] = lenb[0];
            dst[t++] = lenb[1];
            dst[t++] = lenb[2];
            dst[t++] = lenb[3];
            dst[t++] = lenb[4];
        }
        if (t != s + bo)
            return 0;
        lzmesh_u4_footer_emit(dst + s + fo, modes, 1u, lenB, ds, 0u);
        s += (size_t)fo + 10u;
    }
    dst[s++] = (uint8_t)LZMESH_U1_TAG_END;
    return s == need ? need : 0;
}

/* === G4-relaxed periodic single-new-dist no-H COMP, levels 1/5/9 (owner: u15) === */
/* SHAPE-P-LONG: SAME bytes as u12 SHAPE-P (p-periodic 2..8 non-run
 * single-token new-dist no-H COMP, bo==fo, footer 1/lc/p/1 + END;
 * emit reuses u12_emit). Gate diff: SKIP u12 G4 (rep2-live at
 * p/p+1/p+2) iff long-take (ml>38, R-026 observed via
 * u3_long_take). S5.8 lazy order backext->long->cost->+1rep0->
 * +1hash->+2rep0: long takes immediately, +1 ignored, so +1/+2
 * rep0 candidacy cannot divert a long period match. u12 G4
 * over-conservative for long. u15 fires ONLY where u12_want==0
 * (want_comp checks u12 first) AND long AND period/floors/slots/
 * layout/comp_keep. Short-G4 stays RAW. Targets G4-class
 * periodics (AABA100). seq/text (Huffman) + L0-periodic + P9/10
 * (suffix lanes) stay RAW. S5.9.a posture; byte-identity NOT
 * claimed (inherit u12 gaps U12-P0/U12-L1VIS/U12-HB/R-002/
 * L9-low-alpha + U15-G4LONG order Q36 + L1 floor Q34). PERF: O(n)
 * period scan (once, after u12 fail) + O(1) gates; scratch-free. */
int lzmesh_u15_want(const uint8_t *src, size_t size, int level) {
    int p;
    size_t pp;
    uint32_t ml, lenB, lenC, modes, bo, fo;
    if (src == NULL || size <= 1u || size > (size_t)LZMESH_U1_DS_MAX)
        return 0;
    if (level != 1 && level != 5 && level != 9)
        return 0;
    p = lzmesh_u12_period(src, size);
    if (p < 2 || p > 8)
        return 0;
    pp = (size_t)p;
    ml = (uint32_t)size - (uint32_t)p;
    if (!lzmesh_u3_take_floor_ok(level, 0, ml))
        return 0;
    if (!lzmesh_u3_long_take(ml))
        return 0; /* short: u12 owns G4-clean; G4-shorts stay RAW. */
    /* SKIP G4: long-take short-circuits +1/+2 (S5.8, R-026). */
    if (!lzmesh_u12_slots_clean(src, size, pp, level))
        return 0;
    if (!lzmesh_u12_layout(size, (unsigned)p, &lenB, &lenC, &modes,
                           &bo, &fo))
        return 0;
    (void)lenB;
    (void)lenC;
    (void)modes;
    return lzmesh_u7_comp_keep((uint32_t)size, fo, (size_t)fo + 10u,
                               size, (uint32_t)size, bo, (uint32_t)p,
                               1);
}
