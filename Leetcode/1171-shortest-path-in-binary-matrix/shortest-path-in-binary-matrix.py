from collections import deque
class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
        if not grid or not grid[0] or grid[0][0] == 1: return -1

        n = len(grid)
        directions = [[1, 0], [0, 1], [1, 1], [-1, 0], [0, -1], [1, -1], [-1, 1], [-1, -1]]

        length = 0
        q = deque([(0, 0)])
        grid[0][0] = 1


        while q:
            for _ in range(len(q)):
                r, c = q.popleft()
                if (r, c) == (n - 1, n - 1): return length + 1
                for dr, dc in directions:
                    nr, nc = dr + r, dc + c
                    if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] == 0:
                        grid[nr][nc] = 1
                        q.append((nr, nc))

            length += 1

        return -1
