class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        #Pattern - DFS
        #Hint - Connected Comp
        #Time - O(nxm)
        #Space - O(nxm)

        ROW,COL = len(grid), len(grid[0])
        res = 0


        #DFS Function 
        def dfs(r,c):

            #bounds check 
            if(r < 0 or r >= ROW or
               c < 0 or c >= COL
               or grid[r][c] == 0
            ):
                return 0 

            #sink visited
            grid[r][c] = 0

            #explore island -> Count the number of calls here to find length of Island 
            return (
            1
            + dfs(r + 1, c)
            + dfs(r - 1, c)
            + dfs(r, c + 1)
            + dfs(r, c - 1)
            )


        #Go Thru Grid
        for r in range(ROW):
            for c in range(COL):
                if grid[r][c] == 1:
                    res = max(res, dfs(r,c))
        return res


        