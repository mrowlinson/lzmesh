import struct, collections, sys
SD = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/simdyn"
pre = open(SD + "/scratch-pre-r16.bin", "rb").read()
post = open(SD + "/scratch-post-r16.bin", "rb").read()
assert len(pre) == 65536 and len(post) == 65536, (len(pre), len(post))
print(f"pre_len={len(pre)} post_len={len(post)}")
print(f"pre_all_A5={all(b == 0xA5 for b in pre)} pre_first16={pre[:16].hex(' ')}")
diff = [i for i in range(65536) if pre[i] != post[i]]
print(f"changed_count={len(diff)}")
if diff:
    print(f"changed_first={diff[0]} changed_last={diff[-1]} changed_extent={diff[-1] - diff[0] + 1}")
    # changed ranges (gaps > 64 split)
    ranges = []
    s = p = diff[0]
    for i in diff[1:]:
        if i - p > 64:
            ranges.append((s, p))
            s = i
        p = i
    ranges.append((s, p))
    print(f"changed_ranges={len(ranges)}")
    for s, e in ranges[:20]:
        print(f"  range {s}-{e} len={e - s + 1}")
    # histogram of post changed bytes
    h = collections.Counter(post[i] for i in diff)
    print(f"post_changed_byte_hist_top10={h.most_common(10)}")
    # check post unchanged regions still A5?
    unch = [i for i in range(65536) if pre[i] == post[i]]
    print(f"unchanged_count={len(unch)} unch_all_A5={all(post[i] == 0xA5 for i in unch)}")
