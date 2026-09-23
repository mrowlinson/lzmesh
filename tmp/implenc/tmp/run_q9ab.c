/* Q9 leg-(a) A-vs-B distinguisher rig (THROWAWAY, enc untouched).
 * Consumes Q9 answers: fill q9_answer[] with oracle mode tags
 * (0=RAW, 1=REPEAT, 2=spec-HUF; 0xFF=UNANSWERED), rebuild, rerun.
 * Ruling: a-vectors unanimous REPEAT => A; unanimous RAW => B;
 * controls MUST match (c11=1, c05=0) else SUITE-FAULT; any other
 * split => NEITHER (re-scope, do NOT flip oracle).
 * Build: cc -std=c11 -Wall -Wextra -I tmp/portrepo/include -c
 *   tmp/implenc/lzmesh_enc.c -o tmp/implenc/tmp/enc_q9.o &&
 *   cc -std=c11 -Wall -Wextra tmp/implenc/tmp/run_q9ab.c
 *   tmp/implenc/tmp/enc_q9.o -o tmp/implenc/tmp/run_q9ab
 */
#include <stdio.h>

unsigned lzmesh_pack1_mode(unsigned n, unsigned alleq);

struct vec {
    const char *name;
    unsigned n, alleq, predA, predB;
};

static const struct vec V[] = {
    {"a01", 1u, 1u, 1u, 0u}, {"a02", 2u, 1u, 1u, 0u},
    {"a03", 3u, 1u, 1u, 0u}, {"a04", 4u, 1u, 1u, 0u},
    {"a05", 5u, 1u, 1u, 0u}, {"a06", 6u, 1u, 1u, 0u},
    {"a07", 7u, 1u, 1u, 0u}, {"a08", 8u, 1u, 1u, 0u},
    {"a09", 9u, 1u, 1u, 0u}, {"a10", 10u, 1u, 1u, 0u},
    {"a11", 5u, 1u, 1u, 0u}, /* 5x00 symbol control */
    {"c11", 11u, 1u, 1u, 1u}, /* control: REPEAT both */
    {"c05", 5u, 0u, 0u, 0u}, /* control: RAW both */
};
#define NV (sizeof V / sizeof V[0])
#define UNANS 0xFFu

/* FILL ON Q9 RETURN: oracle mode tags per V[] order. */
static unsigned q9_answer[NV] = {
    UNANS, UNANS, UNANS, UNANS, UNANS, UNANS, UNANS,
    UNANS, UNANS, UNANS, UNANS, UNANS, UNANS
};

int main(void)
{
    unsigned i, unans = 0u, ora_matchA = 0u, ora_matchB = 0u;
    unsigned allA = 1u, allB = 1u, ctrl_ok = 1u;

    for (i = 0u; i < NV; i++) {
        unsigned o = lzmesh_pack1_mode(V[i].n, V[i].alleq);
        unsigned a = q9_answer[i];
        if (o == V[i].predA)
            ora_matchA++;
        if (o == V[i].predB)
            ora_matchB++;
        printf("%s n=%u alleq=%u oracle=%u predA=%u predB=%u q9=",
               V[i].name, V[i].n, V[i].alleq, o, V[i].predA, V[i].predB);
        if (a == UNANS) {
            unans++;
            printf("UNANSWERED\n");
            continue;
        }
        printf("%u\n", a);
        if (i < 11u) { /* a-vectors only */
            if (a != 1u)
                allA = 0u;
            if (a != 0u)
                allB = 0u;
        } else { /* controls */
            if (a != V[i].predA)
                ctrl_ok = 0u;
        }
    }
    printf("current-oracle: matchA=%u/13 matchB=%u/13 (expect 13/13 A: "
           "oracle encodes Reading A pending ruling)\n",
           ora_matchA, ora_matchB);
    if (unans > 0u) {
        printf("RULING: PENDING (%u/13 unanswered)\n", unans);
        return 0;
    }
    if (!ctrl_ok) {
        printf("RULING: SUITE-FAULT (control mismatch, not a ruling)\n");
        return 2;
    }
    if (allA && !allB) {
        printf("RULING: A (alleq-wins; keep L6148 order, assert overlap)\n");
        return 0;
    }
    if (allB && !allA) {
        printf("RULING: B (small-wins; flip L6148/L6150, assert overlap)\n");
        return 0;
    }
    printf("RULING: NEITHER (split; re-scope, do NOT flip oracle)\n");
    return 3;
}
