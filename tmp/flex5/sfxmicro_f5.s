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
.subsections_via_symbols
