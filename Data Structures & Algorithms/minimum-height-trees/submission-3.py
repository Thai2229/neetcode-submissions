class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        #notice that center most nodes are the most optimal
        #eliminate leaf nodes, then last eliminated set of nodes is the result 

        #leaf nodes only have one outgoing edge 
        
        if n == 1:
            return [0]

        adj = defaultdict(list)

        for edge in edges:
            x, y = edge
            adj[x].append(y)
            adj[y].append(x)
        
        #run bfs from leaf node to simiulate elimninating leaf nodes

        queue = deque()
        visited = set()
        degree = [len(adj[i]) for i in range(n)]

        for node, edges in adj.items():
            if len(edges) == 1:
                queue.append(node)
                visited.add(node)

        res = []

        while queue:
            potential = []

            for _ in range(len(queue)):
                curr = queue.popleft()

                for nei in adj[curr]:
                    degree[nei] -= 1

                    if degree[nei] == 1:
                        queue.append(nei)

                potential.append(curr)

            res = potential
        
        return res 



        