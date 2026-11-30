class Solution:
    def rob(self, nums: List[int]) -> int:
        
        cache = [-1] * len(nums)

        def dp(i):
            # at each i, either rob this house and proceed with two after, or skip this house entirely
            if i >= len(nums):
                return 0
            if cache[i] != -1:
                return cache[i]

            rob = nums[i] + dp(i+2)
            skip = dp(i+1)
            
            cache[i] = max(rob, skip)
            return cache[i]
        
        return dp(0)