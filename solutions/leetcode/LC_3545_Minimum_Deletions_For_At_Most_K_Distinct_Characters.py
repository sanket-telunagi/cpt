# Solution for 3545. Minimum Deletions for At Most K Distinct Characters
# Platform: LeetCode
# Date: 2026-12-22
#
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        mp = {}
        for ch in s:
            mp[ch] = mp.get(ch, 0) + 1
        print(mp)

        if len(mp.keys()) <= k:
            return 0

        mp = sorted(list(mp.values()), reverse=True)
        return len(s) - sum(mp[:k])
