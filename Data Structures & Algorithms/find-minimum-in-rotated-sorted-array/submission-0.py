class Solution:
    def findMin(self, nums: List[int]) -> int:

        #Output: Min elements

        #Look for pair where it decreases

        #For the case where it rotates 6 times have it be a circle kinda

        #decreasing == towards minimum

        res = nums[0]
        l = 0
        r = len(nums)-1

        while l <= r:
            if nums[l] < nums[r]:
                res = min(res, nums[l])
                break
            m = (l+r)//2
            res = min(res, nums[m])
            if nums[m] >= nums[l]:
                l = m+1
            else:
                r = m-1
        return res

            
            
            
           
            
            
            
        



        






        
        
        