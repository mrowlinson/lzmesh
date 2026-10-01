/* e1_port.c — P20 E1 port arm: port enc fixed cost, zeros n=0/1/22/1000 x 4 levels.
 * Bed-only scratch probe (links the staged liblzmesh.a). Reports median ns/call
 * over 11 timed batches; inner reps lift tiny-n arms off the 1us timer quantum.
 * Usage: ./e1_port ; stdout TSV: side level n inner_batches med_ns min_ns out_bytes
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

static const int LEVELS[4] = { 0xE00, 0xE01, 0xE05, 0xE09 };
static const size_t NS[4] = { 0, 1, 22, 1000 };
static const int REPS[4] = { 5000, 5000, 2000, 200 };

int main(void)
{
	uint8_t *src = calloc(1000, 1);
	uint8_t *dst = malloc(1000 + 65536);
	uint64_t b[11];
	int li, ni, k, r;

	if (!src || !dst)
		return 1;
	for (li = 0; li < 4; li++) {
		size_t esc = lzmesh_encode_scratch_size(LEVELS[li]);
		void *scratch = malloc(esc ? esc : 1);
		if (!scratch)
			return 1;
		for (ni = 0; ni < 4; ni++) {
			size_t n = NS[ni], er0 = 0;
			int reps = REPS[ni];
			/* warmup: 2 batches, also pins output size */
			for (k = 0; k < 2; k++)
				for (r = 0; r < reps; r++)
					er0 = lzmesh_encode(dst, n + 65536, src, n,
							    scratch, LEVELS[li]);
			for (k = 0; k < 11; k++) {
				uint64_t t0 = now_ns();
				for (r = 0; r < reps; r++)
					lzmesh_encode(dst, n + 65536, src, n,
						      scratch, LEVELS[li]);
				b[k] = now_ns() - t0;
			}
			qsort(b, 11, sizeof b[0], cmp64);
			printf("port\t0x%X\t%lu\t%dx11\t%llu\t%llu\t%lu\n",
			       LEVELS[li], (unsigned long)n, reps,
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
