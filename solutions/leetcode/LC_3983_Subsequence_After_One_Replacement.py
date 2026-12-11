# Solution for 3983. Subsequence After One Replacement
# Platform: LeetCode
# Date: 2026-12-11
#

class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)
        if n > len(t) :
            return False 
        
        a = b = 0
        for ch in t : 
            b = max(a + 1, b+1 if b < n and ch == s[b] else b)
            if a < n and ch == s[a] :
                a += 1
        return b >= n
