class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = collections.defaultdict(list)
        visited = set()

        for u, v, t in times:
            adj[u].append((t, v))
        
        heap = [(0, k)]
        time = 0

        while heap:
            w, p = heapq.heappop(heap)
            if p in visited:
                continue
            
            visited.add(p)

            time = w

            for t, v in adj[p]:
                if v in visited:
                    continue
                
                heapq.heappush(heap, (t+w, v))
        
        return time if len(visited) == n else -1
        