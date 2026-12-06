class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        n = len(grid)
        ds = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        heap = [(grid[0][0], 0, 0)]
        visited = set()

        while heap:
            w, row, col = heapq.heappop(heap)
            if row == col == n-1:
                return w          

            for dr, dc in ds:
                r, c = dr + row, dc + col
                if (r not in range(n) or
                    c not in range(n) or
                    (r, c) in visited):
                    continue
                
                visited.add((r, c))
                heapq.heappush(heap, (max(w, grid[r][c]), r, c))

        return -1
        