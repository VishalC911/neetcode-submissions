class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        #Pattern - DP 

        #template 
        # dp = 
        # dp[0] =

        # for i in range(1,n):
        #     dp[i] = 
        # return dp[-1]


        #Steps 
        #dp array 
        #base cases 
        #think about desisiton tree - choices -1 -5 or -10 coins 
        #return res 

        dp = [float('inf')] * (amount + 1)
        
        dp[0] = 0

        for i in range(1, amount + 1):
            for c in coins:
                if i >= c:
                    #which choice of the coins is the best
                    dp[i] = min(dp[i], dp[i - c] + 1)

        print(dp)
        return dp[amount] if dp[amount] != float('inf') else -1



        