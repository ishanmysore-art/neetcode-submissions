class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        i, j = 0, n-1
        res = 0

        while i < j:
            if heights[i] > heights[j]:
                res = max(res, (j-i)*heights[j])
                j -= 1
            else:
                res = max(res, (j-i)*heights[i])
                i += 1
        
        return res
                