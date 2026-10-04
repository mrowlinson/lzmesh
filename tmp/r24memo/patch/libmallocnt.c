/* R24-MEMO Q1 bed: malloc-count census as interpose DYLIB (counts only).
 * ZERO delta on port tree: stock dec_nt driver runs UNMODIFIED under
 * DYLD_INSERT_LIBRARIES=libmallocnt.dylib. Counts every malloc/calloc/
 * realloc/free from OTHER images (own-image calls reach the original).
 * Destructor dumps totals to $MALLOCNT_OUT (or stderr). */
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static unsigned long long mn_calls[4];
static unsigned long long mn_bytes[4];

void *mn_malloc(size_t n)
{
	void *p = malloc(n); /* own-image => original */
	mn_calls[0]++;
	mn_bytes[0] += n;
	return p;
}

void *mn_calloc(size_t n, size_t s)
{
	void *p = calloc(n, s); /* own-image => original */
	mn_calls[1]++;
	mn_bytes[1] += n * s;
	return p;
}

void *mn_realloc(void *p, size_t n)
{
	void *q = realloc(p, n); /* own-image => original */
	mn_calls[2]++;
	mn_bytes[2] += n;
	return q;
}

void mn_free(void *p)
{
	free(p); /* own-image => original */
	mn_calls[3]++;
}

__attribute__((destructor)) static void mn_fini(void)
{
	const char *path = getenv("MALLOCNT_OUT");
	FILE *f = NULL;
	if (path && *path)
		f = fopen(path, "w");
	if (!f)
		f = stderr;
	fprintf(f, "malloc %llu %llu\n", mn_calls[0], mn_bytes[0]);
	fprintf(f, "calloc %llu %llu\n", mn_calls[1], mn_bytes[1]);
	fprintf(f, "realloc %llu %llu\n", mn_calls[2], mn_bytes[2]);
	fprintf(f, "free %llu\n", mn_calls[3]);
	if (f != stderr)
		fclose(f);
}

#ifdef __APPLE__
#define MN_INTERPOSE(rep, orig) \
	__attribute__((used)) static const void *mn_i_##rep##_t[2] \
	__attribute__((section("__DATA,__interpose"))) = \
	{ (const void *)(unsigned long)&mn_##rep, \
	  (const void *)(unsigned long)&orig }
MN_INTERPOSE(malloc, malloc);
MN_INTERPOSE(calloc, calloc);
MN_INTERPOSE(realloc, realloc);
MN_INTERPOSE(free, free);
#endif
