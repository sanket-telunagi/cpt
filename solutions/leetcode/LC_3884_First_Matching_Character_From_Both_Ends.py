# Solution for 3884. First Matching Character From Both Ends
# Platform: LeetCode
# Date: 2026-12-04
#
class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        
        n = len(s)
        for i in range(n//2+1) :
            if s[i] == s[n-i-1] :
                return i
        return -1
