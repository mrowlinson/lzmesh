#!/usr/bin/env python3
"""sw2_craft.py — hand-crafted new-dist blocks. sb31 REJECT probe + sb0 ACCEPT control."""
import sys

def block(dsym, suffix_payload4=(0, 0, 0, 0)):
    hdr = bytes([0x01]) + (100).to_bytes(4, 'little') + (13).to_bytes(2, 'little') + (21).to_bytes(2, 'little')
    bytereg = bytes([0x41, 0x3F, 0x42, dsym])  # lit 'A', tok new+escape, len extra 66, dsym
    bitstream = bytes(suffix_payload4) + bytes([0x04, 0x00, 0x00, 0x18])  # lane0 4B + index ib3
    footer = (0).to_bytes(2, 'little') + (1).to_bytes(2, 'little') + (1).to_bytes(2, 'little') \
        + (1).to_bytes(2, 'little') + (1).to_bytes(2, 'little')
    return hdr + bytereg + bitstream + footer + bytes([0xFF])

# control: d=1 → v=8, sb=0, low3=0 → dsym 0x00, no suffix bits
open('craft_ctrl_d1.bin', 'wb').write(block(0x00))
print('ctrl', block(0x00).hex())
# probe: sb31 low0 suf0 → dist 17179869177
open('craft_sb31.bin', 'wb').write(block(0xF8))
print('sb31', block(0xF8).hex())
