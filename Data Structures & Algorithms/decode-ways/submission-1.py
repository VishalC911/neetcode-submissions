class Solution:
    def numDecodings(self, s: str) -> int:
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
        
        #dp array
        n = len(s)
        dp = [0] * (n+1)

        #base 
        dp[0] = 1
        dp[1] = 0 if s[0] == '0' else 1
        
        #dp[i] = number of ways to decode s[:i]
        for i in range(2, n+1):
            #one digit 
            if s[i - 1] != '0': 
                dp[i] += dp[i-1]
            
            td = int(s[i-2:i])
            #if double digit 
            if 10 <= td <= 26:
                dp[i] += dp[i - 2]
        print(dp)
        return dp[n]


        