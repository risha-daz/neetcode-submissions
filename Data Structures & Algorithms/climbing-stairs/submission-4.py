class Solution:
    def climbStairs(self, n: int) -> int:
        # dp = [-1 for _ in range(n)]
        dp_1 = 1
        dp_2 = 2
        res = n
        for i in range(2,n):
            res = dp_1 + dp_2
            dp_2, dp_1 = res, dp_2
        return res