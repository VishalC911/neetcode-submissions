"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
         #Template - big idea 
        #sort by start 
        #for each interval: 
        #   if no overlap:
        #       do something 
        #   if overlap
        #       do something else
        #   return res

        start = sorted([i.start for i in intervals])
        end = sorted([i.end for i in intervals])
        
        for interval in intervals:
            print(interval.start, interval.end)
        
        end_i = 0
        rooms = 0
        max_rooms = 0 

        for start_i in range(len(start)):
            if start[start_i] < end[end_i]:
                rooms+=1
            else:
                rooms-=1
                end_i += 1
                rooms+=1
            max_rooms = max(max_rooms, rooms)
        
        return max_rooms