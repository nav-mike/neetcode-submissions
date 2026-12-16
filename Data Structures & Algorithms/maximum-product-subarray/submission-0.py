class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        prev = 1
        result = float('-inf')

        for n in nums:
            tmp = prev * n
            if tmp > result: result = tmp
            prev = tmp
        
        return result
        