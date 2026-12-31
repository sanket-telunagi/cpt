# Solution for 33. Search in Rotated Sorted Array
# Platform: LeetCode
# Date: 2026-05-22
#


class Solution:
    def search(self, nums: list[int], target: int) -> int:
        for idx, num in enumerate(nums):
            if num == target:
                return idx
        return -1
