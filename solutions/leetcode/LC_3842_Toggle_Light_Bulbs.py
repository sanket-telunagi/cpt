# Solution for 3842. Toggle Light Bulbs
# Platform: LeetCode
# Date: 2026-12-26
#

class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        h = set()
        for b in bulbs :
            if b in h : 
                h.remove(b)
            else : 
                h.add(b)
        return list(sorted(h))
