#pragma once
#include <stdint.h>
typedef struct {
    uint64_t q_cur, q_p1rep, q_p1hash, q_p2rep;
    uint64_t probe_rep, probe_hash;
    uint64_t rd_h1, rd_h2, rd_h3;
    uint64_t ext_rep, ext_h1, ext_h2, ext_h3;
    uint64_t takes, takes_new, takes_rep, take_len_sum;
    uint64_t lazy_entries, duel_r0win, duel_hwin, duel_n2win, duel_curwin;
    uint64_t bypass_long, bypass_repcur, takes_j4;
    uint64_t miss_queries, lit_bytes;
    uint64_t st_direct3, st_direct, st_direct1;
    uint64_t st_span3, st_span, st_span1;
    uint64_t st_flood3, st_flood2, st_flood1;
    uint64_t st_skip2, st_skip1, st_win2;
    uint64_t flood3_skip0, flood2_skip0, flood1_skip0;
    uint64_t visits;
    uint64_t drains, drain_entries;
    uint64_t skipped_p1hash;
    uint64_t ext_ctx[3];
    uint64_t rd_ctx[3];
} q5_t;
extern q5_t Q5;
extern int Q5_CTX;
