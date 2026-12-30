class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        #Map each course to its pre reqs 
        preMap = {}
        for i in range(numCourses):
            preMap[i] = []
        
        for crs, pre in prerequisites:
            preMap[crs].append(pre)
        print(preMap)
       
        #Courses along the dfs path
        visitSet = set()

        #dfs from our current course 
        def dfs(crs):
            #cycle detected
            if crs in visitSet:
                return False
            if preMap[crs] == []:
                return True 
            
            #Mark as visited
            visitSet.add(crs)

            #Loop through all prerequisites for this course
            for pre in preMap[crs]:
                #check if for all thr prereqs if we have no cycle 
                #and 
                if not dfs(pre): 
                    return False 
            
            #Remove from visited set and also set to [] to show this one is done
            visitSet.remove(crs)
            preMap[crs] == []
            
            return True


        #Check for all coureses can they be completed 
        for crs in range(numCourses):
            if not dfs(crs):
                return False 

        return True
