/* vtime.c — P21 ablation timing main: in-process enc, 11 batches x 3 reps.
 * Usage: ./vtime-V<X> <input.bin> <out.e09> ; level fixed 0xE09. stdout TSV.
 * SPDX-License-Identifier: 0BSD */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#include "lzmesh.h"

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

int main(int argc, char **argv)
{
	FILE *f;
	uint8_t *src, *dst;
	void *scratch;
	size_t cap = 1 << 20, len = 0, r, n, oe;
	uint64_t b[11];
	int k, rep;
	if (argc < 3) {
		fprintf(stderr, "usage: %s in.bin out.e09\n", argv[0]);
		return 2;
	}
	f = fopen(argv[1], "rb");
	if (!f)
		return 1;
	src = malloc(cap);
	dst = malloc(cap);
	if (!src || !dst)
		return 1;
	while ((r = fread(src + len, 1, cap - len, f)) > 0)
		len += r;
	fclose(f);
	n = len;
	scratch = malloc(lzmesh_encode_scratch_size(0xE09));
	if (!scratch)
		return 1;
	for (k = 0; k < 2; k++)
		for (rep = 0; rep < 3; rep++)
			lzmesh_encode(dst, cap, src, n, scratch, 0xE09);
	for (k = 0; k < 11; k++) {
		uint64_t t0 = now_ns();
		for (rep = 0; rep < 3; rep++)
			lzmesh_encode(dst, cap, src, n, scratch, 0xE09);
		b[k] = now_ns() - t0;
	}
	qsort(b, 11, sizeof b[0], cmp64);
	oe = lzmesh_encode(dst, cap, src, n, scratch, 0xE09);
	f = fopen(argv[2], "wb");
	if (f) {
		fwrite(dst, 1, oe, f);
		fclose(f);
	}
	printf("vtime\t%s\t%lu\tmed_ns=%llu\tmin_ns=%llu\tout=%lu\n",
	       argv[0], (unsigned long)n,
	       (unsigned long long)(b[5] / 3), (unsigned long long)(b[0] / 3),
	       (unsigned long)oe);
	return 0;
}
