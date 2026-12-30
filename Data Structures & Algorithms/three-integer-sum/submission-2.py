class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # nums = [-4,-1,-1,0,1,2]
        #          c  l        r
        nums = sorted(nums)
        res = []
        for i,c in enumerate(nums): 
            #dups
            if i>0 and c==nums[i-1]: 
                continue
            l,r = i+1,len(nums)-1
            while l<r: 
                tot = c + nums[l] + nums[r]
                if tot > 0:
                    r-=1
                elif tot < 0:
                    l+=1
                else: 
                    res.append([c, nums[l], nums[r]])
                    l+=1
                    #dups
                    while nums[l] == nums[l-1] and l<r:
                        l+=1
        return res

        


        


            


        

             

        

        


        