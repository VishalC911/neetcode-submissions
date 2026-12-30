class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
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

        n = len(nums)
        dp = [1] * n 

        #base
        if n == 0: 
            return 0

        dp[0] = 1

        for i in range(1, n):
            for j in range(i):
                if nums[j] < nums[i]:
                    #dp[i] lenght of longest ss that ends at i 
                    dp[i] = max(dp[i], dp[j] + 1)
                    
        print(dp)
        return max(dp)

        