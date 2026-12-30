class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        

        product = 1
        product_no_zero = 1
        n = len(nums)
        zero_count = 0

        for num in nums:
            product *= num  
            if num == 0:
                zero_count += 1
                product *= 0  
            else:
                product_no_zero *= num

        print(product)
        print(product_no_zero)

        #Handle the cases: more than one zero, exactly one zero, no zeros.
        res = [0] * n

        #More than one Zero
        if zero_count > 1:
            return res 

        #If One Zero
        for i in range(n):
            #if one zero 
            if nums[i] == 0:
                res[i] = product_no_zero
                break
            #if no zero
            else:
                print(product)
                res[i] = product // nums[i] 
        
        return res 
        
            
        


        


        
        

        

        