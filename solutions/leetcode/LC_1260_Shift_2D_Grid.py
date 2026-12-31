# Solution for 1260 Shift 2D grid
# Platform: LeetCode
# Date: 2026-07-20
#


class Solution:
    def shiftGrid(self, grid: list[list[int]], k: int) -> list[list[int]]:
        flat = []
        for nums in grid:
            for num in nums:
                flat.append(num)

        m = len(grid)
        n = len(grid[0])

        for i in range(k):
            first = flat.pop()
            flat.insert(0, first)

        start = 0
        res = []

        for i in range(m):
            res.append(flat[start : start + n])
            start += n

        return res
