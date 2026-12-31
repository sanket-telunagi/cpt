# Solution for 1791. Find Center of Star Graph
# Platform: LeetCode
# Date: 2026-12-31
#


class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        e1, e2 = edges[0], edges[1]

        return e1[0] if e1[0] in e2 else e1[1]


class Solution2:
    def findCenter(self, edges: list[list[int]]) -> int:
        h = {}
        for u, v in edges:
            h[u] = h.get(u, 0) + 1
            h[v] = h.get(v, 0) + 1
        # print(h)
        for k, v in h.items():
            if v == len(edges):
                return k
        return -1
