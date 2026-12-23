class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2:
            return False
        
        target = sum(nums) // 2
        dp = set([0])

        for n in nums:
            tmp = set()
            for t in dp:
                if n + t == target:
                    return True
                tmp.add(n+t)
                tmp.add(t)
            dp = tmp
        
        return False
        