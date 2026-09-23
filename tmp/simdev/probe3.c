#include <mach-o/dyld.h>
#include <stdint.h>
#include <stdio.h>

int main(void) {
    uint32_t n = _dyld_image_count();
    printf("dyld_image_count=%u\n", n);
    for (uint32_t i = 0; i < n; i++)
        printf("dyld_image[%u]=%s\n", i, _dyld_get_image_name(i));
    /* shared cache info, if linked */
    const char *(*p_cache)(void) = 0;
    (void)p_cache;
    fflush(stdout);
    return 0;
}
