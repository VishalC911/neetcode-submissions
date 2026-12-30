class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        q = deque()
        fresh = 0 
        res = 0
        ROW,COL = len(grid), len(grid[0])
        visit = set()

        #1. We need a fresh counter 
        for r in range(ROW):
            for c in range(COL):
                if grid[r][c] == 2:
                    q.append((r,c))
                if grid[r][c] == 1:
                    fresh += 1
        print(fresh)
        print(q)


        #2. We need to do bfs from the 2 and each level dec fresh 
        while q and fresh > 0:
            print(q)
            #for each level
            for i in range(len(q)):
                #get values
                r,c = q.popleft()
                print((r,c))

                #explore nei
                for dr,dc in ((0,1), (1,0), (-1, 0), (0, -1)): 
                    #dirs to cur
                    nr, nc = r + dr, c + dc
                    #bound check
                    if 0 <= nr < ROW and 0 <= nc < COL and grid[nr][nc] == 1 and (nr,nc) not in visit:
                        visit.add((nr, nc))
                        fresh -= 1
                        q.append((nr,nc))


            res += 1

        print(fresh)
        if fresh == 0: 
            return res
        else:
            return -1




        




        