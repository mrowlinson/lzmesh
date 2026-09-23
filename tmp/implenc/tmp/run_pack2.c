/* THROWAWAY pack2 RUN driver: per-oracle fail counts + aggregates.
 * Not committed. Links against tmp/implenc/lzmesh_enc.c unmodified.
 */
#include <stdio.h>

unsigned lzmesh_pack1_mode(unsigned n, unsigned alleq);
unsigned lzmesh_pack1_tokmode(unsigned count);
unsigned lzmesh_pack1_rollback(unsigned bits, unsigned n);
unsigned lzmesh_pack1_pad0(unsigned distc, unsigned lane);
unsigned lzmesh_pack1_btab(unsigned lastL, unsigned k);
unsigned lzmesh_pack1_padhi(unsigned lastL, unsigned k, unsigned l00);
unsigned lzmesh_pack1_padk(unsigned cmod8);
unsigned lzmesh_pack1_final(unsigned data, unsigned m, unsigned p);
unsigned lzmesh_pack1_selftest_s55(void);
unsigned lzmesh_pack1_selftest_s56(void);
unsigned lzmesh_pack1_selftest_pack1(void);

#define CK(c) do { if (!(c)) f++; } while (0)

static unsigned t_mode(void)
{
    unsigned f = 0, i;
    CK(lzmesh_pack1_mode(0u, 0u) == 0u);
    CK(lzmesh_pack1_mode(0u, 1u) == 0u);
    CK(lzmesh_pack1_mode(51u, 1u) == 1u);
    CK(lzmesh_pack1_mode(1000u, 1u) == 1u);
    for (i = 1u; i <= 10u; i++)
        CK(lzmesh_pack1_mode(i, 0u) == 0u);
    CK(lzmesh_pack1_mode(11u, 0u) == 2u);
    CK(lzmesh_pack1_mode(51u, 0u) == 2u);
    for (i = 0u; i <= 12u; i++)
        CK(((8u * i <= i + 73u) ? 1u : 0u) == ((i <= 10u) ? 1u : 0u));
    return f;
}

static unsigned t_tokmode(void)
{
    unsigned f = 0, i;
    for (i = 0u; i <= 13u; i++)
        CK(lzmesh_pack1_tokmode(i) == 0u);
    for (i = 14u; i <= 20u; i++)
        CK(lzmesh_pack1_tokmode(i) == 2u);
    return f;
}

static unsigned t_rollback(void)
{
    unsigned f = 0;
    CK(lzmesh_pack1_rollback(7u, 1u) == 0u);
    CK(lzmesh_pack1_rollback(8u, 1u) == 1u);
    CK(lzmesh_pack1_rollback(9u, 1u) == 1u);
    CK(lzmesh_pack1_rollback(79u, 10u) == 0u);
    CK(lzmesh_pack1_rollback(80u, 10u) == 1u);
    CK(lzmesh_pack1_rollback(407u, 51u) == 0u);
    CK(lzmesh_pack1_rollback(408u, 51u) == 1u);
    CK(lzmesh_pack1_rollback(409u, 51u) == 1u);
    return f;
}

static unsigned t_pad0(void)
{
    unsigned f = 0;
    CK(lzmesh_pack1_pad0(0u, 0u) == 0u);
    CK(lzmesh_pack1_pad0(0u, 7u) == 0u);
    CK(lzmesh_pack1_pad0(5u, 0u) == 1u);
    CK(lzmesh_pack1_pad0(5u, 4u) == 1u);
    CK(lzmesh_pack1_pad0(5u, 5u) == 0u);
    CK(lzmesh_pack1_pad0(5u, 7u) == 0u);
    CK(lzmesh_pack1_pad0(7u, 6u) == 1u);
    CK(lzmesh_pack1_pad0(7u, 7u) == 0u);
    CK(lzmesh_pack1_pad0(8u, 0u) == 1u);
    CK(lzmesh_pack1_pad0(8u, 7u) == 1u);
    CK(lzmesh_pack1_pad0(200u, 7u) == 1u);
    return f;
}

static unsigned t_btab(void)
{
    unsigned f = 0;
    CK(lzmesh_pack1_btab(7u, 6u) == 32u);
    CK(lzmesh_pack1_btab(7u, 7u) == 96u);
    CK(lzmesh_pack1_btab(7u, 5u) == 0u);
    CK(lzmesh_pack1_btab(9u, 4u) == 8u);
    CK(lzmesh_pack1_btab(9u, 5u) == 8u);
    CK(lzmesh_pack1_btab(9u, 6u) == 8u);
    CK(lzmesh_pack1_btab(9u, 7u) == 72u);
    CK(lzmesh_pack1_btab(9u, 3u) == 0u);
    CK(lzmesh_pack1_btab(10u, 4u) == 8u);
    CK(lzmesh_pack1_btab(10u, 5u) == 8u);
    CK(lzmesh_pack1_btab(10u, 6u) == 40u);
    CK(lzmesh_pack1_btab(10u, 7u) == 40u);
    CK(lzmesh_pack1_btab(10u, 3u) == 0u);
    CK(lzmesh_pack1_btab(8u, 6u) == 0u);
    return f;
}

static unsigned t_padhi(void)
{
    unsigned f = 0;
    CK(lzmesh_pack1_padhi(7u, 6u, 0u) == 0u);
    CK(lzmesh_pack1_padhi(7u, 6u, 1u) == 32u);
    CK(lzmesh_pack1_padhi(9u, 7u, 1u) == 72u);
    return f;
}

static unsigned t_padk(void)
{
    unsigned f = 0, m;
    CK(lzmesh_pack1_padk(0u) == 0u);
    CK(lzmesh_pack1_padk(1u) == 7u);
    CK(lzmesh_pack1_padk(3u) == 5u);
    CK(lzmesh_pack1_padk(7u) == 1u);
    for (m = 0u; m < 8u; m++)
        CK(lzmesh_pack1_padk(m) <= 7u);
    return f;
}

static unsigned t_final(void)
{
    unsigned f = 0;
    CK(lzmesh_pack1_final(0x05u, 3u, 1u) == 0x0Du);
    CK(lzmesh_pack1_final(0x00u, 0u, 1u) == 0x01u);
    CK(lzmesh_pack1_final(0xFFu, 7u, 1u) == 0xFFu);
    CK(lzmesh_pack1_final(0x05u, 8u, 1u) == 0x05u);
    return f;
}

int main(void)
{
    unsigned a, b, c;
    printf("mode=%u tokmode=%u rollback=%u pad0=%u btab=%u padhi=%u padk=%u final=%u\n",
        t_mode(), t_tokmode(), t_rollback(), t_pad0(),
        t_btab(), t_padhi(), t_padk(), t_final());
    a = lzmesh_pack1_selftest_s55();
    b = lzmesh_pack1_selftest_s56();
    c = lzmesh_pack1_selftest_pack1();
    printf("selftest_s55=%u selftest_s56=%u selftest_pack1=%u\n", a, b, c);
    return (a | b | c) ? 1 : 0;
}
