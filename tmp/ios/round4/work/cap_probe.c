/* cap_probe.c — M38 lzmesh_decode at cap=70000 (rig-style) vs cap=walk (CLI-style). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "lzmesh.h"

static uint8_t *slurp(const char *p, size_t *n)
{
	FILE *f = fopen(p, "rb");
	uint8_t *b;
	size_t cap = 4096, len = 0, k;
	if (!f)
		return NULL;
	b = malloc(cap);
	while ((k = fread(b + len, 1, cap - len, f)) > 0) {
		len += k;
		if (len == cap) {
			cap *= 2;
			b = realloc(b, cap);
		}
	}
	fclose(f);
	*n = len;
	return b;
}

int main(int argc, char **argv)
{
	size_t slen, walk, ssz;
	uint8_t *src, *dst;
	void *scratch;
	size_t caps[2];
	int i;

	if (argc != 2)
		return 2;
	src = slurp(argv[1], &slen);
	if (!src)
		return 2;
	walk = lzmesh_decoded_size(src, slen);
	ssz = lzmesh_decode_scratch_size();
	if (!ssz)
		ssz = 1;
	scratch = malloc(ssz);
	dst = malloc(70000);
	caps[0] = 70000;
	caps[1] = walk ? walk : 1024;
	printf("%s walk=%zu\n", argv[1], walk);
	for (i = 0; i < 2; i++) {
		size_t n = lzmesh_decode(dst, caps[i], src, slen, scratch);
		printf("  cap=%zu -> %zu\n", caps[i], n);
	}
	free(src);
	free(dst);
	free(scratch);
	return 0;
}
