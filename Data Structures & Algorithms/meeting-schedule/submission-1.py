"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
         #Template - big idea 
        #sort by start 
        #for each interval: 
        #   if no overlap:
        #       do something 
        #   if overlap
        #       do something else
        #   return res

        intervals.sort(key=lambda x: x.start)
        for i in range(1, len(intervals)):

            #OVERLAP
            if intervals[i-1].end > intervals[i].start:
                return False
            
            #NO OVERLAP 

        return True

            

            





