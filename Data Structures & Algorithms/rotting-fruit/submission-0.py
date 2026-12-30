class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        #Pattern -> Iterative BFS 
        #Idea -> Iterative BFS level by level enqueue the nei
        #Time -> O(nxm)
        #Space -> O(nxm)
        res = 0
        ROW,COL = len(grid), len(grid[0])
        q = collections.deque()
        fresh = 0
        seen = set()

        #appends rotten ones to q and calc how many fresh there are
        for r in range(ROW):
            for c in range(COL):
                #if rotten
                if grid[r][c] == 2:
                    q.append((r,c))
                elif grid[r][c] == 1:
                    fresh+=1

        #BFS Scan
        while q and fresh > 0: 
            for _ in range(len(q)): 
                r,c = q.popleft()

                #explore 4 nei
                for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nr, nc = r + dr, c + dc
                
                    if (0 <= nr < ROW and
                        0 <= nc < COL and
                        grid[nr][nc] == 1 and
                        (nr,nc) not in seen
                        ):

                        #Add to seen
                        seen.add((nr, nc))
                        # Decrement fresh count
                        fresh -= 1
                        # Enqueue (nr, nc)
                        q.append((nr,nc))
                    
            res += 1
        
        return res if fresh == 0 else -1

        


        




        