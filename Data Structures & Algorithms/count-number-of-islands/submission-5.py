class Solution:

    def numIslands(self, grid: List[List[str]]) -> int:
        ROW,COL = len(grid), len(grid[0])
        res = 0

        #DFS Func 
        def dfs(r, c):
            #range check, if water 
            if(r < 0 or r >= ROW or
               c < 0 or c >= COL
               or grid[r][c] == '0'
            ):
                return

            #sink visited
            grid[r][c] = '0'

            #explore island
            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)
           
        #Search the Board
        for r in range(ROW):
            for c in range(COL):
                #if land then search
                if grid[r][c] == '1':
                    res+=1
                    dfs(r,c)
                else:
                    continue

        #Return Res
        return res

