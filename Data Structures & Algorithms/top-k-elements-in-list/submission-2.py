class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = collections.defaultdict(int)
        for num in nums:
            count[num]+=1
        heap = []
        for num in count.keys():
            heapq.heappush(heap, (count[num],num))
            if len(heap)>k:
                heapq.heappop(heap)
        res=[num for freq, num in heap]
        return res
        
        
