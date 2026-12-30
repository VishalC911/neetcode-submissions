class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        #What makes a tree - no cycles - no gaps


        if not n:
            return True 

        adj = defaultdict(list)
        for node, nei in edges:
            adj[node].append(nei)
            adj[nei].append(node)
        
        print(adj)

        visit = set()
        def dfs(node, prev):
            if node in visit:
                return False
            
            visit.add(node)

            #neighbors for the node
            for neighbor in adj[node]:
                if neighbor == prev:
                    continue
                if not dfs(neighbor, node):
                    return False
            return True

        return dfs(0, -1) and n == len(visit)


        






        

    
