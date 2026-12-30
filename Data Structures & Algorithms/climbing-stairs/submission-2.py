class Solution:
    def climbStairs(self, n: int) -> int:
        #Pattern - DP 

        #template 
        # dp = 
        # dp[0] =

        # for i in range(1,n):
        #     dp[i] = 
        # return dp[-1]



        # 3 -> 1 1 1 - 1 2 - 2 1


        #Recursive Solution -> 
        # 3 steps -> n(2) + n(1)

        #dp -> recursive problem -> dp cut extra work 



    #     n(4)

    #    n(3)    n(2).  -> move 1 step or 2 step 
         
    #  n(2) n(1). n1. n0 

    #  n1 n0


     #Use dp to cut extra cup -> save previous values anduse them in future 


        dp = [0] * (n + 1)

        #base case
        if n <= 0: 
            return 1
        if n == 1:
            return 1

        dp[0], dp[1] = 1,1 

        #Filling dp solution array 
        # 3 steps ->. 0,1,2,3
        # 2 base 0,1 2,3  -> 2,4.  2,3 
        for i in range(2, n + 1):
            # how to find ith step -> n(n-1) + n(n-2)
            dp[i] = dp[i - 1] + dp[i - 2]
            print(dp)

        return dp[-1]

     





        