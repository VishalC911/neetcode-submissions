class Solution:
    def rob(self, nums: List[int]) -> int:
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
        
        n = len(nums)
        dp = [0] * (n)
        
        #base - one house rob it 
        if n <= 0:
            return 0
        if n == 1:
            return nums[0]
        
        dp[0] = nums[0]
        dp[1] = max(nums[0], nums[1])

        #for example when we are at dp[2]
        #skip vs rob
        #max between dp[i-1](max at the point before) or if we rob current 
        for i in range(2, n):
            dp[i] = max(dp[i - 1], nums[i] + dp[i-2]) 

     
        print(dp)
        return dp[n - 1] 


        