class Solution:
    def merge(self, ints: List[List[int]]) -> List[List[int]]:
        #Template - big idea 
        #sort by start 
        #for each interval: 
        #   if no overlap:
        #       do something 
        #   if overlap
        #       do something else
        #   return res

        ints.sort()
        res = [ints[0]]
        
        #skip first one
        for i in range(1, len(ints)): 
            
            #NO OVERLAP
            
            #if previous intervals last elemtn is less than current intervals 1st element
            if res[-1][1] < ints[i][0]:
                res.append(ints[i])
            
            #OVERLAP
            
            #if previous intervals end is greater than or equal to start of current interval 
            if res[-1][1] >= ints[i][0]:
                #Merge Intervals - set the minimum of 1st of both and max of second of both and thats new interval
                res[-1][1] = max(res[-1][1], ints[i][1])


        return res
        

