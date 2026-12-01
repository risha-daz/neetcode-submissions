class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        #recursive+memo
        mem = {}
        mem[0] = 0

        def helper(amount):

            if amount in mem: return mem[amount]

            res = 1e9

            for i in range(len(coins)):
                new_amount = amount - coins[i]
                
                if new_amount >= 0: 
                    amt = helper(amount - coins[i]) + 1
                    res = min(res, amt)
            mem[amount] = res 
            return mem[amount]

        res = helper(amount)
        return -1 if res == 1e9 else res
            

