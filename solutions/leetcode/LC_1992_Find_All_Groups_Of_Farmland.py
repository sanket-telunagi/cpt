# Solution for 1992. Find All Groups of Farmland
# Platform: LeetCode
# Date: 2026-12-15
#
class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m, n = len(land), len(land[0])

        res = []

        for r1 in range(m) :
            for c1 in range(n) :
                if land[r1][c1] :
                    x, y = r1, c1
                    while x < m and land[x][c1] :
                        y = c1
                        while y < n and land[x][y] :
                            land[x][y] = 0
                            y += 1
                        x += 1
                    
                    res.append([r1, c1, x-1, y -1])
        return res
