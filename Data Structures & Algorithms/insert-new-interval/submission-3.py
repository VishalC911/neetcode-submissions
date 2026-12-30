class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []
        for i in range(len(intervals)): 
            #Cases 

            #Interval Before 
            if intervals[i][0] > newInterval[1]:
                res.append(newInterval)
                return res + intervals[i:]

            #Interval After 
            elif intervals[i][1] < newInterval[0]:
                res.append(intervals[i])

            #Merge
            else:
                newInterval = [min(intervals[i][0], newInterval[0]), max(intervals[i][1], newInterval[1])]
            
        res.append(newInterval)
        return res
        
            

            
        


        

        
