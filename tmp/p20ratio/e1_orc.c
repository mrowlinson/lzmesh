/* e1_orc.c — P20 E1 oracle arm: Apple enc fixed cost via dlopen, in-process.
 * Same sweep as e1_port (zeros n=0/1/22/1000 x 4 sels, 11 batches). Pipe-harness
 * timing cannot resolve ~100us init floors (2-4ms spawn+pipe), so this probe
 * times compression_encode_buffer in-process, like the G4 host measurements.
 * Usage: ./e1_orc ; stdout TSV like e1_port with side=orc.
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

static const int SELS[4] = { 0xE00, 0xE01, 0xE05, 0xE09 };
static const size_t NS[4] = { 0, 1, 22, 1000 };
static const int REPS[4] = { 5000, 5000, 2000, 200 };

int main(void)
{
	void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
	enc_fn enc;
	sz_fn esz;
	uint8_t *src, *dst;
	uint64_t b[11];
	int si, ni, k, r;

	if (!h) {
		fprintf(stderr, "dlopen failed\n");
		return 1;
	}
	enc = (enc_fn)dlsym(h, "compression_encode_buffer");
	esz = (sz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
	if (!enc || !esz) {
		fprintf(stderr, "dlsym failed\n");
		return 1;
	}
	src = calloc(1000, 1);
	dst = malloc(1000 + 65536);
	if (!src || !dst)
		return 1;
	for (si = 0; si < 4; si++) {
		size_t sbsz = esz(SELS[si]);
		void *scratch = malloc(sbsz ? sbsz : 1);
		if (!scratch)
			return 1;
		for (ni = 0; ni < 4; ni++) {
			size_t n = NS[ni], er0 = 0;
			int reps = REPS[ni];
			for (k = 0; k < 2; k++)
				for (r = 0; r < reps; r++)
					er0 = enc(dst, n + 65536, src, n,
						  scratch, SELS[si]);
			for (k = 0; k < 11; k++) {
				uint64_t t0 = now_ns();
				for (r = 0; r < reps; r++)
					enc(dst, n + 65536, src, n,
					    scratch, SELS[si]);
				b[k] = now_ns() - t0;
			}
			qsort(b, 11, sizeof b[0], cmp64);
			printf("orc\t0x%X\t%lu\t%dx11\t%llu\t%llu\t%lu\n",
			       SELS[si], (unsigned long)n, reps,
			       (unsigned long long)(b[5] / (uint64_t)reps),
			       (unsigned long long)(b[0] / (uint64_t)reps),
			       (unsigned long)er0);
			fflush(stdout);
		}
		free(scratch);
	}
	free(src);
	free(dst);
	return 0;
}
