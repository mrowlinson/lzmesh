/* R23-MEMO bed B driver: 1 file, 1 level, N reps; sets climb_rep per
 * rep via dlsym (0 = warmup). Verifies determinism every rep (bytes gate).
 * Usage: CLIMB_OUT=... DYLD_INSERT_LIBRARIES=libclimbstat.dylib
 *   ./bench_climb [-n reps] [-l 0159] file
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <dlfcn.h>

#include "lzmesh.h"

static const int LEVELS[] = { 0xE00, 0xE01, 0xE05, 0xE09 };

int main(int argc, char **argv)
{
	int reps = 7, li = 3, i, file_at = 1;
	uint8_t *src = NULL, *enc = NULL, *first = NULL;
	size_t n = 0, enc_cap, eret0 = 0;
	void *escratch = NULL;
	size_t esc_size;
	int level;
	FILE *f;
	int *repptr = NULL;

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
	if (reps < 1 || reps > 7 || file_at >= argc)
		return 2;
	repptr = dlsym(RTLD_DEFAULT, "climb_rep");
	if (!repptr) {
		fprintf(stderr, "no interpose lib (climb_rep missing)\n");
		return 2;
	}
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

	*repptr = 0;
	eret0 = lzmesh_encode(enc, enc_cap, src, n, escratch, level);
	if (eret0 == 0 || eret0 > enc_cap)
		return 1;
	memcpy(first, enc, eret0);
	printf("# warmup eret0=%lu\n", (unsigned long)eret0);
	for (i = 0; i < reps; i++) {
		size_t er;
		*repptr = i + 1;
		er = lzmesh_encode(enc, enc_cap, src, n, escratch, level);
		if (er != eret0 || memcmp(enc, first, eret0) != 0) {
			fprintf(stderr, "nondeterministic rep %d\n", i + 1);
			return 1;
		}
		printf("rep %d out %lu\n", i + 1, (unsigned long)er);
	}
	*repptr = 0;
	free(src);
	free(enc);
	free(first);
	free(escratch);
	return 0;
}
