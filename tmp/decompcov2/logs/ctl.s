.arch armv8.8-a+sve+sme+mops+crypto
.text
.globl _t
_t:
    ptrue p0.b
    ld1b {z0.b}, p0/z, [x0]
    add z0.s, p0/m, z0.s, z1.s
    smstart sm
    fmopa za0.s, p0/m, p0/m, z0.s, z1.s
    zero {za}
    cpyfp [x0]!, [x1]!, x2!
    setp [x0]!, x1!, x2
    aese v0.16b, v1.16b
    sha256h q0, q1, v2.4s
    mrs x0, tpidr_el0
    msr tpidr_el0, x0
    pacibsp
    autibsp
    bti c
    brk #1
    dc zva, x0
    dsb sy
    wfi
    tbl v0.8b, {v1.16b}, v2.8b
    ld1 {v0.4s}, [x0]
    bl #0
    blr x0
