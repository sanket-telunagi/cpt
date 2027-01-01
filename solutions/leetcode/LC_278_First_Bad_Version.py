# Solution for 278. First Bad Version
# Platform: LeetCode
# Date: 2027-01-01
#

# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:


class Solution:
    def firstBadVersion(self, n: int) -> int:
        # BruteForce
        # for i in range(1,n) :
        #     if isBadVersion(i) :
        #         return i
        # return n

        low = 1
        high = n
        while low < high:
            mid = (high + low) // 2
            if isBadVersion(mid):
                high = mid
            else:
                low = mid + 1
        return low
