# Solution for 2256. Minimum Average Difference
# Platform: LeetCode
# Date: 2026-12-08
#

class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        prefixsum = []
        suffixsum = []
        n = len(nums)
        for i, num in enumerate(nums) :
            if prefixsum : 
                prefixsum.append(prefixsum[i - 1] + num)
            else : 
                prefixsum.append(num)
            
            if suffixsum : 
                suffixsum.append(suffixsum[-1] + nums[-(i+1)])
            else : 
                suffixsum.append(nums[-1])
        suffixsum = list(reversed(suffixsum))
        print(suffixsum, prefixsum)
        res = 10_00_00_00_000
        res_idx = 0

        for i, num in enumerate(nums) :
            left_sum = prefixsum[i]
            right_sum = suffixsum[i] - num
            left_avg = left_sum // (i+1)
            right_avg = right_sum // (n - i - 1 if n - i - 1 != 0 else 1)
            diff = abs(left_avg - right_avg)
            print(diff, left_sum, right_sum, left_avg, right_avg, i+1, n-(i+1))
            
            if diff == 0 : 
                return i
            if diff < res : 
                res = diff
                res_idx = i

        return res_idx


class Solution2:
    def minimumAverageDifference(self, nums: list[int]) -> int:

        n = len(nums)
        total_sum = sum(nums)
 
        res = 10_00_00_00_000
        res_idx = 0
        left_sum = 0
        right_sum = 0 
        for i, num in enumerate(nums) :
            left_sum = left_sum + num
            right_sum = total_sum - left_sum
            left_avg = left_sum // (i+1)
            right_avg = right_sum // (n - i - 1 if n - i - 1 != 0 else 1)
            diff = abs(left_avg - right_avg)
            if diff == 0 : 
                return i
            if diff < res : 
                res = diff
                res_idx = i

        return res_idx
