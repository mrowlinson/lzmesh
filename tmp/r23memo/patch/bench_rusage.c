/* SPDX-License-Identifier: 0BSD */
/* bench_rusage.c — R23-memo bed A: per-rep rusage census (load-proof counts).
 * Clone of bench.c enc path: 1 file, 1 level, N reps. Per rep records
 * getrusage(RUSAGE_SELF) deltas (minflt/majflt/nvcsw/nivcsw) + ns + out bytes.
 * ns printed for shape only (box load confounds wall); verdicts use counts.
 * Usage: ./bench_rusage [-n reps] [-l 0159] file
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/resource.h>
#include <time.h>

#include "lzmesh.h"

static const int LEVELS[] = { 0xE00, 0xE01, 0xE05, 0xE09 };

static uint64_t now_ns(void)
{
	struct timespec ts;
	clock_gettime(CLOCK_MONOTONIC, &ts);
	return (uint64_t)ts.tv_sec * 1000000000u + (uint64_t)ts.tv_nsec;
}

int main(int argc, char **argv)
{
	int reps = 7, li = 3, i, file_at = 1;
	uint8_t *src = NULL, *enc = NULL, *first = NULL;
	size_t n = 0, enc_cap, eret0 = 0;
	void *escratch = NULL;
	size_t esc_size;
	FILE *f;
	int level = LEVELS[3];

	for (i = 1; i < argc && argv[i][0] == '-'; i++) {
		if (strcmp(argv[i], "-n") == 0 && i + 1 < argc) {
			reps = atoi(argv[++i]);
			file_at = i + 1;
		} else if (strcmp(argv[i], "-l") == 0 && i + 1 < argc) {
			const char *p = strchr("0159", argv[++i][0]);
			if (p)
				li = (int)(p - "0159");
			file_at = i + 1;
		}
	}
	if (reps < 1 || file_at >= argc)
		return 2;
	level = LEVELS[li];
	f = fopen(argv[file_at], "rb");
	if (!f)
		return 2;
	fseek(f, 0, SEEK_END);
	n = (size_t)ftell(f);
	fseek(f, 0, SEEK_SET);
	src = malloc(n ? n : 1);
	if (!src)
		return 2;
	if (fread(src, 1, n, f) != n)
		return 2;
	fclose(f);
	enc_cap = n + 65536;
	enc = malloc(enc_cap);
	first = malloc(enc_cap);
	esc_size = lzmesh_encode_scratch_size(level);
	escratch = malloc(esc_size ? esc_size : 1);
	if (!enc || !first || !escratch || esc_size == 0)
		return 2;

	/* Warmup encode (mirrors bench.c): rep1 below = 2nd use. */
	eret0 = lzmesh_encode(enc, enc_cap, src, n, escratch, level);
	if (eret0 == 0 || eret0 > enc_cap)
		return 1;
	memcpy(first, enc, eret0);
	printf("# warmup eret0=%lu\n", (unsigned long)eret0);
	printf("# rep ns minflt majflt nvcsw nivcsw out\n");
	for (i = 0; i < reps; i++) {
		struct rusage r0, r1;
		uint64_t t0, dt;
		size_t er;
		getrusage(RUSAGE_SELF, &r0);
		t0 = now_ns();
		er = lzmesh_encode(enc, enc_cap, src, n, escratch, level);
		dt = now_ns() - t0;
		getrusage(RUSAGE_SELF, &r1);
		if (er != eret0 || memcmp(enc, first, eret0) != 0) {
			fprintf(stderr, "nondeterministic rep %d\n", i + 1);
			return 1;
		}
		printf("%d %llu %ld %ld %ld %ld %lu\n", i + 1,
		       (unsigned long long)dt,
		       (long)(r1.ru_minflt - r0.ru_minflt),
		       (long)(r1.ru_majflt - r0.ru_majflt),
		       (long)(r1.ru_nvcsw - r0.ru_nvcsw),
		       (long)(r1.ru_nivcsw - r0.ru_nivcsw),
		       (unsigned long)er);
	}
	free(src);
	free(enc);
	free(first);
	free(escratch);
	return 0;
}
