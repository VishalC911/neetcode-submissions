class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #bf
        #count freq of each number
        #sort the array
        #select top k frequent elements

        #map each number to a number and then just keep incrementing that
        count = {}
        for num in nums:
            count[num] = 1 + count.get(num, 0)

        #now i have like 1:0 2:1 3:2 etc
        #now take this list and sort it acending order
        #add these to a max heap and pop k times


        heap = []
        #for each 1 2 3 etc
        for num in count.keys():
            heapq.heappush(heap, (count[num], num)) #push the value and the num
            #push the freq first becuase this is out sorting criteria 
            #get rid of everything that outisde of the k most occuring
            if len(heap) > k:
                heapq.heappop(heap)
            
        #just append this heap to a list and return
        res = []
        for i in range(k):
            res.append(heapq.heappop(heap)[1])
        return res





        
        
        