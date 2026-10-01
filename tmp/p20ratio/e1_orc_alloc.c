/* e1_orc_alloc.c — P20 E1 tiebreak: oracle tiny-n cost vs scratch provisioning.
 * e1_orc (scratch malloc-once, reused) measured e09 n=0 = 180ns/call, 860x below
 * the G4 host number (155us). Discriminates: NULL-scratch-per-call (library
 * allocates) vs fresh-malloc-per-call vs reuse. 21 reps each, median reported.
 * Usage: ./e1_orc_alloc ; stdout TSV.
 * SPDX-License-Identifier: 0BSD */
#include <dlfcn.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

static uint64_t now_ns(void)
{
	struct timespec ts;
	clock_gettime(CLOCK_MONOTONIC, &ts);
	return (uint64_t)ts.tv_sec * 1000000000u + (uint64_t)ts.tv_nsec;
}

static int cmp64(const void *a, const void *b)
{
	uint64_t x = *(const uint64_t *)a, y = *(const uint64_t *)b;
	return (x > y) - (x < y);
}

typedef size_t (*enc_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, int);
typedef size_t (*sz_fn)(int);

static enc_fn enc;

static uint64_t med21(uint64_t *b)
{
	qsort(b, 21, sizeof b[0], cmp64);
	return b[10];
}

int main(void)
{
	void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
	sz_fn esz;
	uint8_t *src, *dst;
	static const int sels[2] = { 0xE05, 0xE09 };
	static const size_t ns[3] = { 0, 22, 1000 };
	uint64_t b[21];
	int si, ni, r;

	if (!h)
		return 1;
	enc = (enc_fn)dlsym(h, "compression_encode_buffer");
	esz = (sz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
	if (!enc || !esz)
		return 1;
	src = calloc(1000, 1);
	dst = malloc(1000 + 65536);
	if (!src || !dst)
		return 1;
	for (si = 0; si < 2; si++) {
		size_t sbsz = esz(sels[si]);
		void *reuse = malloc(sbsz ? sbsz : 1);
		if (!reuse)
			return 1;
		for (ni = 0; ni < 3; ni++) {
			size_t n = ns[ni];
			/* a) NULL scratch per call */
			for (r = 0; r < 21; r++) {
				uint64_t t0 = now_ns();
				enc(dst, n + 65536, src, n, NULL, sels[si]);
				b[r] = now_ns() - t0;
			}
			printf("orc-null\t0x%X\t%lu\tmed_ns=%llu\n",
			       sels[si], (unsigned long)n,
			       (unsigned long long)med21(b));
			/* b) fresh malloc+free per call */
			for (r = 0; r < 21; r++) {
				void *s = malloc(sbsz ? sbsz : 1);
				uint64_t t0 = now_ns();
				enc(dst, n + 65536, src, n, s, sels[si]);
				b[r] = now_ns() - t0;
				free(s);
			}
			printf("orc-fresh\t0x%X\t%lu\tmed_ns=%llu\n",
			       sels[si], (unsigned long)n,
			       (unsigned long long)med21(b));
			/* c) reuse (e1_orc methodology, single-call batch) */
			for (r = 0; r < 21; r++) {
				uint64_t t0 = now_ns();
				enc(dst, n + 65536, src, n, reuse, sels[si]);
				b[r] = now_ns() - t0;
			}
			printf("orc-reuse\t0x%X\t%lu\tmed_ns=%llu\n",
			       sels[si], (unsigned long)n,
			       (unsigned long long)med21(b));
			fflush(stdout);
		}
		free(reuse);
	}
	free(src);
	free(dst);
	return 0;
}
