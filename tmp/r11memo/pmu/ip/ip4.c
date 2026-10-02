#include <stddef.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static unsigned long long n, tot;
static unsigned long long h[65];
void *i4_set(void *d, int c, size_t z) {
    unsigned char *dd = d; size_t zz = z;
    n++; tot += z; h[z <= 64 ? z : 64]++;
    while (zz-- > 0) *dd++ = (unsigned char)c;
    return d;
}
typedef struct { const void *rep; const void *old; } t;
__attribute__((used, section("__DATA,__interpose"))) static const t
    ip4[] = { { (const void *)i4_set, (const void *)memset } };
__attribute__((destructor)) static void d4(void) {
    int i;
    if (!getenv("IP4")) return;
    fprintf(stderr, "IP4 n=%llu tot=%llu\nIP4H", n, tot);
    for (i = 0; i <= 64; i++) fprintf(stderr, " %llu", h[i]);
    fprintf(stderr, "\n");
}
