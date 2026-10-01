/* q5main.c — hit-provenance census harness. Links q5_enc.c (instrumented
 * port sources) + lzmesh_dec.c (stock, for roundtrip only).
 * Usage: ./q5probe [-l 0159] file [file...]
 * Prints Q5 counters as TSV + derived per-take/per-pos ratios to stdout.
 * Exit 1 if encode fails. Bytes must match stock port_cli (checked by caller).
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "q5.h"
#include "lzmesh.h"

static void dump(const char *label, int level, size_t n, size_t m) {
    uint64_t st = Q5.st_direct3 + Q5.st_direct + Q5.st_direct1
        + Q5.st_span3 + Q5.st_span + Q5.st_span1
        + Q5.st_flood3 + Q5.st_flood2 + Q5.st_flood1
        + Q5.st_skip2 + Q5.st_skip1 + Q5.st_win2;
    uint64_t rd = Q5.rd_h1 + Q5.rd_h2 + Q5.rd_h3;
    uint64_t ext = Q5.ext_rep + Q5.ext_h1 + Q5.ext_h2 + Q5.ext_h3;
    double takes = (double)(Q5.takes ? Q5.takes : 1);
    double pos = (double)(n ? n : 1);
    printf("# q5 %s L%d n=%zu out=%zu\n", label, level, n, m);
    printf("takes\t%llu\tnew\t%llu\trep\t%llu\tmeanlen\t%.2f\n",
        (unsigned long long)Q5.takes, (unsigned long long)Q5.takes_new,
        (unsigned long long)Q5.takes_rep,
        Q5.takes ? (double)Q5.take_len_sum / takes : 0);
    printf("lazy\tentries\t%llu\tr0win\t%llu\thwin\t%llu\tn2win\t%llu\tcurwin\t%llu\tbypass_long\t%llu\tbypass_repcur\t%llu\tj4\t%llu\n",
        (unsigned long long)Q5.lazy_entries, (unsigned long long)Q5.duel_r0win,
        (unsigned long long)Q5.duel_hwin, (unsigned long long)Q5.duel_n2win,
        (unsigned long long)Q5.duel_curwin, (unsigned long long)Q5.bypass_long,
        (unsigned long long)Q5.bypass_repcur, (unsigned long long)Q5.takes_j4);
    printf("miss\tqueries\t%llu\tlitbytes\t%llu\n",
        (unsigned long long)Q5.miss_queries, (unsigned long long)Q5.lit_bytes);
    printf("query\tcur\t%llu\tp1rep\t%llu\tp1hash\t%llu\tp2rep\t%llu\tprobe_rep\t%llu\tprobe_hash\t%llu\n",
        (unsigned long long)Q5.q_cur, (unsigned long long)Q5.q_p1rep,
        (unsigned long long)Q5.q_p1hash, (unsigned long long)Q5.q_p2rep,
        (unsigned long long)Q5.probe_rep, (unsigned long long)Q5.probe_hash);
    printf("tableread\th1\t%llu\th2\t%llu\th3\t%llu\ttotal\t%llu\n",
        (unsigned long long)Q5.rd_h1, (unsigned long long)Q5.rd_h2,
        (unsigned long long)Q5.rd_h3, (unsigned long long)rd);
    printf("extend\trep\t%llu\th1\t%llu\th2\t%llu\th3\t%llu\ttotal\t%llu\n",
        (unsigned long long)Q5.ext_rep, (unsigned long long)Q5.ext_h1,
        (unsigned long long)Q5.ext_h2, (unsigned long long)Q5.ext_h3,
        (unsigned long long)ext);
    printf("store\tdirect\t%llu+%llu+%llu\tspan\t%llu+%llu+%llu\tflood\t%llu+%llu+%llu\tskip\t%llu+%llu\twin2\t%llu\ttotal\t%llu\n",
        (unsigned long long)Q5.st_direct3, (unsigned long long)Q5.st_direct,
        (unsigned long long)Q5.st_direct1, (unsigned long long)Q5.st_span3,
        (unsigned long long)Q5.st_span, (unsigned long long)Q5.st_span1,
        (unsigned long long)Q5.st_flood3, (unsigned long long)Q5.st_flood2,
        (unsigned long long)Q5.st_flood1, (unsigned long long)Q5.st_skip2,
        (unsigned long long)Q5.st_skip1, (unsigned long long)Q5.st_win2,
        (unsigned long long)st);
    printf("floodskip0\tf3\t%llu\tf2\t%llu\tf1\t%llu\n",
        (unsigned long long)Q5.flood3_skip0, (unsigned long long)Q5.flood2_skip0,
        (unsigned long long)Q5.flood1_skip0);
    printf("visit\t%llu\tdrains\t%llu\tentries\t%llu\tskip_p1hash\t%llu\n",
        (unsigned long long)Q5.visits, (unsigned long long)Q5.drains,
        (unsigned long long)Q5.drain_entries,
        (unsigned long long)Q5.skipped_p1hash);
    printf("ratio\tstores/take\t%.2f\tstores/pos\t%.2f\treads/take\t%.2f\text/take\t%.2f\tvisits/take\t%.2f\tprobes/take\t%.2f\n",
        (double)st / takes, (double)st / pos, (double)rd / takes,
        (double)ext / takes, (double)Q5.visits / takes,
        (double)(Q5.probe_rep + Q5.probe_hash) / takes);
    printf("ctx\text_cur\t%llu\text_p1\t%llu\text_p2\t%llu\trd_cur\t%llu\trd_p1\t%llu\trd_p2\t%llu\n",
        (unsigned long long)Q5.ext_ctx[0], (unsigned long long)Q5.ext_ctx[1],
        (unsigned long long)Q5.ext_ctx[2], (unsigned long long)Q5.rd_ctx[0],
        (unsigned long long)Q5.rd_ctx[1], (unsigned long long)Q5.rd_ctx[2]);
}

int main(int argc, char **argv) {
    int level = 9, i, first = 1;
    for (i = 1; i < argc && argv[i][0] == '-'; i++) {
        if (!strcmp(argv[i], "-l") && i + 1 < argc) {
            level = atoi(argv[++i]);
            if (level != 0 && level != 1 && level != 5 && level != 9) return 2;
        } else { fprintf(stderr, "usage: %s [-l 0159] file...\n", argv[0]); return 2; }
        first = i + 1;
    }
    if (first >= argc) { fprintf(stderr, "usage: %s [-l 0159] file...\n", argv[0]); return 2; }
    int algo = 0xE00 + level;
    size_t ssz = lzmesh_encode_scratch_size(algo);
    void *scratch = malloc(ssz ? ssz : 1);
    if (!scratch && ssz) return 2;
    for (i = first; i < argc; i++) {
        const char *path = argv[i];
        const char *label = strrchr(path, '/');
        label = label ? label + 1 : path;
        FILE *f = fopen(path, "rb");
        if (!f) { perror("fopen"); return 2; }
        fseek(f, 0, SEEK_END);
        long n = ftell(f);
        fseek(f, 0, SEEK_SET);
        if (n <= 0) { fprintf(stderr, "empty input\n"); return 2; }
        uint8_t *src = malloc((size_t)n);
        if (!src || fread(src, 1, (size_t)n, f) != (size_t)n) return 2;
        fclose(f);
        size_t cap = (size_t)n + 65536;
        uint8_t *out = malloc(cap);
        if (!out) return 2;
        memset(&Q5, 0, sizeof Q5);
        Q5_CTX = 0;
        size_t m = lzmesh_encode(out, cap, src, (size_t)n, scratch, algo);
        if (!m) { fprintf(stderr, "encode failed %s\n", path); return 1; }
        dump(label, level, (size_t)n, m);
        free(src); free(out);
    }
    return 0;
}
