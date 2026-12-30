class Solution:
    def rob(self, nums: List[int]) -> int:
        #Pattern - DP 

        #template 
        # dp = 
        # dp[0] =

        # for i in range(1,n):
        #     dp[i] = 
        # return dp[-1]

        n = len(nums)
        dp = [0] * n

        #base case 
        if n == 1:
            return nums[0]

        dp[0] = nums[0]
        dp[1] = max(nums[0], nums[1])
        
        for i in range(2, n):
            #dp[i] = max profit at that house 
            #dp[2] = dp[i] + dp[i-2]
            #skip this house, rob this house 
            dp[i] = max(dp[i - 1], nums[i] + dp[i - 2]) 

        print(dp)
        return dp[n - 1]

        #Recursive Problem -> Max Problem 
        # Skip or Rob -> 










       


        