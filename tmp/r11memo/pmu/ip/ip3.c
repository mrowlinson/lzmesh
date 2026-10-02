#include <stddef.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define NPC 4096
static void *pcs[NPC];
static unsigned long long cnt[NPC];
static unsigned long long nnpc, ntot, ndrop;
static int done;
static void rec(void *pc) {
    unsigned long long i;
    if (done) return;
    ntot++;
    for (i = 0; i < nnpc; i++)
        if (pcs[i] == pc) { cnt[i]++; return; }
    if (nnpc < NPC) { pcs[nnpc] = pc; cnt[nnpc] = 1; nnpc++; }
    else ndrop++;
}
void *i3_cpy(void *d, const void *s, size_t z) {
    unsigned char *dd = d; const unsigned char *ss = s;
    rec(__builtin_return_address(0));
    while (z-- > 0) *dd++ = *ss++;
    return d;
}
void *i3_mov(void *d, const void *s, size_t z) {
    unsigned char *dd = d; const unsigned char *ss = s;
    rec(__builtin_return_address(0));
    if (dd < ss) { while (z-- > 0) *dd++ = *ss++; }
    else if (dd > ss) { dd += z; ss += z; while (z-- > 0) *--dd = *--ss; }
    return d;
}
typedef struct { const void *rep; const void *old; } t;
__attribute__((used, section("__DATA,__interpose"))) static const t
    ip3[] = { { (const void *)i3_cpy, (const void *)memcpy },
              { (const void *)i3_mov, (const void *)memmove } };
__attribute__((destructor)) static void d3(void) {
    unsigned long long i;
    if (!getenv("IP3")) return;
    done = 1; /* R11: freeze before print (stdio self-traffic) */
    fprintf(stderr, "IP3 ntot=%llu nnpc=%llu ndrop=%llu\n", ntot, nnpc, ndrop);
    for (i = 0; i < nnpc; i++)
        fprintf(stderr, "IP3PC %p %llu\n", pcs[i], cnt[i]);
}
