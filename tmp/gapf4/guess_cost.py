#!/usr/bin/env python3
"""guess_cost.py — own scratch predictor, port-guess cost rules. Compares take/skip vs Apple per cell."""
import math

def sb(d):
    return (d + 7).bit_length() - 1 - 3

def bitlen(d):
    return d.bit_length()

def pred_H0(len_cur, len_next, sb_cur, sb_next):
    return (4 * (len_next - len_cur)) > ((sb_next - sb_cur) + 4)

def pred_H1(len_cur, len_next, sb_cur, sb_next, thresh=5, P=8):
    if len_next <= thresh:
        return (4 * (len_next - len_cur)) > ((sb_next - sb_cur) + 4 + P)
    return pred_H0(len_cur, len_next, sb_cur, sb_next)

def pred_H3(len_cur, len_next, sb_cur, sb_next):
    return (4 * (len_next - len_cur)) >= ((sb_next - sb_cur) + 4)

def pred_H4(len_cur, len_next, d_cur, d_next):
    return (4 * (len_next - len_cur)) > ((bitlen(d_next) - bitlen(d_cur)) + 4)

def pred_H5(len_cur, len_next, sb_cur, sb_next):
    return (4 * (len_next - len_cur)) > ((sb_next - sb_cur) + 5)

def pred_H6(len_cur, len_next, sb_cur, sb_next):
    return (3 * (len_next - len_cur)) > ((sb_next - sb_cur) + 4)

def pred_H7(len_cur, len_next, sb_cur, sb_next):
    return (5 * (len_next - len_cur)) > ((sb_next - sb_cur) + 4)

def predict_all(len_cur, len_next, d_cur, d_next):
    sbc, sbn = sb(d_cur), sb(d_next)
    return {
        "H0": pred_H0(len_cur, len_next, sbc, sbn),
        "H1_t5": pred_H1(len_cur, len_next, sbc, sbn, 5, 8),
        "H1b_t6": pred_H1(len_cur, len_next, sbc, sbn, 6, 8),
        "H3_ge": pred_H3(len_cur, len_next, sbc, sbn),
        "H4_bitlen": pred_H4(len_cur, len_next, d_cur, d_next),
        "H5_p5": pred_H5(len_cur, len_next, sbc, sbn),
        "H6_3x": pred_H6(len_cur, len_next, sbc, sbn),
        "H7_5x": pred_H7(len_cur, len_next, sbc, sbn),
    }

if __name__ == "__main__":
    # smoke: A03 D13 Dlen5 => H0 SKIP True
    print(predict_all(7, 12, 200, 1048576))
    # B02: cur7@1M next5@10 => H0 SKIP True, H1 STAY False
    print(predict_all(7, 5, 1048576, 10))
