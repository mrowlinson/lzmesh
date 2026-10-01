/* zrev.c — P21 zeros-oracle re-verify: port-vs-orc zeros-256k, order x source.
 * Arms: port-first/file | orc-first/file | port-first/calloc | orc-first/calloc.
 * 11 batches x 200 reps. stdout TSV. SPDX-License-Identifier: 0BSD */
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

static uint64_t arm(enc_fn fn, uint8_t *dst, size_t cap, const uint8_t *src,
		    size_t n, void *sc, int reps, size_t *outb)
{
	uint64_t b[11];
	int k, r;
	for (k = 0; k < 2; k++)
		for (r = 0; r < reps; r++)
			*outb = fn(dst, cap, src, n, sc, 0xE09);
	for (k = 0; k < 11; k++) {
		uint64_t t0 = now_ns();
		for (r = 0; r < reps; r++)
			fn(dst, cap, src, n, sc, 0xE09);
		b[k] = now_ns() - t0;
	}
	qsort(b, 11, sizeof b[0], cmp64);
	return b[5] / (uint64_t)reps;
}

int main(int argc, char **argv)
{
	void *h;
	enc_fn oenc;
	sz_fn oesz;
	FILE *f;
	uint8_t *fz, *cz, *dst;
	void *psc, *osc;
	size_t cap = 262144 + 65536, op, oo;
	if (argc < 2) {
		fprintf(stderr, "usage: %s zeros-256k.bin\n", argv[0]);
		return 2;
	}
	h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
	oenc = (enc_fn)dlsym(h, "compression_encode_buffer");
	oesz = (sz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
	f = fopen(argv[1], "rb");
	fz = malloc(262144);
	cz = calloc(262144, 1);
	dst = malloc(cap);
	if (!f || !fz || !cz || !dst)
		return 1;
	if (fread(fz, 1, 262144, f) != 262144)
		return 1;
	fclose(f);
	psc = malloc(lzmesh_encode_scratch_size(0xE09));
	osc = malloc(oesz(0xE09));
	printf("# arm med_ns out_bytes\n");
	printf("zrev\tport-first-file\t%llu\t",
	       (unsigned long long)arm(lzmesh_encode, dst, cap, fz, 262144, psc, 200, &op));
	printf("%lu\n", (unsigned long)op);
	printf("zrev\torc-second-file\t%llu\t",
	       (unsigned long long)arm(oenc, dst, cap, fz, 262144, osc, 200, &oo));
	printf("%lu\n", (unsigned long)oo);
	printf("zrev\torc-first-calloc\t%llu\t",
	       (unsigned long long)arm(oenc, dst, cap, cz, 262144, osc, 200, &oo));
	printf("%lu\n", (unsigned long)oo);
	printf("zrev\tport-second-calloc\t%llu\t",
	       (unsigned long long)arm(lzmesh_encode, dst, cap, cz, 262144, psc, 200, &op));
	printf("%lu\n", (unsigned long)op);
	return 0;
}
