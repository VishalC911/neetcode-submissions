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
        #think about desisiton tree 
        #return res 

        if not nums:
            return 0
        if len(nums) == 1:
            return nums[0]

        def hr1(arr):
                n = len(arr)
                dp = [0] * (n)
                
                #base - one house rob it 
                if n <= 0:
                    return 0
                if n == 1:
                    return arr[0]
                
                dp[0] = arr[0]
                dp[1] = max(arr[0], arr[1])

                #for example when we are at dp[2]
                #skip vs rob
                #max between dp[i-1](max at the point before) or if we rob current 
                for i in range(2, n):
                    dp[i] = max(dp[i - 1], arr[i] + dp[i-2]) 

                print(dp)
                return dp[-1] 

        return max(hr1(nums[:-1]), hr1(nums[1:]))
        