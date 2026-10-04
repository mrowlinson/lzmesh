/* R23-MEMO census_cli: decode stdin->stdout via instrumented dec copy,
 * census block to stderr. Bytes gate: stdout == port_cli dec stdout.
 * Usage: ./census_cli < enc.bin > dec.out 2> census.txt
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#include "lzmesh.h"
#include "dec_census.h"

static int read_all(uint8_t **out, size_t *out_len)
{
	size_t cap = 65536, len = 0, n;
	uint8_t *buf = malloc(cap);
	if (!buf)
		return -1;
	for (;;) {
		if (len == cap) {
			uint8_t *nb = realloc(buf, cap * 2);
			if (!nb) {
				free(buf);
				return -1;
			}
			buf = nb;
			cap *= 2;
		}
		n = fread(buf + len, 1, cap - len, stdin);
		len += n;
		if (n == 0)
			break;
	}
	*out = buf;
	*out_len = len;
	return 0;
}

int main(void)
{
	uint8_t *src = NULL, *dst = NULL;
	size_t src_len = 0, ds = 0, got = 0;
	void *scratch = NULL;
	size_t sc_size;

	if (read_all(&src, &src_len) != 0)
		return 10;
	ds = lzmesh_decoded_size(src, src_len);
	if (ds == 0)
		return 10;
	dst = malloc(ds + 64);
	sc_size = lzmesh_decode_scratch_size();
	scratch = malloc(sc_size ? sc_size : 1);
	if (!dst || !scratch)
		return 10;
	dec_census_reset();
	got = lzmesh_decode(dst, ds + 64, src, src_len, scratch);
	if (got != ds)
		return 10;
	if (fwrite(dst, 1, got, stdout) != got)
		return 10;
	dec_census_dump(stderr);
	free(src);
	free(dst);
	free(scratch);
	return 0;
}
