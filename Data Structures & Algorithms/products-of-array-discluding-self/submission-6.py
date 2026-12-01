class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        n = len(nums)
        prefix, suffix = [1] * n, [1] * n
        output = []

        for i in range(n-1):
            prefix[i+1] = prefix[i] * nums[i]
            suffix[n-i-2] = suffix[n-i-1] * nums[n-i-1]
        
        for v1, v2 in zip(prefix, suffix):
            output.append(v1*v2)
        
        return output