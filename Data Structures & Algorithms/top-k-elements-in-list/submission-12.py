class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        freq = {}
        for i in range(n):
            if nums[i] in freq: 
                freq[nums[i]] += 1
            else:
                freq[nums[i]] = 1

        maxh = []
        for val,fre in freq.items(): 
            heapq.heappush(maxh, (fre,val))
            if len(maxh) > k:
                heapq.heappop(maxh)

        res = []
        for i in range(k): 
            res.append(heapq.heappop(maxh)[1])
        
        return res 
                
            




            
            


        