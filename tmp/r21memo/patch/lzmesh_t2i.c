/* R21-SEPTU2 (memo bed): T2 alloc-cache via dyld __interpose.
 * ZERO source delta on lzmesh_enc.c (tip-identical enc.o by construction).
 * Same policy as R20 T2 (e4940491): __thread best-fit 64-slot free-list,
 * malloc/free only; calloc/realloc stay real (uncached, still freed via us).
 * Passthrough = RTLD_NEXT malloc/free (dlsym, recursion-guarded with a
 * 1MB emergency buffer for init-time nested allocs). Single-thread bed
 * (bench/port_cli CLI path); __thread kept for shape parity.
 * T2STAT=1 env => destructor prints hits/misses to stderr. */
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <dlfcn.h>
#ifdef __APPLE__
#include <malloc/malloc.h>
#define T2I_USABLE(p) malloc_size(p)
#else
#include <malloc.h>
#define T2I_USABLE(p) malloc_usable_size(p)
#endif

#define T2I_NCACHE 64
#define T2I_MAXCACHE (16u << 20)
#define T2I_MAXTOTAL (64u << 20)

static __thread void *t2i_ptr[T2I_NCACHE];
static __thread size_t t2i_usz[T2I_NCACHE];
static __thread size_t t2i_retained;
static unsigned long long t2i_hits, t2i_miss, t2i_fhit, t2i_ffall;

static void *(*real_malloc)(size_t);
static void (*real_free)(void *);
static int t2i_resolving = 0;
static char t2i_emerg[1 << 20];
static size_t t2i_emerg_used = 0;

static void t2i_resolve(void) {
    if (real_malloc != NULL || t2i_resolving)
        return;
    t2i_resolving = 1;
    real_malloc = (void *(*)(size_t))dlsym(RTLD_NEXT, "malloc");
    real_free = (void (*)(void *))dlsym(RTLD_NEXT, "free");
    t2i_resolving = 0;
}

static int t2i_is_emerg(const void *p) {
    const char *c = (const char *)p;
    return c >= t2i_emerg && c < t2i_emerg + (ptrdiff_t)sizeof t2i_emerg;
}

void *t2i_malloc(size_t n) {
    int i, bi = -1;
    if (n != 0u) {
        for (i = 0; i < T2I_NCACHE; i++) {
            if (t2i_ptr[i] != NULL && t2i_usz[i] >= n
                && (bi < 0 || t2i_usz[i] < t2i_usz[bi])) {
                bi = i;
                if (t2i_usz[i] == n)
                    break;
            }
        }
        if (bi >= 0) {
            void *p = t2i_ptr[bi];
            t2i_retained -= t2i_usz[bi];
            t2i_ptr[bi] = NULL;
            t2i_usz[bi] = 0u;
            t2i_hits++;
            return p;
        }
    }
    t2i_miss++;
    t2i_resolve();
    if (real_malloc == NULL) { /* inside dlsym: emergency bump */
        size_t need = (n + 15u) & ~(size_t)15u;
        char *p;
        if (need == 0)
            need = 16;
        if (t2i_emerg_used + need > sizeof t2i_emerg)
            return NULL;
        p = t2i_emerg + t2i_emerg_used;
        t2i_emerg_used += need;
        return p;
    }
    return real_malloc(n);
}

void t2i_free(void *p) {
    size_t u;
    if (p == NULL || t2i_is_emerg(p))
        return;
    t2i_resolve();
    if (real_free == NULL)
        return; /* init-time: leak one, bounded */
    u = T2I_USABLE(p);
    if (u > T2I_MAXCACHE || t2i_retained + u > T2I_MAXTOTAL) {
        t2i_ffall++;
        real_free(p);
        return;
    }
    {
        int i;
        for (i = 0; i < T2I_NCACHE; i++) {
            if (t2i_ptr[i] == NULL) {
                t2i_ptr[i] = p;
                t2i_usz[i] = u;
                t2i_retained += u;
                t2i_fhit++;
                return;
            }
        }
    }
    t2i_ffall++;
    real_free(p);
}

typedef struct {
    const void *new_fn;
    const void *orig_fn;
} t2i_interpose_t;

__attribute__((used, section("__DATA,__interpose"))) static const t2i_interpose_t
    t2i_table[2] = {
        {(const void *)t2i_malloc, (const void *)malloc},
        {(const void *)t2i_free, (const void *)free},
    };

__attribute__((destructor)) static void t2i_report(void) {
    const char *e = getenv("T2STAT");
    if (e != NULL && *e != '\0')
        fprintf(stderr,
                "T2I hits=%llu miss=%llu freehit=%llu freefall=%llu "
                "retained=%zu emerg=%zu\n",
                t2i_hits, t2i_miss, t2i_fhit, t2i_ffall, t2i_retained,
                t2i_emerg_used);
}
