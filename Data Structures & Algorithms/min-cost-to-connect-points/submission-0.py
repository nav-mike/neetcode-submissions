class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        dist = [float('inf')] * n
        visited = [False] * n
        edges, result, current = 0, 0, 0

        while edges < n - 1:
            next_node = -1
            x1, y1 = points[current]
            visited[current] = True

            for i in range(n):
                if visited[i]:
                    continue
                
                x2, y2 = points[i]
                dist[i] = min(
                    dist[i],
                    abs(x1 - x2) + abs(y1 - y2),
                )
                if next_node == -1 or dist[i] < dist[next_node]:
                    next_node = i
            
            current = next_node
            result += dist[next_node]
            edges += 1

        return result
        