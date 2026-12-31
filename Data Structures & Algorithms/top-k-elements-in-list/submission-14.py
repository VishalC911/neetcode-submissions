class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        freq = {}
        for i in range(n):
            if nums[i] in freq: 
                freq[nums[i]] += 1
            else:
                freq[nums[i]] = 1

        mh = []
        for val,fre in freq.items(): 
            heapq.heappush(mh, (fre,val))
            if len(mh) > k:
                heapq.heappop(mh)

        res = []
        for _, v in mh:
            res.append(v)
        return res 
                
            




            
            


        