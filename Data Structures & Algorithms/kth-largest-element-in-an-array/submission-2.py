class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        maxh = []
        res = []
        n = len(nums)
        for i in range(n):
            heapq.heappush(maxh, nums[i])
            if len(maxh) > k:
                heapq.heappop(maxh)
        return maxh[0]


        
        


        