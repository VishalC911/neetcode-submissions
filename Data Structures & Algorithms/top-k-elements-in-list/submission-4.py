class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = Counter(nums)
        heap = []
        for num, freq in counter.items():
            if len(heap) < k:
                #a min heap so smallest things on top
                heapq.heappush(heap, (freq, num ))
            else:
               heapq.heappush(heap, (freq, num))
               heapq.heappop(heap)
        return [t[1] for t in heap]

        
        
        
        
        
        #bf
        #go thru the array and have a hashmap where for each new value it adds to hashmap and increments the count

        #1 -> 2
        #2 -> 3
        #3 -> 4

        #then turn into list and sort
        #then return last 2

        # occurences = Counter(nums)
        # items = list(occurences.items())
        # items = sorted(items, key=lambda x: x[1])
        # result = []
        # last_k = items[-k:]
        # for i in last_k:
        #     result.append(i[1])
        # return result


        

        
        
