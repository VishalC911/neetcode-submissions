class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

       
        # # Idea for 3 get product of every value before 3 and value after 3 in arr and multiply them
        
        # 1 2 3 4

        # #Prefix mutiply everything before 

        # 1 2 6 24

        # #PostFix multiple everything after 

        # 24 24 12 4 

        # #Output

        # For each value 
        # 1 -> Prefix 1 Postfix 24 -> 24
        # 2 -> Prefix 1 Postfix 12 -> 12
        # 3 -> Prefix 2 Postfix 4 -> 8
        # 4 -> Prefix 6 Postfix 1 -> 6


        res = [1] * (len(nums))

        prefix = 1
        for i in range(len(nums)):
            res[i] = prefix 
            prefix *= nums[i]
        postfix = 1
        for i in range(len(nums) - 1, -1, -1):
            res[i] *= postfix
            postfix *= nums[i]
        return res





        


        
        

        

        