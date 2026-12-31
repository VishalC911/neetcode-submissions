class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        mh = []
        n = len(nums)
        for i in range(n):
            heapq.heappush(mh, nums[i])
            while len(mh) > k:
                heapq.heappop(mh)
        return mh[0]


        
        


        