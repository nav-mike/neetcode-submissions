class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        adj = collections.defaultdict(list)

        for s, d in sorted(tickets, reverse=True):
            adj[s].append(d)
        
        stack = ['JFK']
        result = []

        while stack:
            current = stack[-1]
            if not adj[current]:
                result.append(stack.pop())
            else:
                stack.append(adj[current].pop())

        return result[::-1]
        