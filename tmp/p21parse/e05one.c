/* e05one.c — P21 L9-vs-shared probe: port-vs-orc text-256k enc e05, 11x3.
 * stdout TSV. SPDX-License-Identifier: 0BSD */
#include <dlfcn.h>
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

typedef size_t (*enc_fn)(uint8_t *, size_t, const uint8_t *, size_t, void *, int);
typedef size_t (*sz_fn)(int);

int main(int argc, char **argv)
{
	void *h;
	enc_fn oenc;
	sz_fn oesz;
	FILE *f;
	uint8_t *src, *dst, *d2;
	void *psc, *osc;
	size_t cap = 262144 + 65536, pe, oe;
	uint64_t b[11];
	int k, r;
	if (argc < 2)
		return 2;
	h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
	oenc = (enc_fn)dlsym(h, "compression_encode_buffer");
	oesz = (sz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
	f = fopen(argv[1], "rb");
	src = malloc(cap);
	dst = malloc(cap);
	d2 = malloc(cap);
	if (!f || !src || !dst || !d2)
		return 1;
	if (fread(src, 1, 262144, f) != 262144)
		return 1;
	fclose(f);
	psc = malloc(lzmesh_encode_scratch_size(0xE05));
	osc = malloc(oesz(0xE05));
	for (k = 0; k < 2; k++)
		for (r = 0; r < 3; r++)
			lzmesh_encode(dst, cap, src, 262144, psc, 0xE05);
	for (k = 0; k < 11; k++) {
		uint64_t t0 = now_ns();
		for (r = 0; r < 3; r++)
			lzmesh_encode(dst, cap, src, 262144, psc, 0xE05);
		b[k] = now_ns() - t0;
	}
	qsort(b, 11, sizeof b[0], cmp64);
	printf("e05\tport\tmed_ns=%llu\tmin_ns=%llu\n",
	       (unsigned long long)(b[5] / 3), (unsigned long long)(b[0] / 3));
	for (k = 0; k < 2; k++)
		for (r = 0; r < 3; r++)
			oenc(dst, cap, src, 262144, osc, 0xE05);
	for (k = 0; k < 11; k++) {
		uint64_t t0 = now_ns();
		for (r = 0; r < 3; r++)
			oenc(dst, cap, src, 262144, osc, 0xE05);
		b[k] = now_ns() - t0;
	}
	qsort(b, 11, sizeof b[0], cmp64);
	printf("e05\torc\tmed_ns=%llu\tmin_ns=%llu\n",
	       (unsigned long long)(b[5] / 3), (unsigned long long)(b[0] / 3));
	pe = lzmesh_encode(dst, cap, src, 262144, psc, 0xE05);
	oe = oenc(d2, cap, src, 262144, osc, 0xE05);
	printf("e05\tsizes\tport=%lu\torc=%lu\t%s\n", (unsigned long)pe,
	       (unsigned long)oe,
	       (pe == oe && memcmp(dst, d2, pe) == 0) ? "IDENT" : "DIVERGE");
	return 0;
}
