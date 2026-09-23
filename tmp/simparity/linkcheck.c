/* linkcheck: prove which libcompression each probe linked (own measurement).
 * prints dladdr(compression_encode_buffer) + full dyld image list filtered.
 */
#include <compression.h>
#include <stdio.h>
#include <string.h>
#include <dlfcn.h>
#include <mach-o/dyld.h>

int main(void) {
    Dl_info li;
    memset(&li, 0, sizeof li);
    if (dladdr((const void *)compression_encode_buffer, &li))
        printf("DLADDR encode=%s sym=%s\n", li.dli_fname ? li.dli_fname : "(null)",
               li.dli_sname ? li.dli_sname : "(null)");
    else printf("DLADDR FAIL\n");
    uint32_t n = _dyld_image_count();
    printf("IMAGES n=%u\n", n);
    for (uint32_t i = 0; i < n; i++) {
        const char *p = _dyld_get_image_name(i);
        if (p && strstr(p, "compression")) printf("IMG[%u]=%s\n", i, p);
    }
    return 0;
}
