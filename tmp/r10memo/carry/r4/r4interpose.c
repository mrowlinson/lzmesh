/* r4interpose.c — count memcpy+memmove calls via DYLD interposition.
 * Manual copies (no dlsym: RTLD_NEXT resolves to self under interpose).
 * memcpy = forward loop (matches Apple fwd semantics incl LZ77 overlap);
 * memmove = direction-correct. Output cmp-verified by the bed script.
 */
#include <stddef.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static unsigned long long r4_ncpy, r4_nmov;

void *r4_memcpy(void *d, const void *s, size_t z) {
    unsigned char *dd = d;
    const unsigned char *ss = s;
    r4_ncpy++;
    while (z-- > 0)
        *dd++ = *ss++;
    return d;
}

void *r4_memmove(void *d, const void *s, size_t z) {
    unsigned char *dd = d;
    const unsigned char *ss = s;
    r4_nmov++;
    if (dd < ss) {
        while (z-- > 0)
            *dd++ = *ss++;
    } else if (dd > ss) {
        dd += z;
        ss += z;
        while (z-- > 0)
            *--dd = *--ss;
    }
    return d;
}

typedef struct {
    const void *replacement;
    const void *replacee;
} r4_interpose_t;
__attribute__((used, section("__DATA,__interpose"))) static const r4_interpose_t
    r4_ip[] = { { (const void *)r4_memcpy, (const void *)memcpy },
                { (const void *)r4_memmove, (const void *)memmove } };

__attribute__((destructor)) static void r4_dump(void) {
    const char *e = getenv("R4COUNT");
    if (e && e[0])
        fprintf(stderr, "R4COUNT memcpy=%llu memmove=%llu\n", r4_ncpy,
                r4_nmov);
}
