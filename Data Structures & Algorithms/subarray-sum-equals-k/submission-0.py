class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        res = 0
        curSum = 0
        prefixSum = {0 : 1}

        for n in nums:  
            curSum += n
            dif = curSum - k

            #inc res when dif is there 
            if dif in prefixSum: 
                res += prefixSum[dif]

            #update map
            if curSum in prefixSum: 
                prefixSum[curSum] += 1
            else:
                prefixSum[curSum] = 1
        

        return res
        