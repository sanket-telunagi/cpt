# Solution for 3738. Longest Non-Decreasing Subarray After Replacing at Most One Element
# Platform: LeetCode
# Date: 2026-12-16
#


class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        ans, left = 1, 0
        l = 0
        while l < n:
            r = l
            while r + 1 < n and nums[r] <= nums[r + 1]:
                r += 1
            ln = r - l + 1
            ans = max(ans, min(n, ln + 1))
            if l > 0 and (
                left == 1
                or ln == 1
                or nums[l - 2] <= nums[l]
                or nums[l - 1] <= nums[l + 1]
            ):
                ans = max(ans, left + ln)
            left = ln
            l = r + 1
        return ans
