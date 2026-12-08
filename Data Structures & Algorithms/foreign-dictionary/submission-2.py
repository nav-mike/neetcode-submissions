class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adj = { c: set() for w in words for c in w }
        result = []

        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i+1]
            min_length = min(len(w1), len(w2))
            if len(w1) > len(w2) and w1[:min_length] == w2[:min_length]:
                return ""
            
            for j in range(min_length):
                if w1[j] != w2[j]:
                    adj[w1[j]].add(w2[j])
                    break
            
            visited = {}

            def dfs(c):
                if c in visited:
                    return visited[c]

                visited[c] = True

                for ch in adj[c]:
                    if dfs(ch):
                        return True

                visited[c] = False
                result.append(c)

                return False
        
        for c in adj:
            if dfs(c):
                return ""

        return "".join(result[::-1])