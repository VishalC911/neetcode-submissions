class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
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

        n = len(s)
        dp = [False] * (n +  1)

        #empty string 
        dp[n] = True

        #d[i] can s[i:] be segmented to dict words
        for i in range(n - 1, -1, -1):
            for w in wordDict: 
                if (i + len(w)) <= n and s[i : i + len(w)] == w:
                    dp[i] = dp[i + len(w)]
                if dp[i]:
                    break 
        return dp[0]
        