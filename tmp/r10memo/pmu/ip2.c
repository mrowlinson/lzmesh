#include <stddef.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static unsigned long long n, tot;
static unsigned long long h[65];
static void hitz(size_t z) { n++; tot += z; h[z <= 64 ? z : 64]++; }
void *i2_cpy(void *d, const void *s, size_t z) {
    unsigned char *dd = d; const unsigned char *ss = s; hitz(z);
    while (z-- > 0) *dd++ = *ss++;
    return d;
}
void *i2_mov(void *d, const void *s, size_t z) {
    unsigned char *dd = d; const unsigned char *ss = s; hitz(z);
    if (dd < ss) { while (z-- > 0) *dd++ = *ss++; }
    else if (dd > ss) { dd += z; ss += z; while (z-- > 0) *--dd = *--ss; }
    return d;
}
typedef struct { const void *rep; const void *old; } t;
__attribute__((used, section("__DATA,__interpose"))) static const t
    ip2[] = { { (const void *)i2_cpy, (const void *)memcpy },
              { (const void *)i2_mov, (const void *)memmove } };
__attribute__((destructor)) static void d2(void) {
    int i;
    if (!getenv("IP2")) return;
    fprintf(stderr, "IP2 n=%llu tot=%llu\nIP2H", n, tot);
    for (i = 0; i <= 64; i++) fprintf(stderr, " %llu", h[i]);
    fprintf(stderr, "\n");
}
