class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        res = 0
        intervals.sort()
        prevEnd = intervals[0][1]
        

        #1,2 1,4 2,4
        # [[1, 11], [1, 100], [2, 12], [11, 22]]
        # [[0,2],[1,3],[2,4],[3,5],[4,6]]

        for i in range(1, len(intervals)):

            #OVERLAP
            if prevEnd > intervals[i][0]:
                print(prevEnd)
                res+=1
                prevEnd = min(prevEnd, intervals[i][1])


            #NON OVERLAP -> 1,2 1,4
            else:
                prevEnd = intervals[i][1]


        return res
        







        