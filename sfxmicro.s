	.build_version macos, 27, 0	sdk_version 27, 0
	.section	__TEXT,__text,regular,pure_instructions
	.globl	_sfx_base                       ; -- Begin function sfx_base
	.p2align	2
_sfx_base:                              ; @sfx_base
	.cfi_startproc
; %bb.0:
                                        ; kill: def $w1 killed $w1 def $x1
	lsr	x8, x0, x1
	mov	w9, #-1                         ; =0xffffffff
	lsl	w9, w9, w2
	bic	w8, w8, w9
	mov	w9, #8                          ; =0x8
	lsl	w9, w9, w2
	bfxil	w9, w3, #0, #3
	add	w8, w9, w8, lsl #3
	sub	w0, w8, #7
	ret
	.cfi_endproc
                                        ; -- End function
	.globl	_sfx_f1                         ; -- Begin function sfx_f1
	.p2align	2
_sfx_f1:                                ; @sfx_f1
	.cfi_startproc
; %bb.0:
                                        ; kill: def $w1 killed $w1 def $x1
	mov	w8, #8                          ; =0x8
	lsl	w8, w8, w2
	lsr	x9, x0, x1
	sub	w10, w8, #8
	and	w9, w10, w9, lsl #3
	bfxil	w8, w3, #0, #3
	add	w8, w8, w9
	sub	w0, w8, #7
	ret
	.cfi_endproc
                                        ; -- End function
	.globl	_sfx_f2                         ; -- Begin function sfx_f2
	.p2align	2
_sfx_f2:                                ; @sfx_f2
	.cfi_startproc
; %bb.0:
                                        ; kill: def $w1 killed $w1 def $x1
	lsr	x8, x0, x1
	neg	w9, w2
	mov	w10, #-1                        ; =0xffffffff
	lsr	w9, w10, w9
	and	w8, w9, w8
	mov	w9, #8                          ; =0x8
	lsl	w9, w9, w2
	bfxil	w9, w3, #0, #3
	add	w8, w9, w8, lsl #3
	sub	w0, w8, #7
	ret
	.cfi_endproc
                                        ; -- End function
	.globl	_main                           ; -- Begin function main
	.p2align	2
_main:                                  ; @main
	.cfi_startproc
; %bb.0:
	sub	sp, sp, #96
	stp	x24, x23, [sp, #32]             ; 16-byte Folded Spill
	stp	x22, x21, [sp, #48]             ; 16-byte Folded Spill
	stp	x20, x19, [sp, #64]             ; 16-byte Folded Spill
	stp	x29, x30, [sp, #80]             ; 16-byte Folded Spill
	add	x29, sp, #80
	.cfi_def_cfa w29, 16
	.cfi_offset w30, -8
	.cfi_offset w29, -16
	.cfi_offset w19, -24
	.cfi_offset w20, -32
	.cfi_offset w21, -40
	.cfi_offset w22, -48
	.cfi_offset w23, -56
	.cfi_offset w24, -64
	mov	w24, #0                         ; =0x0
	mov	w23, #0                         ; =0x0
	mov	w19, #1                         ; =0x1
	mov	x20, #12816                     ; =0x3210
	movk	x20, #30292, lsl #16
	movk	x20, #47768, lsl #32
	movk	x20, #65244, lsl #48
LBB3_1:                                 ; =>This Loop Header: Depth=1
                                        ;     Child Loop BB3_2 Depth 2
	mov	w21, #0                         ; =0x0
LBB3_2:                                 ;   Parent Loop BB3_1 Depth=1
                                        ; =>  This Inner Loop Header: Depth=2
	mov	x0, x20
	mov	x1, x21
	mov	x2, x19
	mov	w3, #5                          ; =0x5
	bl	_sfx_base
	mov	x22, x0
	mov	x0, x20
	mov	x1, x21
	mov	x2, x19
	mov	w3, #5                          ; =0x5
	bl	_sfx_f1
	cmp	w0, w22
	cinc	w23, w23, ne
	mov	x0, x20
	mov	x1, x21
	mov	x2, x19
	mov	w3, #5                          ; =0x5
	bl	_sfx_f2
	cmp	w0, w22
	cinc	w24, w24, ne
	add	w21, w21, #1
	cmp	w21, #8
	b.ne	LBB3_2
; %bb.3:                                ;   in Loop: Header=BB3_1 Depth=1
	add	w19, w19, #1
	cmp	w19, #32
	b.ne	LBB3_1
; %bb.4:
	stp	x23, x24, [sp, #8]
	mov	w8, #248                        ; =0xf8
	str	x8, [sp]
Lloh0:
	adrp	x0, l_.str@PAGE
Lloh1:
	add	x0, x0, l_.str@PAGEOFF
	bl	_printf
	mov	w0, #0                          ; =0x0
	ldp	x29, x30, [sp, #80]             ; 16-byte Folded Reload
	ldp	x20, x19, [sp, #64]             ; 16-byte Folded Reload
	ldp	x22, x21, [sp, #48]             ; 16-byte Folded Reload
	ldp	x24, x23, [sp, #32]             ; 16-byte Folded Reload
	add	sp, sp, #96
	ret
	.loh AdrpAdd	Lloh0, Lloh1
	.cfi_endproc
                                        ; -- End function
	.section	__TEXT,__cstring,cstring_literals
l_.str:                                 ; @.str
	.asciz	"n=%u f1_mismatch=%u f2_mismatch=%u\n"

.subsections_via_symbols
