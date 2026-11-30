class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        cache = [[-1] * n for _ in range(m)]

        def dp(i, j):
            if i == m-1 and j == n-1:
                return grid[i][j]
            if i == m or j == n:
                return float('inf')
            if cache[i][j] != -1:
                return cache[i][j]
            
            right = dp(i, j+1)
            down = dp(i+1, j)

            cache[i][j] = grid[i][j] + min(right, down)
            return cache[i][j]
        
        return dp(0, 0)