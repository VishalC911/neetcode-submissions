class Solution:
    def eraseOverlapIntervals(self, ints: List[List[int]]) -> int:
         #Template - big idea 
        #sort by start 
        #for each interval: 
        #   if no overlap:
        #       do something 
        #   if overlap
        #       do something else
        #   return res

        removals = 0
        ints.sort()
        print(ints)

        prev_end = ints[0][1]
        
        for i in range(1, len(ints)):
            
            #IF NO OVERLAP

            if prev_end <= ints[i][0]:
                prev_end = ints[i][1]

            #IF OVERLAP 
            else:
                removals += 1
                prev_end = min(prev_end, ints[i][1])
                
                
        return removals 







        