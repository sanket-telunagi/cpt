# Solution for 2104. Sum of Subarray Ranges
# Platform: LeetCode
# Date: 2026-12-20
#


class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        res = 0
        for i in range(n):
            mn = 10_00_0000_000
            mx = -mn
            for j in range(i, n):
                mn = min(mn, nums[i], nums[j])
                mx = max(mx, nums[j], nums[i])
                res += mx - mn
        return res
