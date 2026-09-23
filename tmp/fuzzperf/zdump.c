#include <stdio.h>
#include <string.h>
#include <stdint.h>
#include "lzmesh.h"
int main(void) {
    static uint8_t z[1024]; static uint8_t blob[1024];
    size_t n = lzmesh_encode(blob, sizeof blob, z, sizeof z, NULL, 5);
    fwrite(blob, 1, n, stdout);
    return 0;
}
