class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        # at each scenario, we can:
            # 1. if the first characters are equal, consider that
            # 2. otherwise advance in text1
            # 3. or advance in text2
        
        m, n = len(text1), len(text2)
        cache = [[-1] * n for _ in range(m)]
        
        def dp(i, j):
            if i >= m or j >= n:
                return 0
            if cache[i][j] != -1:
                return cache[i][j]
            if text1[i] == text2[j]:
                cache[i][j] = 1 + dp(i+1, j+1)
                return cache[i][j]
            
            skip1 = dp(i+1, j)
            skip2 = dp(i, j+1)
            cache[i][j] = max(skip1, skip2)
            return cache[i][j]
        
        return dp(0, 0)