class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        res = 0
        numset = set(nums)
        for n in numset:
            if(n-1) not in numset:
                length = 1
                while(n+length) in numset:
                    length+=1
                res = max(res, length)
        return res 





        
        