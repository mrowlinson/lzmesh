/* e6_scratch.c — P20 E6: query Apple enc/dec scratch sizes, 4 selectors, Air box.
 * Decides ENCSTRUCT F6: Air top tier = 8744844 (vendor rule) vs 8728460 (mapping).
 * Usage: ./e6_scratch ; stdout TSV: sel enc_scratch dec_scratch
 * SPDX-License-Identifier: 0BSD */
#include <dlfcn.h>
#include <stddef.h>
#include <stdio.h>

typedef size_t (*sz_fn)(int);

int main(void)
{
	void *h = dlopen("/usr/lib/libcompression.dylib", RTLD_NOW);
	sz_fn een, dde;
	static const int sels[4] = { 0xE00, 0xE01, 0xE05, 0xE09 };
	int i;

	if (!h) {
		fprintf(stderr, "dlopen failed\n");
		return 1;
	}
	een = (sz_fn)dlsym(h, "compression_encode_scratch_buffer_size");
	dde = (sz_fn)dlsym(h, "compression_decode_scratch_buffer_size");
	if (!een || !dde) {
		fprintf(stderr, "dlsym failed\n");
		return 1;
	}
	for (i = 0; i < 4; i++)
		printf("0x%X\t%lu\t%lu\n", sels[i],
		       (unsigned long)een(sels[i]),
		       (unsigned long)dde(sels[i]));
	return 0;
}
