# Solution for 2301. Match Substring After Replacement
# Platform: LeetCode
# Date: 2026-12-09
#
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n = len(s)
        m = len(sub)
        mp = defaultdict(set)
        for p in mappings :
            mp[p[0]].add(p[1])
        for i in range(n - m + 1) :
            for j in range(m) :
                if s[i+j] != sub[j] and s[i + j] not in mp[sub[j]] :
                    break 
                if j == m - 1 :
                    return True 
        return False 
