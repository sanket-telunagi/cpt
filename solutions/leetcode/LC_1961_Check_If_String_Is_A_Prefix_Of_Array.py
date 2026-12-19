# Solution for 1961. Check If String Is a Prefix of Array
# Platform: LeetCode
# Date: 2026-12-19
#

class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        
        res = ""
        for word in words : 
            res += word
            if s == res : 
                return True 
            if len(res) > len(s) :
                return False 
        return False 
