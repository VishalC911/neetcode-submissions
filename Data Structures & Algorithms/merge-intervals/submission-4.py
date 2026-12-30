class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort() 
        res = [intervals[0]]
        
        #skip first one
       
        for start, end in intervals:
            lastend = res[-1][1]
            #merge
            if start <= lastend:
                res[-1][1] = max(lastend, end)
            #no merge
            else:
                res.append([start, end])
            
        
        return res

            
        

