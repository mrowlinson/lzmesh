#include <stdio.h>
#include "lzmesh_enc.c"
int main(void) {
    unsigned u;
    for (u=2;u<=20;u++) printf("w23(%u,10)=%u\n",u,lzmesh_pack1_w23(u,10u));
    printf("w23(256,10)=%u w23(11,5)=%u\n",lzmesh_pack1_w23(256u,10u),lzmesh_pack1_w23(11u,5u));
    return 0;
}
