class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        
        cache = {}

        def dp(left):
            if left == 0:
                return 0
            if left in cache:
                return cache[left]
            
            res = float('inf')
            for coin in coins:
                if left - coin >= 0:
                    res = min(res, 1 + dp(left-coin))
            
            cache[left] = res
            return cache[left]

        res = dp(amount)
        return -1 if res == float('inf') else res