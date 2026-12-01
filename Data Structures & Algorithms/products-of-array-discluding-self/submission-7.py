class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        n = len(nums)
        output = [1] * n
        preprod, suffprod = 1, 1

        for i in range(n):
            output[i] *= preprod
            output[n-i-1] *= suffprod
            preprod *= nums[i]
            suffprod *= nums[n-i-1]
        
        return output