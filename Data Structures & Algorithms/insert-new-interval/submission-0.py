class Solution:
    def insert(self, alli: List[List[int]], ni: List[int]) -> List[List[int]]:
        #Interval Notes: 
        #sorting is good for interval problems

        #Template - big idea 
        #sort by start 
        #for each interval: 
        #   if no overlap:
        #       do something 
        #   if overlap
        #       do something else
        #   return res

        res = []
        for i in range(len(alli)):
            
            #NON OVERLAPPING

            #if new intervals end is more than 1st intervals start then just add to start
            if ni[1] < alli[i][0]:
                res.append(ni)
                return res + alli[i:]

            #if new intervals end is more than 1st intervals end then 
            elif ni[0] > alli[i][1]:
                res.append(alli[i])


            #OVERLAPPING 
            
            else:
                #If overlapping
                #take minimum of new interval and current interval start 
                #Max of new interval and current interval end 
                ni = [min(ni[0], alli[i][0]), max(ni[1], alli[i][1])]

        res.append(ni)
        return res

        
