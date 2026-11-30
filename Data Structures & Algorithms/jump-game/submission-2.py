class Solution:
    def canJump(self, nums: List[int]) -> bool:

        n = len(nums)
        cache = [None] * n
        
        def greedy(i):
            if i == n-1:
                return True
            if i >= len(nums):
                return False
            if nums[i] == 0:
                return False
            if cache[i] != None:
                return cache[i]
            
            cache[i] = any(greedy(i+amt) for amt in range(1, nums[i]+1))
            return cache[i]
            

        return greedy(0)