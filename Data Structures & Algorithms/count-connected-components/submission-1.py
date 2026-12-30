class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        if not n:
            return True 

        #1: adj list
        adj = defaultdict(list)
        for node, nei in edges:
            adj[node].append(nei)
            adj[nei].append(node)

        #2: visit set
        visit = set()

        #3: explore all nodes 
        def dfs(node):
            visit.add(node)

            for nei in adj[node]:
                if nei not in visit:
                    dfs(nei)

        components = 0
        for node in range(n):
            if node not in visit:
                dfs(node)
                components += 1

        return components 

        