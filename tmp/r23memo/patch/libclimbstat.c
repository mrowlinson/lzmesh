/* R23-MEMO bed B: malloc-latency-per-rep census as interpose DYLIB.
 * ZERO delta on port tree: stock bench/driver binaries run UNMODIFIED
 * under DYLD_INSERT_LIBRARIES=libclimbstat.dylib. Times every malloc/
 * calloc/realloc/free from OTHER images with mach_absolute_time; bins by
 * exported climb_rep (driver sets via dlsym; 0 = warmup/other, 1..7 reps).
 * Own-image calls reach the original (dyld rule, R21-septu2 verified).
 * Destructor dumps per-bin per-op calls + ticks + bytes to $CLIMB_OUT
 * (or stderr). No allocation in the timed path (static bins only). */
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <mach/mach_time.h>

#define CB_NBIN 8
#define CB_NOP 4 /* malloc calloc realloc free */

int climb_rep = 0; /* set by driver */

static unsigned long long cb_calls[CB_NBIN][CB_NOP];
static unsigned long long cb_ticks[CB_NBIN][CB_NOP];
static unsigned long long cb_bytes[CB_NBIN][CB_NOP];
static uint32_t cb_num = 0, cb_den = 0;

static inline int cb_bin(void)
{
	int b = climb_rep;
	return (b >= 0 && b < CB_NBIN) ? b : 0;
}

void *cb_malloc(size_t n)
{
	uint64_t t0 = mach_absolute_time();
	void *p = malloc(n); /* own-image => original */
	uint64_t dt = mach_absolute_time() - t0;
	int b = cb_bin();
	cb_calls[b][0]++;
	cb_ticks[b][0] += dt;
	cb_bytes[b][0] += n;
	return p;
}

void *cb_calloc(size_t n, size_t s)
{
	uint64_t t0 = mach_absolute_time();
	void *p = calloc(n, s); /* own-image => original */
	uint64_t dt = mach_absolute_time() - t0;
	int b = cb_bin();
	cb_calls[b][1]++;
	cb_ticks[b][1] += dt;
	cb_bytes[b][1] += n * s;
	return p;
}

void *cb_realloc(void *p, size_t n)
{
	uint64_t t0 = mach_absolute_time();
	void *q = realloc(p, n); /* own-image => original */
	uint64_t dt = mach_absolute_time() - t0;
	int b = cb_bin();
	cb_calls[b][2]++;
	cb_ticks[b][2] += dt;
	cb_bytes[b][2] += n;
	return q;
}

void cb_free(void *p)
{
	uint64_t t0 = mach_absolute_time();
	free(p); /* own-image => original */
	uint64_t dt = mach_absolute_time() - t0;
	int b = cb_bin();
	cb_calls[b][3]++;
	cb_ticks[b][3] += dt;
}

__attribute__((constructor)) static void cb_init(void)
{
	mach_timebase_info_data_t tb;
	mach_timebase_info(&tb);
	cb_num = tb.numer;
	cb_den = tb.denom;
}

__attribute__((destructor)) static void cb_fini(void)
{
	const char *path = getenv("CLIMB_OUT");
	FILE *f = NULL;
	int b, o;
	static const char *ops[CB_NOP] = { "malloc", "calloc", "realloc",
		"free" };
	if (path && *path)
		f = fopen(path, "w");
	if (!f)
		f = stderr;
	fprintf(f, "# timebase %u/%u\n", cb_num, cb_den);
	fprintf(f, "# bin op calls ticks bytes\n");
	for (b = 0; b < CB_NBIN; b++)
		for (o = 0; o < CB_NOP; o++)
			fprintf(f, "%d %s %llu %llu %llu\n", b, ops[o],
				cb_calls[b][o], cb_ticks[b][o], cb_bytes[b][o]);
	if (f != stderr)
		fclose(f);
}

#ifdef __APPLE__
#define CB_INTERPOSE(rep, orig) \
	__attribute__((used)) static const void *cb_i_##rep##_t[2] \
	__attribute__((section("__DATA,__interpose"))) = \
	{ (const void *)(unsigned long)&cb_##rep, \
	  (const void *)(unsigned long)&orig }
CB_INTERPOSE(malloc, malloc);
CB_INTERPOSE(calloc, calloc);
CB_INTERPOSE(realloc, realloc);
CB_INTERPOSE(free, free);
#endif
