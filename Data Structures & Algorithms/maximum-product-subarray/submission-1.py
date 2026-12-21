class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        result, max_n, min_n = max(nums), 1, 1

        for n in nums:
            if n == 0:
                max_n, min_n = 1, 1
            
            tmp = max_n * n
            max_n = max(tmp, min_n * n, n)
            min_n = min(tmp, min_n * n, n)
            result = max(result, max_n)

        return result
        