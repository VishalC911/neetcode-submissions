class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        res = []
        nums.sort()
        for c in range(n - 2):
            
            if c > 0 and nums[c] == nums[c - 1]:
                continue
            # early stop: smallest possible sum > 0
            if nums[c] > 0:
                break
            
            l,r = c + 1, n - 1
            
            while l < r:
                s = nums[c] + nums[l] + nums[r]
                if s < 0:
                    l+=1
                elif s > 0:
                    r-=1
                else:
                    res.append([nums[c], nums[l], nums[r]])
                    l+=1
                    r-=1
                    while l < r and nums[l] == nums[l - 1]:
                        l+=1
                    while l < r and nums[r] == nums[r + 1]:
                        r-=1


        return res