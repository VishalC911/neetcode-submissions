class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        #Connected Comonents Graph Question 
        #Adjacency Matrix
        #DFS on Matrix to Check for a cycle 
        adj = {}
        for i in range(numCourses):
            adj[i] = []
        
        for crs,pre in prerequisites:
            adj[pre].append(crs)


        visit = set()
        finished = set()
        
        print(adj)
        def dfs(course):
            #if we visited the course already then cycle
            if course in visit:
                return False

            #visited
            visit.add(course)

            #explore 
            for nei in adj[course]:
                if not dfs(nei):
                    return False

            #done visiting
            visit.remove(course)
            finished.add(course)
            return True


        #Calls Traveral on all Nodes(Courses)
        for course in range(numCourses):
            if not dfs(course):
                return False
        return True