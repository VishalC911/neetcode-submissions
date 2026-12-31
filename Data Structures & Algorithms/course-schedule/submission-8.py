class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        #Create Adj list 
        adj = {}
        for i in range(numCourses): 
            adj[i] = []
        for crs,pre in prerequisites:
            adj[crs].append(pre)
        print(adj)


        #Do Dfs on it to see cycles with visit set
        visiting = set()
        completed = set()
        def dfs(course):
            if course in visiting: 
                return False
            if course in completed: 
                return True 
            
            #visiting this course 
            visiting.add(course)

            #explore nei 
            for nei in adj[course]:
                if not dfs(nei):
                    return False

            #after explore nei done visiting and completed 
            visiting.remove(course)
            completed.add(course)
            return True
        
        for c in range(numCourses):
            if not dfs(c):
                return False
        
        return True
       