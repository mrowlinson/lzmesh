#include <stddef.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static unsigned long long n1;
void *i1_memcpy(void *d, const void *s, size_t z) {
    unsigned char *dd = d; const unsigned char *ss = s; n1++;
    while (z-- > 0) *dd++ = *ss++;
    return d;
}
typedef struct { const void *rep; const void *old; } t;
__attribute__((used, section("__DATA,__interpose"))) static const t
    ip1[] = { { (const void *)i1_memcpy, (const void *)memcpy } };
__attribute__((destructor)) static void d1(void) {
    if (getenv("IP1")) fprintf(stderr, "IP1 memcpy=%llu\n", n1);
}
