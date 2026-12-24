class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        prev_row = [0] * n

        for r in range(m-1, -1, -1):
            current_row = [0] * n
            current_row[-1] = 1

            for c in range(n-2, -1, -1):
                current_row[c] = current_row[c+1] + prev_row[c]

            prev_row = current_row

        return prev_row[0]
        