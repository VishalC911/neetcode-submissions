class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        maxh = []
        res = []
        n = len(nums)
        for i in range(n):
            heapq.heappush(maxh, -nums[i])
        for i in range(k):
            res.append(heapq.heappop(maxh))
        
        return res[k - 1] * -1

        
        


        