/* R24-MEMO Q1 bed: dec-only driver with EXACTLY-counted own allocs.
 * Usage: dec_nt <enc-file> ; decodes to nowhere (bytes hashed, not written).
 * Own allocs: exactly 3 mallocs (src/dst/scratch) + 3 frees; no stdio
 * (open/read/write syscalls only) so interpose totals minus driver == dec.
 * DECNT_NODEC=1: skip lzmesh_decode (calibration: expect exactly 3/3).
 * Exit 0 + xxhash-free FNV-1a of output on stdout (bytes gate vs port_cli).
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <fcntl.h>
#include <unistd.h>
#include <sys/stat.h>

#include "lzmesh.h"

int main(int argc, char **argv)
{
	int fd;
	struct stat st;
	uint8_t *src = NULL, *dst = NULL;
	void *scratch = NULL;
	size_t sc_size, ds = 0, got = 0, off = 0;
	ssize_t r;
	uint64_t h;
	size_t i;

	if (argc != 2)
		return 10;
	fd = open(argv[1], O_RDONLY);
	if (fd < 0)
		return 10;
	if (fstat(fd, &st) != 0 || st.st_size <= 0)
		return 10;
	src = malloc((size_t)st.st_size);
	if (!src)
		return 10;
	while (off < (size_t)st.st_size) {
		r = read(fd, src + off, (size_t)st.st_size - off);
		if (r <= 0)
			return 10;
		off += (size_t)r;
	}
	close(fd);
	if (getenv("DECNT_NODEC") == NULL) {
		ds = lzmesh_decoded_size(src, (size_t)st.st_size);
		if (ds == 0)
			return 10;
		dst = malloc(ds + 64);
		sc_size = lzmesh_decode_scratch_size();
		scratch = malloc(sc_size ? sc_size : 1);
		if (!dst || !scratch)
			return 10;
		got = lzmesh_decode(dst, ds + 64, src, (size_t)st.st_size,
		    scratch);
		if (got != ds)
			return 10;
		h = 1469598103934665603ULL;
		for (i = 0; i < got; i++) {
			h ^= dst[i];
			h *= 1099511628211ULL;
		}
		{
			char ob[64];
			int ol = snprintf(ob, sizeof ob, "%llu %llu\n",
			    (unsigned long long)got, (unsigned long long)h);
			if (ol > 0)
				(void)write(1, ob, (size_t)ol);
		}
		free(dst);
		free(scratch);
	} else {
		char ob[64];
		int ol = snprintf(ob, sizeof ob, "nodec %lld\n",
		    (long long)st.st_size);
		if (ol > 0)
			(void)write(1, ob, (size_t)ol);
	}
	free(src);
	return 0;
}
