# Solution for 2053. Kth Distinct String in an Array
# Platform: LeetCode
# Date: 2026-12-30
#


class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        res = []
        h = {}
        for ch in arr:
            if ch not in res:
                res.append(ch)
            h[ch] = h.get(ch, 0) + 1
        # print(res, h)
        res_ = []
        for ch in res:
            if h[ch] > 1:
                continue
            res_.append(ch)
        # print(res, res_)
        if k > len(res_) or not arr:
            return ""
        return res_[k - 1]
